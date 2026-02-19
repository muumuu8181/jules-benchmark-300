def calculate_shipping(weight, distance):
    if weight > 30:
        raise ValueError("重量超過")
    base = weight * 120
    if distance > 500:
        dist_charge = distance * 15
    else:
        dist_charge = distance * 10
    tax = (base + dist_charge) * 0.1
    if base + dist_charge > 10000:
        discount = (base + dist_charge) * 0.05
    else:
        discount = 0
    return base + dist_charge + tax - discount

def calculate_membership_fee(months):
    if months >= 12:
        return months * 980 * 0.8
    elif months >= 6:
        return months * 980 * 0.9
    return months * 980

def calculate_penalty(days_late):
    if days_late > 30:
        return days_late * 500
    elif days_late > 7:
        return days_late * 200
    return days_late * 100
