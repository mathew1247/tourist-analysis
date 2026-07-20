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

def encode_month(month_str):
    m = MONTH_MAP.get(month_str, MONTH_MAP.get(month_str[:3], 1))
    return np.sin(2 * np.pi * m / 12), np.cos(2 * np.pi * m / 12)

def encode_destination(dest_str):
    idx = DEST_MAP.get(dest_str.lower(), -1)
    return max(idx, 0)

def encode_category(cat_str):
    idx = CAT_MAP.get(cat_str.lower(), -1)
    return max(idx, 0)

def prepare_features(records, target_dest=None, target_cat=None):
    X, y_visitors, y_revenue = [], [], []

    filtered = list(records)
    if target_dest:
        dest_filtered = [r for r in records if r.destination.lower() == target_dest.lower()]
        if dest_filtered:
            filtered = dest_filtered

    if target_cat:
        cat_filtered = [r for r in filtered if r.category.lower() == target_cat.lower()]
        if cat_filtered:
            filtered = cat_filtered

    sorted_recs = sorted(filtered, key=lambda x: (x.year, MONTH_MAP.get(x.month, 1)))

    for i, r in enumerate(sorted_recs):
        m_sin, m_cos = encode_month(r.month)
        d_enc = encode_destination(r.destination)
        c_enc = encode_category(r.category)
        X.append([m_sin, m_cos, r.year, d_enc, c_enc, i])
        y_visitors.append(r.visitors)
        y_revenue.append(r.revenue)

    return np.array(X), np.array(y_visitors), np.array(y_revenue), sorted_recs

def build_feature_vector(month, year, destination, category, time_index):
    m_sin, m_cos = encode_month(month)
    d_enc = encode_destination(destination)
    c_enc = encode_category(category)
    return np.array([[m_sin, m_cos, year, d_enc, c_enc, time_index]], dtype=float)
