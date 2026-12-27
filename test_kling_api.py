from unittest import mock

import pytest

from kling_api import Kling45API, KlingAPI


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


def test_kling_45_text_to_video_post():
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r3"})) as p:
        Kling45API(api_key="k").text_to_video("hi", duration=7, resolution="480p")
    assert p.call_args[0][0] == "https://api.muapi.ai/api/v1/kling-4.5-text-to-video"
    assert p.call_args[1]["json"] == {"prompt": "hi", "duration": 7, "resolution": "480p", "aspect_ratio": "16:9"}


def test_kling_45_image_to_video_needs_a_frame():
    with pytest.raises(ValueError):
        Kling45API(api_key="k").image_to_video("x")


def test_kling_45_image_to_video_payload():
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r4"})) as p:
        Kling45API(api_key="k").image_to_video(start_image_url="https://x/a.jpg")
    assert p.call_args[0][0].endswith("/kling-4.5-image-to-video")
    assert p.call_args[1]["json"] == {"start_image_url": "https://x/a.jpg", "duration": 10, "resolution": "1080p"}


def test_kling_45_draft_to_video_post():
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r5"})) as p:
        Kling45API(api_key="k").draft_to_video("r3")
    assert p.call_args[0][0].endswith("/kling-4.5-draft-to-video")
    assert p.call_args[1]["json"] == {"request_id": "r3"}


def test_kling_45_validates_duration_and_resolution():
    api = Kling45API(api_key="k")
    with pytest.raises(ValueError):
        api.text_to_video("x", duration=60)
    with pytest.raises(ValueError):
        api.text_to_video("x", resolution="720p")


def test_kling_45_image_to_video_rejects_end_frame_only():
    with pytest.raises(ValueError):
        Kling45API(api_key="k").image_to_video(end_image_url="https://x/b.jpg")


def test_kling_45_reference_to_video_payload():
    with mock.patch("kling_api.requests.post", return_value=_resp({"request_id": "r6"})) as p:
        Kling45API(api_key="k").reference_to_video("@Image1 waves", images_list=["https://x/a.jpg"])
    assert p.call_args[0][0].endswith("/kling-4.5-reference-to-video")
    assert p.call_args[1]["json"] == {"prompt": "@Image1 waves", "images_list": ["https://x/a.jpg"],
                                      "duration": 10, "resolution": "1080p", "aspect_ratio": "auto"}
    for bad in ([], ["https://x/a.jpg"] * 10):
        with pytest.raises(ValueError):
            Kling45API(api_key="k").reference_to_video("x", images_list=bad)
