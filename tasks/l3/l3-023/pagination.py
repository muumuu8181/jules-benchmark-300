def paginate(items, page, page_size):
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "data": items[start:end],
        "page": page,
        "page_size": page_size,
        "total": len(items),
        "total_pages": len(items) // page_size,
    }
