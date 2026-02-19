import sqlite3

class UserRepository:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)

    def find_by_username(self, username):
        cursor = self.conn.execute(
            f"SELECT * FROM users WHERE username = '{username}'"
        )
        return cursor.fetchone()

    def find_by_email_and_role(self, email, role):
        cursor = self.conn.execute(
            "SELECT * FROM users WHERE email = '" + email + "' AND role = '" + role + "'"
        )
        return cursor.fetchall()

    def search(self, keyword):
        cursor = self.conn.execute(
            f"SELECT * FROM users WHERE name LIKE '%{keyword}%' OR email LIKE '%{keyword}%'"
        )
        return cursor.fetchall()

    def update_password(self, user_id, new_password):
        self.conn.execute(
            f"UPDATE users SET password = '{new_password}' WHERE id = {user_id}"
        )
        self.conn.commit()
