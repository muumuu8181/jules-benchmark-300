def get_posts_with_authors(db):
    posts = db.execute("SELECT * FROM posts").fetchall()
    result = []
    for post in posts:
        author = db.execute(
            "SELECT * FROM users WHERE id = ?", (post["author_id"],)
        ).fetchone()
        result.append({
            "id": post["id"],
            "title": post["title"],
            "author_name": author["name"],
            "author_email": author["email"],
        })
    return result

def get_orders_with_items(db):
    orders = db.execute("SELECT * FROM orders").fetchall()
    result = []
    for order in orders:
        items = db.execute(
            "SELECT * FROM order_items WHERE order_id = ?", (order["id"],)
        ).fetchall()
        order_dict = dict(order)
        order_dict["items"] = [dict(i) for i in items]
        result.append(order_dict)
    return result
