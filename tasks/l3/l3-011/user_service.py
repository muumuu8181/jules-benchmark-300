import re
import hashlib
from datetime import datetime

def process_user(data, db, mailer):
    # バリデーション
    if not data.get("name"):
        raise ValueError("名前は必須")
    if len(data["name"]) > 100:
        raise ValueError("名前が長すぎる")
    if not data.get("email"):
        raise ValueError("メールは必須")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", data["email"]):
        raise ValueError("メール形式が不正")
    if not data.get("password"):
        raise ValueError("パスワードは必須")
    if len(data["password"]) < 8:
        raise ValueError("パスワードは8文字以上")
    if not re.search(r"[A-Z]", data["password"]):
        raise ValueError("大文字を含めてください")
    if not re.search(r"[0-9]", data["password"]):
        raise ValueError("数字を含めてください")

    # パスワードハッシュ化
    salt = hashlib.sha256(data["email"].encode()).hexdigest()[:8]
    hashed = hashlib.sha256((data["password"] + salt).encode()).hexdigest()

    # ユーザー作成
    user = {
        "name": data["name"].strip(),
        "email": data["email"].lower(),
        "password_hash": hashed,
        "salt": salt,
        "created_at": datetime.utcnow().isoformat(),
        "is_active": True,
        "login_count": 0,
    }

    # DB保存
    existing = db.find_by_email(user["email"])
    if existing:
        raise ValueError("このメールは既に登録済み")
    user_id = db.insert(user)
    user["id"] = user_id

    # ウェルカムメール
    subject = f"ようこそ {user['name']} さん"
    body = f"ご登録ありがとうございます。
メール: {user['email']}"
    mailer.send(user["email"], subject, body)

    # 管理者通知
    mailer.send("admin@example.com", "新規ユーザー登録", f"ID: {user_id}, Email: {user['email']}")

    return user
