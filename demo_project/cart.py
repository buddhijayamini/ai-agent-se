def total(items, discount_percent=0):
    """
    Calculate cart total with quantity and percentage discount.
    """

    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")

    subtotal = sum(
        item["price"] * item.get("qty", 1)
        for item in items
    )

    discount_amount = subtotal * (discount_percent / 100)

    return round(subtotal - discount_amount, 2)
