def transform_data(data):
    """Clean and format the data"""
    transformed = []
    for d in data:
        if d.get("title") and d.get("rating"):
            d["rating"] = float(d["rating"])
            d["genre"] = d.get("genre", "Unknown").title()
            transformed.append(d)
    return transformed
