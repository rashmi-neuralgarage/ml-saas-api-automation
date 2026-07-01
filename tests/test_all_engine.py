import os
import pytest
from api.visualdub import submit_visualdub, wait_for_completion
from api.download import download_result
from api.assets import list_assets

VIDEO_PATH = os.path.join("test_data", "video.mp4")
AUDIO_PATH = os.path.join("test_data", "audio.wav")
OUTPUT_DIR = "test_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def test_list_assets_reachable():
    result = list_assets()
    assert result["status"] == "success"


@pytest.mark.parametrize("model", ["e1", "e2", "e3"])
def test_visualdub_each_engine(model):
    request_id = submit_visualdub(
        video_path=VIDEO_PATH,
        audio_path=AUDIO_PATH,
        model=model,
        intensity=2,
    )
    status = wait_for_completion(request_id)
    assert status["status_code"].lower() == "success", f"Engine {model} failed: {status}"

    output_path = os.path.join(OUTPUT_DIR, f"{model}_{request_id}.mp4")
    result = download_result(request_id, output_path)
    assert os.path.exists(result), f"Engine {model}: output file missing"
    assert os.path.getsize(result) > 0, f"Engine {model}: output file is empty"