def validate_username(username):
    if not isinstance(username, str):
        return False, "文字列である必要があります"
    if len(username) < 3:
        return False, "3文字以上必要です"
    if len(username) > 20:
        return False, "20文字以下にしてください"
    if not username.isalnum():
        return False, "英数字のみ使用可能です"
    return True, ""

def validate_title(title):
    if not isinstance(title, str):
        return False, "文字列である必要があります"
    if len(title) < 3:
        return False, "3文字以上必要です"
    if len(title) > 100:
        return False, "100文字以下にしてください"
    return True, ""

def validate_description(description):
    if not isinstance(description, str):
        return False, "文字列である必要があります"
    if len(description) < 10:
        return False, "10文字以上必要です"
    if len(description) > 500:
        return False, "500文字以下にしてください"
    return True, ""
