import os
import pytest
from api.visualdub import submit_visualdub, wait_for_completion
from api.download import download_result
from api.assets import list_assets

VIDEO_PATH = os.path.join("test_data", R"C:\Users\acer\PycharmProjects\ML_Saas_automation\test_data\video.mp4")
AUDIO_PATH = os.path.join("test_data", "audio.wav")

def test_list_assets_reachable():
    result = list_assets()
    assert result["status"] == "success"

def test_visualdub_pipeline():
    request_id = submit_visualdub(video_path=VIDEO_PATH, audio_path=AUDIO_PATH, model="e2", intensity=2)
    status = wait_for_completion(request_id)
    assert status["status_code"].lower() == "success"

    output_dir = "test_outputs"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{request_id}.mp4")
    result = download_result(request_id, output_path)
    assert os.path.exists(result)
    assert os.path.getsize(result) > 0

def test_invalid_audio_format_rejected():
    with pytest.raises(RuntimeError):
        submit_visualdub(video_path=VIDEO_PATH, audio_url="https://example.com/audio.txt")
