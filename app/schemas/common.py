def require_fields(payload, required_fields):
    missing = [field for field in required_fields if not payload.get(field)]
    if missing:
        return f"Missing required fields: {', '.join(missing)}"
    return None
