from flask import Blueprint, request, jsonify
from models import db
from models.tourist_record import TouristRecord
from utils.validator import validate_record
import csv, io

records_bp = Blueprint('records', __name__)

MONTHS_ORDER = {'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
ALL_MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

def check_auth():
    token = request.headers.get('Authorization')
    return token in ('Bearer admin_session_token_xyz', 'Bearer tourist_session_token_xyz')

def calc_growth(records, record_idx):
    sorted_recs = sorted(records, key=lambda r: (r.year, MONTHS_ORDER.get(r.month, 0)))
    idx = None
    for i, r in enumerate(sorted_recs):
        if r.id == record_idx:
            idx = i
            break
    if idx and idx > 0 and sorted_recs[idx-1].visitors > 0:
        prev = sorted_recs[idx-1].visitors
        curr = sorted_recs[idx].visitors
        return round(((curr - prev) / prev) * 100, 1)
    return 0

def paginate_and_sort(query, page, per_page, sort, order):
    sort = sort or 'year'
    order = order or 'desc'
    sort_map = {
        'id': TouristRecord.id,
        'destination': TouristRecord.destination,
        'month': TouristRecord.month,
        'year': TouristRecord.year,
        'visitors': TouristRecord.visitors,
        'revenue': TouristRecord.revenue,
    }
    col = sort_map.get(sort, TouristRecord.year)
    if order == 'asc':
        query = query.order_by(col.asc())
    else:
        query = query.order_by(col.desc())

    total = query.count()
    records = query.offset((page - 1) * per_page).limit(per_page).all()
    return records, total

@records_bp.route('/api/records', methods=['GET'])
def get_records():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    sort = request.args.get('sort', 'year')
    order = request.args.get('order', 'desc')
    destination = request.args.get('destination')
    month = request.args.get('month')
    year = request.args.get('year')

    query = TouristRecord.query
    if destination and destination not in ('Search destinations', 'All Destinations', ''):
        query = query.filter(TouristRecord.destination.ilike(f'%{destination}%'))
    if month and month != 'All Months' and month in ALL_MONTHS:
        query = query.filter_by(month=month)
    if year and year != 'All Years':
        try:
            query = query.filter_by(year=int(year))
        except ValueError:
            pass

    records, total = paginate_and_sort(query, page, per_page, sort, order)
    all_records = TouristRecord.query.all()
    total_records = len(all_records)
    total_visitors = sum(r.visitors for r in all_records)
    total_revenue = sum(r.revenue for r in all_records)
    avg_growth = 0
    if total_records > 1:
        sorted_all = sorted(all_records, key=lambda r: (r.year, MONTHS_ORDER.get(r.month, 0)))
        growths = []
        for i in range(1, len(sorted_all)):
            if sorted_all[i-1].visitors > 0:
                growths.append(((sorted_all[i].visitors - sorted_all[i-1].visitors) / sorted_all[i-1].visitors) * 100)
        avg_growth = round(sum(growths) / len(growths), 1) if growths else 0

    result = []
    for r in records:
        d = r.to_dict()
        d['growth'] = calc_growth(all_records, r.id)
        result.append(d)

    all_years = sorted(set(r.year for r in all_records), reverse=True)

    return jsonify({
        'records': result,
        'page': page,
        'per_page': per_page,
        'total': total,
        'total_pages': max(1, (total + per_page - 1) // per_page),
        'stats': {
            'total_records': total_records,
            'total_visitors': total_visitors,
            'total_revenue': total_revenue,
            'average_growth': avg_growth
        },
        'available_years': all_years
    }), 200

@records_bp.route('/api/records/search', methods=['GET'])
def search_records():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    q = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    if not q:
        return get_records()

    try:
        q_int = int(q)
        query = TouristRecord.query.filter(
            db.or_(
                TouristRecord.id == q_int,
                TouristRecord.destination.ilike(f'%{q}%'),
                TouristRecord.month.ilike(f'%{q}%'),
                TouristRecord.category.ilike(f'%{q}%'),
                db.cast(TouristRecord.year, db.String).like(f'%{q}%'),
                db.cast(TouristRecord.visitors, db.String).like(f'%{q}%'),
                db.cast(TouristRecord.revenue, db.String).like(f'%{q}%'),
            )
        )
    except ValueError:
        query = TouristRecord.query.filter(
            db.or_(
                TouristRecord.destination.ilike(f'%{q}%'),
                TouristRecord.month.ilike(f'%{q}%'),
                TouristRecord.category.ilike(f'%{q}%'),
                db.cast(TouristRecord.year, db.String).like(f'%{q}%'),
                db.cast(TouristRecord.visitors, db.String).like(f'%{q}%'),
                db.cast(TouristRecord.revenue, db.String).like(f'%{q}%'),
            )
        )

    total = query.count()
    records = query.order_by(TouristRecord.year.desc()).offset((page - 1) * per_page).limit(per_page).all()
    all_records = TouristRecord.query.all()
    result = []
    for r in records:
        d = r.to_dict()
        d['growth'] = calc_growth(all_records, r.id)
        result.append(d)

    return jsonify({
        'records': result,
        'page': page,
        'per_page': per_page,
        'total': total,
        'total_pages': max(1, (total + per_page - 1) // per_page)
    }), 200

@records_bp.route('/api/records/filter', methods=['POST'])
def filter_records():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json() or {}
    page = data.get('page', 1)
    per_page = data.get('per_page', 20)

    query = TouristRecord.query

    if data.get('destination'):
        query = query.filter(TouristRecord.destination.ilike(f'%{data["destination"]}%'))
    if data.get('category'):
        query = query.filter(TouristRecord.category.ilike(f'%{data["category"]}%'))
    if data.get('min_visitors'):
        query = query.filter(TouristRecord.visitors >= int(data['min_visitors']))
    if data.get('max_visitors'):
        query = query.filter(TouristRecord.visitors <= int(data['max_visitors']))
    if data.get('min_revenue'):
        query = query.filter(TouristRecord.revenue >= float(data['min_revenue']))
    if data.get('max_revenue'):
        query = query.filter(TouristRecord.revenue <= float(data['max_revenue']))

    sort = data.get('sort_by', 'year')
    order = data.get('sort_order', 'desc')
    records, total = paginate_and_sort(query, page, per_page, sort, order)
    all_records = TouristRecord.query.all()
    result = []
    for r in records:
        d = r.to_dict()
        d['growth'] = calc_growth(all_records, r.id)
        result.append(d)

    return jsonify({
        'records': result,
        'page': page,
        'per_page': per_page,
        'total': total,
        'total_pages': max(1, (total + per_page - 1) // per_page)
    }), 200

@records_bp.route('/api/records', methods=['POST'])
def create_record():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Missing request body'}), 400

    errors = validate_record(data)
    if errors:
        return jsonify({'error': 'Validation failed', 'details': errors}), 400

    record = TouristRecord(
        destination=data['destination'],
        month=data['month'],
        year=int(data['year']),
        visitors=int(data['visitors']),
        revenue=float(data['revenue']),
        category=data['category'],
        notes=data.get('notes', '')
    )
    db.session.add(record)
    db.session.commit()
    return jsonify(record.to_dict()), 201

@records_bp.route('/api/records/<int:id>', methods=['GET'])
def get_record(id):
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    record = TouristRecord.query.get(id)
    if not record:
        return jsonify({'error': 'Record not found'}), 404

    d = record.to_dict()
    d['growth'] = calc_growth(TouristRecord.query.all(), id)
    return jsonify(d), 200

@records_bp.route('/api/records/<int:id>', methods=['PUT'])
def update_record(id):
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    data = request.get_json()
    record = TouristRecord.query.get(id)
    if not record:
        return jsonify({'error': 'Record not found'}), 404

    if 'destination' in data: record.destination = data['destination']
    if 'month' in data: record.month = data['month']
    if 'year' in data: record.year = int(data['year'])
    if 'visitors' in data: record.visitors = int(data['visitors'])
    if 'revenue' in data: record.revenue = float(data['revenue'])
    if 'category' in data: record.category = data['category']
    if 'notes' in data: record.notes = data['notes']

    db.session.commit()
    d = record.to_dict()
    d['growth'] = calc_growth(TouristRecord.query.all(), id)
    return jsonify(d), 200

@records_bp.route('/api/records/<int:id>', methods=['DELETE'])
def delete_record(id):
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    record = TouristRecord.query.get(id)
    if not record:
        return jsonify({'error': 'Record not found'}), 404

    db.session.delete(record)
    db.session.commit()
    return jsonify({'message': 'Record deleted successfully'}), 200

@records_bp.route('/api/records/bulk-delete', methods=['POST'])
def bulk_delete():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    ids = request.get_json().get('ids', [])
    if not ids:
        return jsonify({'error': 'No IDs provided'}), 400

    TouristRecord.query.filter(TouristRecord.id.in_(ids)).delete(synchronize_session=False)
    db.session.commit()
    return jsonify({'message': f'{len(ids)} records deleted successfully'}), 200

@records_bp.route('/api/export/csv', methods=['GET'])
def export_csv():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401

    records = TouristRecord.query.order_by(TouristRecord.year.desc(), TouristRecord.month.desc()).all()
    si = io.StringIO()
    writer = csv.writer(si)
    writer.writerow(['ID', 'Destination', 'Month', 'Year', 'Visitors', 'Revenue', 'Category', 'Notes', 'Created At'])
    for r in records:
        writer.writerow([r.id, r.destination, r.month, r.year, r.visitors, r.revenue, r.category, r.notes or '', r.created_at.isoformat() if r.created_at else ''])

    return si.getvalue(), 200, {'Content-Type': 'text/csv', 'Content-Disposition': 'attachment; filename=tourism_records.csv'}

@records_bp.route('/api/export/pdf', methods=['GET'])
def export_pdf():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify({'message': 'PDF export placeholder'}), 200

@records_bp.route('/api/export/excel', methods=['GET'])
def export_excel():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify({'message': 'Excel export placeholder'}), 200
