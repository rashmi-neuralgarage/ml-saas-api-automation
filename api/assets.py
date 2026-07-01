from api.auth import get_session
from app_config.settings import BASE_URL

def list_requests(limit=10, page_no=0):
    session = get_session()
    response = session.get(f"{BASE_URL}/list_requests", params={"limit": limit, "page_no": page_no})
    response.raise_for_status()
    return response.json()

def list_assets():
    session = get_session()
    response = session.get(f"{BASE_URL}/list_assets")
    response.raise_for_status()
    return response.json()

def get_asset(asset_id):
    session = get_session()
    response = session.get(f"{BASE_URL}/get_asset", params={"asset_id": asset_id})
    response.raise_for_status()
    return response.json()