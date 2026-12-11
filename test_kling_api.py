from unittest import mock

import pytest

from kling_api import KlingAPI


def _resp(data):
    m = mock.Mock()
    m.json.return_value = data
    m.raise_for_status.return_value = None
    return m


def test_default_slug_is_kling_4(monkeypatch):
    monkeypatch.delenv("KLING_MODEL", raising=False)
    assert KlingAPI(api_key="k").slug("text-to-video") == "kling-4.0-text-to-video"


def test_env_model_switch(monkeypatch):
    monkeypatch.setenv("KLING_MODEL", "kling-4.0-flash")
    assert KlingAPI(api_key="k").slug("keyframe-to-video") == "kling-4.0-flash-keyframe-to-video"


def test_text_to_video_post(monkeypatch):
    monkeypatch.delenv("KLING_MODEL", raising=False)
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r1"})) as p:
        out = KlingAPI(api_key="k").text_to_video("hi")
    assert out["request_id"] == "r1"
    assert p.call_args[0][0] == "https://api.muapi.ai/api/v1/kling-4.0-text-to-video"
    assert p.call_args[1]["json"] == {"prompt": "hi", "aspect_ratio": "16:9", "resolution": "720p",
                                      "duration": 5, "dynamic_range": "sdr"}
    assert p.call_args[1]["headers"]["x-api-key"] == "k"


def test_keyframe_payload(monkeypatch):
    monkeypatch.delenv("KLING_MODEL", raising=False)
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r2"})) as p:
        KlingAPI(api_key="k").keyframe_to_video("go", "https://x/a.jpg", last_image="https://x/b.jpg")
    assert p.call_args[0][0].endswith("/kling-4.0-keyframe-to-video")
    body = p.call_args[1]["json"]
    assert body["image_url"] == "https://x/a.jpg" and body["last_image"] == "https://x/b.jpg"
    assert "keyframe_urls" not in body


def test_reference_requires_media():
    with pytest.raises(ValueError):
        KlingAPI(api_key="k").reference_to_video("x")


def test_wait_for_completion():
    api = KlingAPI(api_key="k")
    seq = [_resp({"status": "processing"}), _resp({"status": "completed", "outputs": ["u"]})]
    with mock.patch("kling_api.requests.get", side_effect=seq):
        assert api.wait_for_completion("r1", poll_interval=0)["outputs"] == ["u"]
