"""Python clients for Kling video endpoints on Muapi.

`Kling45API` targets the live Kling 4.5 Preview endpoints (text, image, reference and draft to video).
`KlingAPI` targets the Kling 4.0 family (text, keyframe and reference to video); slugs are
built as "<KLING_MODEL>-text-to-video" etc.
"""

import os
import time
from typing import Any, Dict, Iterable, Optional

import requests

DEFAULT_MODEL = "kling-4.0"
TERMINAL = {"completed", "success", "failed", "cancelled"}


class KlingAPI:
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None,
                 base_url: str = "https://api.muapi.ai/api/v1"):
        self.api_key = api_key or os.getenv("MUAPI_API_KEY")
        if not self.api_key:
            raise ValueError("Set MUAPI_API_KEY or pass api_key to KlingAPI().")
        self.model = model or os.getenv("KLING_MODEL", DEFAULT_MODEL)
        self.base_url = base_url.rstrip("/")
        self.headers = {"x-api-key": self.api_key, "Content-Type": "application/json"}

    def slug(self, mode: str) -> str:
        return f"{self.model}-{mode}"

    def text_to_video(self, prompt: str, *, aspect_ratio: str = "16:9",
                      resolution: str = "720p", duration: int = 5,
                      dynamic_range: str = "sdr") -> Dict[str, Any]:
        return self._submit(self.slug("text-to-video"), self._payload(
            prompt, aspect_ratio=aspect_ratio, resolution=resolution,
            duration=duration, dynamic_range=dynamic_range))

    def keyframe_to_video(self, prompt: str, image_url: str, *,
                          keyframe_urls: Optional[Iterable[str]] = None,
                          last_image: Optional[str] = None, resolution: str = "720p",
                          duration: int = 5, dynamic_range: str = "sdr") -> Dict[str, Any]:
        """First frame (+ optional middle keyframes and last frame) to video."""
        return self._submit(self.slug("keyframe-to-video"), self._payload(
            prompt, image_url=image_url, keyframe_urls=list(keyframe_urls) if keyframe_urls else None,
            last_image=last_image, resolution=resolution, duration=duration,
            dynamic_range=dynamic_range))

    # Alias: image-to-video is first-frame (+ optional last-frame) keyframe-to-video on Kling 4.0.
    image_to_video = keyframe_to_video

    def reference_to_video(self, prompt: str, images_list: Optional[Iterable[str]] = None,
                           videos_list: Optional[Iterable[str]] = None, *,
                           keep_original_sound: bool = False,
                           elements: Optional[list] = None, voices: Optional[list] = None,
                           aspect_ratio: Optional[str] = None, resolution: str = "720p",
                           duration: int = 5, dynamic_range: str = "sdr") -> Dict[str, Any]:
        """Reference images (up to 10) / videos (up to 5) / named elements. Mention them as
        @image_1, @video_1 or @name in the prompt."""
        images, videos = list(images_list or []), list(videos_list or [])
        if not images and not videos and not elements:
            raise ValueError("Provide at least one reference image, video or element.")
        return self._submit(self.slug("reference-to-video"), self._payload(
            prompt, images_list=images or None, videos_list=videos or None,
            keep_original_sound=keep_original_sound or None, elements=elements, voices=voices,
            aspect_ratio=aspect_ratio, resolution=resolution, duration=duration,
            dynamic_range=dynamic_range))

    def get_result(self, request_id: str) -> Dict[str, Any]:
        r = requests.get(f"{self.base_url}/predictions/{request_id}/result",
                         headers=self.headers, timeout=30)
        r.raise_for_status()
        return r.json()

    def wait_for_completion(self, request_id: str, poll_interval: float = 5,
                            timeout: float = 900) -> Dict[str, Any]:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            result = self.get_result(request_id)
            if result.get("status") in TERMINAL:
                return result
            time.sleep(poll_interval)
        raise TimeoutError(f"Task {request_id} did not complete within {timeout} seconds.")

    def _submit(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        r = requests.post(f"{self.base_url}/{endpoint}", json=payload,
                          headers=self.headers, timeout=60)
        r.raise_for_status()
        return r.json()

    @staticmethod
    def _payload(prompt: Optional[str], **kwargs: Any) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"prompt": prompt} if prompt is not None else {}
        payload.update({k: v for k, v in kwargs.items() if v is not None})
        return payload


class Kling45API(KlingAPI):
    """Kling 4.5 Preview: kling-4.5-text-to-video, kling-4.5-image-to-video,
    kling-4.5-reference-to-video, kling-4.5-draft-to-video.

    Pricing per output second: $0.066 at 480p (Draft Mode), $0.246 at 1080p. Duration is 3-45 seconds.
    """

    def __init__(self, api_key: Optional[str] = None, base_url: str = "https://api.muapi.ai/api/v1"):
        super().__init__(api_key=api_key, model="kling-4.5", base_url=base_url)

    def text_to_video(self, prompt: str, *, duration: int = 10, resolution: str = "1080p",  # type: ignore[override]
                      aspect_ratio: str = "16:9") -> Dict[str, Any]:
        """aspect_ratio: auto, 16:9, 9:16, 1:1, 4:3, 3:4 or 21:9. resolution 480p creates a draft."""
        self._check(duration, resolution)
        return self._submit("kling-4.5-text-to-video", self._payload(
            prompt, duration=duration, resolution=resolution, aspect_ratio=aspect_ratio))

    def image_to_video(self, prompt: Optional[str] = None, *, start_image_url: Optional[str] = None,  # type: ignore[override]
                       end_image_url: Optional[str] = None, duration: int = 10,
                       resolution: str = "1080p") -> Dict[str, Any]:
        """Animate a start frame (required), with an optional end frame. In the prompt, @image_1 is the start frame
        and @image_2 the end frame."""
        if not start_image_url:
            raise ValueError("start_image_url is required (end_image_url is optional).")
        self._check(duration, resolution)
        return self._submit("kling-4.5-image-to-video", self._payload(
            prompt, start_image_url=start_image_url, end_image_url=end_image_url,
            duration=duration, resolution=resolution))

    def reference_to_video(self, prompt: str, *, images_list: list, duration: int = 10,  # type: ignore[override]
                           resolution: str = "1080p", aspect_ratio: str = "auto") -> Dict[str, Any]:
        """Keep characters, products or settings from 1-9 reference images. In the prompt use @Image1, @Image2, ..."""
        if not 1 <= len(images_list or []) <= 9:
            raise ValueError("images_list needs 1 to 9 reference image URLs.")
        self._check(duration, resolution)
        return self._submit("kling-4.5-reference-to-video", self._payload(
            prompt, images_list=list(images_list), duration=duration, resolution=resolution, aspect_ratio=aspect_ratio))

    def draft_to_video(self, draft_request_id: str) -> Dict[str, Any]:
        """Convert a completed 480p draft (its request_id, from your account, under 7 days old) to 1080p.
        Billed at $0.246 per second of the draft's duration."""
        r = requests.post(f"{self.base_url}/kling-4.5-draft-to-video", json={"request_id": draft_request_id},
                          headers=self.headers, timeout=60)
        r.raise_for_status()
        return r.json()

    @staticmethod
    def _check(duration: int, resolution: str) -> None:
        if not 3 <= duration <= 45:
            raise ValueError("duration must be between 3 and 45 seconds.")
        if resolution not in ("480p", "1080p"):
            raise ValueError("resolution must be 480p (draft) or 1080p.")
