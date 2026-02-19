def remove_duplicates(lst):
    return list(set(lst))

def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def chunk(lst, size):
    return [lst[i:i+size] for i in range(0, len(lst), size)]
