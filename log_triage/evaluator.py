def deduplicate_alerts(alerts: list[str]) -> list[str]:
    seen = set()
    unique = []
    for a in alerts:
        norm = a.strip().lower()
        if norm not in seen:
            seen.add(norm)
            unique.append(a.strip())
    return unique
