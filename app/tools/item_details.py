from app.tools.quick_commerce_client import QuickCommerceClient


async def get_item_details(
    client: QuickCommerceClient,
    item_id: str,
    platform: str,
    lat: float,
    lon: float,
    pincode: str | None = None
):
    params = {
        "item_id": item_id,
        "platform": platform,
        "lat": lat,
        "lon": lon
    }

    if pincode:
        params["pincode"] = pincode

    return await client.get(
        "/v1/item",
        params=params
    )