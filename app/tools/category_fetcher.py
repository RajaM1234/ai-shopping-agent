from app.tools.quick_commerce_client import QuickCommerceClient


async def get_categories(
    client: QuickCommerceClient,
    platform: str,
    lat: float,
    lon: float,
    pincode: str | None = None
):
    params = {
        "platform": platform,
        "lat": lat,
        "lon": lon
    }

    if pincode:
        params["pincode"] = pincode

    return await client.get(
        "/v1/categories",
        params=params
    )


async def get_category_products(
    client: QuickCommerceClient,
    platform: str,
    category_id: str,
    lat: float,
    lon: float,
    pincode: str | None = None
):
    params = {
        "platform": platform,
        "category_id": category_id,
        "lat": lat,
        "lon": lon
    }

    if pincode:
        params["pincode"] = pincode

    return await client.get(
        "/v1/category",
        params=params
    )