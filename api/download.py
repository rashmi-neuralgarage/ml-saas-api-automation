from api.auth import get_session
from app_config.settings import BASE_URL

def download_result(request_id, output_path):
    session = get_session()
    response = session.get(f"{BASE_URL}/get_file", params={"request_id": request_id})
    response.raise_for_status()

    if response.headers.get("Content-Type", "").startswith("video/"):
        with open(output_path, "wb") as f:
            f.write(response.content)
        return output_path
    else:
        return response.json()