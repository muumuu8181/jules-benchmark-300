def get_discount(user, order_total):
    if user.get("is_vip"):
        return 0.3
    elif user.get("is_premium") and user.get("years_active", 0) > 3 and order_total > 10000:
        return 0.2
    elif user.get("is_premium") or (user.get("years_active", 0) > 1 and order_total > 5000):
        return 0.1
    elif order_total > 20000:
        return 0.05
    elif user.get("referral_count", 0) > 5 and user.get("is_active") and not user.get("is_suspended"):
        return 0.08
    return 0
