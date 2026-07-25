import numpy as np

MONTH_MAP = {
    'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6,
    'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12,
    'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6,
    'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12
}

DEST_MAP = {
    'kerala': 0, 'goa': 1, 'manali': 2, 'jaipur': 3,
    'alleppey': 4, 'varanasi': 5, 'leh ladakh': 6, 'rishikesh': 7,
    'mumbai': 8, 'delhi': 9, 'bengaluru': 10, 'chennai': 11,
    'shimla': 12, 'darjeeling': 13, 'udaipur': 14, 'kochi': 15
}

CAT_MAP = {
    'leisure': 0, 'cultural': 1, 'eco tourism': 2, 'adventure': 3,
    'religious': 4, 'wellness': 5, 'wildlife': 6, 'beach': 7,
    'heritage': 8, 'nature': 9
}

def get_month_num(month_str):
    return MONTH_MAP.get(month_str, MONTH_MAP.get(str(month_str)[:3], 1))

def encode_month(month_str):
    m = get_month_num(month_str)
    return np.sin(2 * np.pi * m / 12), np.cos(2 * np.pi * m / 12)

def encode_destination(dest_str):
    return DEST_MAP.get(dest_str.lower(), 0)

def encode_category(cat_str):
    return CAT_MAP.get(cat_str.lower(), 0)

def extract_record_features(record, records_list):
    """
    Extract feature vector for a single TourismRecord.
    Features: [month_sin, month_cos, year, dest_code, cat_code, hist_avg_visitors, hist_avg_revenue]
    """
    m_sin, m_cos = encode_month(record.month)
    d_code = encode_destination(record.destination)
    c_code = encode_category(record.category)

    matching_dest = [r for r in records_list if r.destination.lower() == record.destination.lower()]
    if matching_dest:
        hist_visitors = sum(r.visitors for r in matching_dest) / len(matching_dest)
        hist_revenue = sum(r.revenue for r in matching_dest) / len(matching_dest)
    else:
        hist_visitors = sum(r.visitors for r in records_list) / max(len(records_list), 1)
        hist_revenue = sum(r.revenue for r in records_list) / max(len(records_list), 1)

    return [m_sin, m_cos, float(record.year), float(d_code), float(c_code), float(hist_visitors), float(hist_revenue)]

def prepare_features(records):
    """
    Construct X (feature matrix), y_visitors, y_revenue from historical TourismRecords.
    """
    X, y_v, y_r = [], [], []
    for r in records:
        feat = extract_record_features(r, records)
        X.append(feat)
        y_v.append(r.visitors)
        y_r.append(r.revenue)
    return np.array(X, dtype=float), np.array(y_v, dtype=float), np.array(y_r, dtype=float)

def build_feature_vector(month, year, destination, category, records):
    """
    Construct a single feature vector for inference on (destination, month, year, category).
    """
    m_sin, m_cos = encode_month(month)
    d_code = encode_destination(destination)
    c_code = encode_category(category)

    matching_dest = [r for r in records if r.destination.lower() == destination.lower()]
    if matching_dest:
        hist_visitors = sum(r.visitors for r in matching_dest) / len(matching_dest)
        hist_revenue = sum(r.revenue for r in matching_dest) / len(matching_dest)
    else:
        hist_visitors = sum(r.visitors for r in records) / max(len(records), 1)
        hist_revenue = sum(r.revenue for r in records) / max(len(records), 1)

    return np.array([[m_sin, m_cos, float(year), float(d_code), float(c_code), float(hist_visitors), float(hist_revenue)]], dtype=float)
