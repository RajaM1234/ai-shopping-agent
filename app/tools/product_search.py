from app.tools.quick_commerce_client import QuickCommerceClient


async def search_products(
    client: QuickCommerceClient,
    query: str,
    platform: str,
    lat: float,
    lon: float,
    pincode: str | None = None,
    page: int = 1
):
    params = {
        "q": query,
        "platform": platform,
        "lat": lat,
        "lon": lon,
        "page": page
    }

    if pincode:
        params["pincode"] = pincode

    return await client.get(
        "/v1/search",
        params=params
    )