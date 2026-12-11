# Kling 4.5 API: Python Client and Examples (preview watch, with working Kling 4.0 endpoints via Muapi)

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

> **Status: Kling 4.5 Preview is in early access at Kling AI and is not yet available on Muapi.** Kling AI has opened early access to a Kling 4.5 Preview model (an official release is reported as coming), but [Muapi](https://muapi.ai) has **no Kling 4.5 endpoint**. This repository does not describe Kling 4.5 specs, pricing or parameters because none exist. What works today is the live **Kling 4.0** family on Muapi. The client is built so you can switch models by changing one environment variable if and when Muapi publishes Kling 4.5 endpoints. Track the page at [muapi.ai/kling-4.5](https://muapi.ai/kling-4.5).

## Related Projects

- [Kling-4.0-Flash-API](https://github.com/Anil-matcha/Kling-4.0-Flash-API): Python SDK and examples for the live Kling 4.0 and Kling 4.0 Flash endpoints.
- [Kling-Video-API](https://github.com/Anil-matcha/Kling-Video-API): Kling video generation examples on Muapi.
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI): open-source studio and model hub for generative image and video.

Sibling Kling 4.5 preview watch projects: [kling-4.5-comfyui](https://github.com/Anil-matcha/kling-4.5-comfyui), [kling-4.5-mcp](https://github.com/Anil-matcha/kling-4.5-mcp) and [n8n-nodes-kling-45](https://github.com/Anil-matcha/n8n-nodes-kling-45).

Links: [Muapi](https://muapi.ai) · [Kling 4.5 page](https://muapi.ai/kling-4.5) · [Kling 4.0 page](https://muapi.ai/kling-4) · [API keys](https://muapi.ai/access-keys)

## Is the Kling 4.5 API available?

Not yet. Kling 4.5 Preview is in early access at Kling AI, and there is no Kling 4.5 endpoint on Muapi. Use [Kling 4.0](https://muapi.ai/kling-4) today.

## Live Kling endpoints on Muapi

Fields below come from the Muapi model schemas for Kling 4.0.

| Workflow | Endpoint | Fields |
| --- | --- | --- |
| Text to video | `POST /api/v1/kling-4.0-text-to-video` | `prompt`, `duration` (3-30, default 5), `resolution` (`720p`/`1080p`/`4k`, default `720p`), `dynamic_range` (`sdr`/`hdr`), `aspect_ratio` (`16:9`/`9:16`/`1:1`/`21:9`) |
| Keyframe (first/last frame) to video | `POST /api/v1/kling-4.0-keyframe-to-video` | `prompt`, `image_url` (first frame, required), optional `keyframe_urls` (up to 8), `last_image`, `duration`, `resolution`, `dynamic_range` |
| Reference to video | `POST /api/v1/kling-4.0-reference-to-video` | `prompt`, `images_list` (up to 10), `videos_list` (up to 5), `keep_original_sound`, `elements`, `voices`, `duration`, `resolution`, `dynamic_range`, `aspect_ratio` |
| Poll result | `GET /api/v1/predictions/{request_id}/result` | path `request_id` |

All requests use the `x-api-key` header. In reference prompts, mention media as `@image_1`, `@video_1` or `@name`; in keyframe prompts use `@first_frame`, `@keyframe_1`, `@last_frame`.

List prices (per output second, checked 2026-12-04; confirm on [muapi.ai/kling-4](https://muapi.ai/kling-4) before relying on them): text/keyframe `$0.157` (720p), `$0.235` (1080p), `$0.549` (4k); reference-with-video `$0.094` / `$0.141` / `$0.329`; HDR adds a per-second surcharge at 1080p and 4k. A cheaper Flash tier exists; see [Cheapest Kling 4.0 API](https://muapi.ai/cheapest-kling-4-api).

## Installation

```bash
git clone https://github.com/Anil-matcha/Kling-4.5-API.git
cd Kling-4.5-API
pip install -r requirements.txt
export MUAPI_API_KEY="your_muapi_api_key"   # get one at https://muapi.ai/access-keys
```

## Python

```python
from kling_api import KlingAPI

api = KlingAPI()  # KLING_MODEL defaults to "kling-4.0"
job = api.text_to_video("A cinematic tracking shot of a silver sports car in a rainy city at night")
print(api.wait_for_completion(job["request_id"]))
```

```bash
python -m examples.text_to_video
MUAPI_INPUT_IMAGE_URL=https://example.com/a.jpg python -m examples.keyframe_to_video
MUAPI_REFERENCE_IMAGE_URL=https://example.com/a.jpg python -m examples.reference_to_video
```

## Switching models with KLING_MODEL

The client builds slugs as `<KLING_MODEL>-text-to-video`, `<KLING_MODEL>-keyframe-to-video` and `<KLING_MODEL>-reference-to-video`. The default is `kling-4.0`; `kling-4.0-flash` also works for text and reference (Flash has no keyframe route on Muapi today).

> **Unverified assumption:** if Muapi ever publishes Kling 4.5, the slugs might be `kling-4.5-*`. That naming is a guess, not a confirmed fact. Do not set `KLING_MODEL=kling-4.5` today; the request will be rejected because no such endpoint exists. Verify the real slug on [muapi.ai/kling-4.5](https://muapi.ai/kling-4.5) first.

## cURL

```bash
curl -X POST "https://api.muapi.ai/api/v1/kling-4.0-text-to-video" \
  -H "x-api-key: ${MUAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"prompt":"A lone astronaut in a field of bioluminescent flowers","aspect_ratio":"16:9","resolution":"720p","duration":5}'

# Response: {"request_id":"REQUEST_ID"}
curl "https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result" -H "x-api-key: ${MUAPI_API_KEY}"
```

## Node.js

```bash
MUAPI_API_KEY="your_muapi_api_key" node examples/poll.js
```

## Tests

```bash
pip install pytest && python -m pytest -q
```

The tests are mocked and make no network calls.

## FAQ

**Is the Kling 4.5 API available?** Not yet. It is in early access at Kling AI and Muapi has no Kling 4.5 endpoint.

**What can I use now?** Kling 4.0 text-, keyframe- and reference-to-video on Muapi.

**Will this repo work with Kling 4.5?** Possibly, by setting `KLING_MODEL`, but the Kling 4.5 slug and parameters are unknown until Muapi publishes them.

**Is this an official Kling SDK?** No. It is a client for Muapi's Kling endpoints.

## License

MIT. See [LICENSE](LICENSE).
