import time
import json
from api.auth import get_session
from app_config.settings import BASE_URL

def submit_visualdub(video_path=None, audio_path=None, video_url=None, audio_url=None,
                      video_asset_id=None, audio_asset_id=None, model="e2", intensity=2,
                      webhook=None):
    session = get_session()

    # Build assets array for any URL-based or asset_id-based inputs
    assets = []
    if video_url:
        assets.append({"type": "video", "url": video_url})
    if audio_url:
        assets.append({"type": "audio", "url": audio_url})

    files = {}
    data = {"model": model, "option": json.dumps({"intensity": intensity})}

    if video_path:
        files["video"] = open(video_path, "rb")
    if audio_path:
        files["audio"] = open(audio_path, "rb")
    if video_asset_id:
        data["video_asset_id"] = video_asset_id
    if audio_asset_id:
        data["audio_asset_id"] = audio_asset_id
    if webhook:
        data["webhook"] = webhook

    try:
        if files:
            response = session.post(f"{BASE_URL}/visualdub", files=files, data=data)
        else:
            payload = {"model": model, "assets": assets, "options": {"intensity": intensity}}
            if webhook:
                payload["webhook"] = {"url": webhook}
            response = session.post(f"{BASE_URL}/visualdub", json=payload)
    finally:
        for f in files.values():
            f.close()

    if not response.ok:
        try:
            error_body = response.json()
        except Exception:
            error_body = response.text
        raise RuntimeError(f"visualdub request failed [{response.status_code}]: {error_body}")

    result = response.json()
    return result["data"]["request_id"]


def get_status(request_id):
    session = get_session()
    response = session.get(f"{BASE_URL}/get_status", params={"request_id": request_id})
    response.raise_for_status()
    return response.json()["data"]


def wait_for_completion(request_id, timeout=600, interval=5):
    start = time.time()
    while time.time() - start < timeout:
        status_data = get_status(request_id)
        status = status_data.get("status_code", "").lower()
        if status == "success":
            return status_data
        if status == "failed":
            raise RuntimeError(f"visualdub job failed: {status_data}")
        time.sleep(interval)
    raise TimeoutError(f"visualdub job timed out after {timeout}s")