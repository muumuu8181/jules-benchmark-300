def transform(data):
    result = []
    for item in data:
        if item is not None:
            if isinstance(item, dict):
                if item.get("active"):
                    if item.get("score", 0) >= 50:
                        processed = {
                            "id": item["id"],
                            "name": item["name"].strip().title(),
                            "score": item["score"],
                            "grade": "A" if item["score"] >= 90
                                     else "B" if item["score"] >= 70
                                     else "C",
                        }
                        result.append(processed)
    return sorted(result, key=lambda x: x["score"], reverse=True)
