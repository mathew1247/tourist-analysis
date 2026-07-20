VALID_MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

def validate_record(data):
    errors = []
    if not data.get('destination') or not str(data.get('destination')).strip():
        errors.append('Destination is required.')
    if not data.get('month') or data.get('month') not in VALID_MONTHS:
        errors.append(f'Month must be one of: {", ".join(VALID_MONTHS)}')
    try:
        year = int(data.get('year', 0))
        if year < 2020 or year > 2035:
            errors.append('Year must be between 2020 and 2035.')
    except (TypeError, ValueError):
        errors.append('Year must be a valid integer.')
    try:
        visitors = int(data.get('visitors', -1))
        if visitors < 0:
            errors.append('Visitors must be a positive integer.')
    except (TypeError, ValueError):
        errors.append('Visitors must be a positive integer.')
    try:
        revenue = float(data.get('revenue', -1))
        if revenue < 0:
            errors.append('Revenue must be a positive number.')
    except (TypeError, ValueError):
        errors.append('Revenue must be a positive number.')
    if not data.get('category') or not str(data.get('category')).strip():
        errors.append('Category is required.')
    return errors
