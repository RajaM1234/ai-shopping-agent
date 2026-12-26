from app.schemas.offer import Offer


def calculate_discount(
    offer: Offer,
    purchase_amount: float,
    eligible: bool = True
):
    if not eligible:
        return {
            "discount": 0,
            "cashback": 0,
            "payable_amount": purchase_amount,
            "effective_price": purchase_amount
        }

    if offer.minimum_purchase is not None:
        if purchase_amount < offer.minimum_purchase:
            return {
                "discount": 0,
                "cashback": 0,
                "payable_amount": purchase_amount,
                "effective_price": purchase_amount
            }

    discount = 0
    cashback = 0

    if offer.discount_type == "flat":
        discount = offer.discount_value

    elif offer.discount_type == "percentage":
        discount = purchase_amount * offer.discount_value / 100

    elif offer.discount_type == "cashback":
        cashback = (
            purchase_amount * offer.discount_value / 100
            if offer.offer_type == "cashback"
            else offer.discount_value
        )

    if offer.maximum_discount is not None:
        if discount:
            discount = min(discount, offer.maximum_discount)

        if cashback:
            cashback = min(cashback, offer.maximum_discount)

    discount = min(discount, purchase_amount)

    payable_amount = purchase_amount - discount

    return {
        "discount": round(discount, 2),
        "cashback": round(cashback, 2),
        "payable_amount": round(payable_amount, 2),
        "effective_price": round(payable_amount - cashback, 2)
    }