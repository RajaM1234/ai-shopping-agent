from app.schemas.offer import Offer

offer = Offer(
    offer_id="OFF001",
    listing_id="AMZ001",
    marketplace="Amazon",
    title="ICICI Bank Instant Discount",
    offer_type="bank_offer",
    discount_type="flat",
    discount_value=3000,
    minimum_purchase=50000,
    bank_name="ICICI",
    card_type="Credit Card",
    verified=True
)

print(offer.model_dump())