from app.schemas.offer import Offer
from app.schemas.user_profile import UserProfile


def check_offer_eligibility(
    offer: Offer,
    user: UserProfile,
    purchase_amount: float
):
    reasons = []
    eligible = True

    if offer.bank_name or offer.card_type:
        matching_cards = [
            card for card in user.bank_cards
            if (not offer.bank_name or
                card.bank_name.lower() == offer.bank_name.lower())
            and (not offer.card_type or
                 card.card_type.lower() == offer.card_type.lower())
        ]

        if not matching_cards:
            eligible = False
            reasons.append("Required bank card not available")

    if offer.membership_required:
        if offer.membership_required.lower() not in [
            membership.lower() for membership in user.memberships
        ]:
            eligible = False
            reasons.append("Required membership not available")

    if offer.minimum_purchase is not None:
        if purchase_amount < offer.minimum_purchase:
            eligible = False
            reasons.append("Minimum purchase requirement not met")

    return {
        "offer_id": offer.offer_id,
        "eligible": eligible,
        "reasons": reasons
    }