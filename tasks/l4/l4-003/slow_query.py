def find_common_users(list1, list2):
    common = []
    for user in list1:
        for other in list2:
            if user["id"] == other["id"] and user["id"] not in [c["id"] for c in common]:
                common.append(user)
    return common

def find_unique_to_first(list1, list2):
    unique = []
    for user in list1:
        found = False
        for other in list2:
            if user["id"] == other["id"]:
                found = True
                break
        if not found:
            unique.append(user)
    return unique
