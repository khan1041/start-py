

def calculate_order_logic(
    item_name: str,
    unit_price: float,
    quantity: int,
    coupon: str | None = None,
    express_delivery: bool = False,
) -> dict:
    subtotal = unit_price * quantity

    discount_rate = 0.0
    if coupon == "SAVE20" and subtotal >= 100:
        discount_rate = 0.20
    elif coupon == "SAVE10" or quantity >= 5:
        discount_rate = 0.10

    discount_amount = round(subtotal * discount_rate, 2)
    after_discount = subtotal - discount_amount

    if express_delivery:
        shipping_fee = 15.0
    elif after_discount >= 150:
        shipping_fee = 0.0
    else:
        shipping_fee = 5.0

    final_total = round(after_discount + shipping_fee, 2)


    return {
        "item_name": item_name,
        "subtotal": subtotal,
        "discount_percent": int(discount_rate * 100),
        "discount_amount": discount_amount,
        "shipping_fee": shipping_fee,
        "final_total": final_total,
    }