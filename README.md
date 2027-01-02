# Kling 4.5 API: Python Client and Examples for Kling 4.5 Preview on Muapi

[![Powered by MuAPI](https://img.shields.io/badge/Powered%20by-MuAPI-6366f1?style=flat-square)](https://muapi.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

> **Status: Kling 4.5 Preview is live on [Muapi](https://muapi.ai)** with four endpoints: text-to-video, image-to-video, reference-to-video and draft-to-video. Videos run 3 to 45 seconds at 1080p, with a cheaper 480p Draft Mode you can convert to 1080p within 7 days. Kling 4.5 is a preview model, so limits and pricing may change; check [muapi.ai/kling-4.5](https://muapi.ai/kling-4.5). The Kling 4.0 endpoints are still supported by this client.

<!-- packages:start -->
## 📦 Install

| Model | Use | Install |
| --- | --- | --- |
| Kling 4.5 | JavaScript / TypeScript | [`npm install kling-4.5-api`](https://www.npmjs.com/package/kling-4.5-api) |
| Kling 4.5 | n8n | community node [`n8n-nodes-kling-4.5-api`](https://www.npmjs.com/package/n8n-nodes-kling-4.5-api) |

These call MuAPI's hosted API, which needs a [key](https://muapi.ai/access-keys); every run is billed.
<!-- packages:end -->

## Related Projects

- [Kling 4.5 API on Hugging Face](https://huggingface.co/Muapi/Kling-4.5-API) — model card, pricing and OpenAPI file
- [Kling-4.0-Flash-API](https://github.com/Anil-matcha/Kling-4.0-Flash-API): Python SDK and examples for the live Kling 4.0 and Kling 4.0 Flash endpoints.
- [Kling-Video-API](https://github.com/Anil-matcha/Kling-Video-API): Kling video generation examples on Muapi.
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI): open-source studio and model hub for generative image and video.

Sibling Kling 4.5 projects: [kling-4.5-comfyui](https://github.com/Anil-matcha/kling-4.5-comfyui), [kling-4.5-mcp](https://github.com/Anil-matcha/kling-4.5-mcp) and [n8n-nodes-kling-45](https://github.com/Anil-matcha/n8n-nodes-kling-45).

Links: [Muapi](https://muapi.ai) · [Kling 4.5 page](https://muapi.ai/kling-4.5) · [Kling 4.0 page](https://muapi.ai/kling-4) · [API keys](https://muapi.ai/access-keys)

## Is the Kling 4.5 API available?

Yes. Kling 4.5 Preview is live on Muapi.

## Kling 4.5 Preview endpoints

| Workflow | Endpoint | Fields |
| --- | --- | --- |
| Text to video | `POST /api/v1/kling-4.5-text-to-video` | `prompt` (required), `duration` (3-45, default 10), `resolution` (`480p`/`1080p`, default `1080p`), `aspect_ratio` (`auto`/`16:9`/`9:16`/`1:1`/`4:3`/`3:4`/`21:9`, default `16:9`) |
| Image to video | `POST /api/v1/kling-4.5-image-to-video` | `start_image_url` (required), optional `end_image_url`, optional `prompt`, `duration`, `resolution` |
| Reference to video | `POST /api/v1/kling-4.5-reference-to-video` | `prompt` (required), `images_list` (1-9 image URLs, required), `duration`, `resolution`, `aspect_ratio` (default `auto`) |
| Draft to video | `POST /api/v1/kling-4.5-draft-to-video` | `request_id` of a completed 480p generation from your account (under 7 days old); renders that exact video at 1080p, keeping its motion, audio, duration and aspect ratio |
| Poll result | `GET /api/v1/predictions/{request_id}/result` | path `request_id` |

All requests use the `x-api-key` header. In image-to-video prompts, `@image_1` is the start frame and `@image_2` the end frame. The start image is required and must be a publicly accessible URL; the end image is optional. In reference-to-video prompts, refer to the images by position as `@Image1`, `@Image2` and so on; they guide how characters, products and settings look and are not used as fixed frames.

**Pricing (per second of requested duration):** `$0.066` at 480p (Draft Mode), `$0.246` at 1080p. Converting a draft with draft-to-video costs `$0.246` per second of the draft's duration. A 10 second 1080p clip costs `$2.46`; a 10 second draft costs `$0.66`. Confirm current rates on [muapi.ai/kling-4.5](https://muapi.ai/kling-4.5).

**Draft Mode:** set `resolution` to `480p` to preview a prompt cheaply. When the draft completes, send its `request_id` to `kling-4.5-draft-to-video` within 7 days to get the 1080p version.

## Kling 4.0 endpoints (still available)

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
from kling_api import Kling45API

api = Kling45API()
job = api.text_to_video("A lighthouse keeper climbs a spiral staircase at dusk, lantern in hand", duration=10)
print(api.wait_for_completion(job["request_id"]))

# Reference images guide characters, products and settings
job = api.reference_to_video("@Image1 walks through a sunlit greenhouse", images_list=["https://example.com/character.png"])
print(api.wait_for_completion(job["request_id"]))

# Cheap 480p draft, then upgrade to 1080p
draft = api.text_to_video("A lone astronaut walks across a red desert", duration=8, resolution="480p")
api.wait_for_completion(draft["request_id"])
final = api.draft_to_video(draft["request_id"])
print(api.wait_for_completion(final["request_id"]))
```

```bash
python -m examples.text_to_video
MUAPI_START_IMAGE_URL=https://example.com/a.jpg python -m examples.image_to_video
python -m examples.draft_to_video
MUAPI_REFERENCE_IMAGE_URL=https://example.com/a.jpg python -m examples.reference_to_video
# Kling 4.0 (KlingAPI client)
MUAPI_INPUT_IMAGE_URL=https://example.com/a.jpg python -m examples.kling4_keyframe_to_video
MUAPI_REFERENCE_IMAGE_URL=https://example.com/a.jpg python -m examples.kling4_reference_to_video
```

## Kling 4.0 with KLING_MODEL

The `KlingAPI` client builds slugs as `<KLING_MODEL>-text-to-video`, `<KLING_MODEL>-keyframe-to-video` and `<KLING_MODEL>-reference-to-video`. The default is `kling-4.0`; `kling-4.0-flash` also works for text and reference. `Kling45API` ignores `KLING_MODEL` and always uses the `kling-4.5-*` endpoints.

## cURL

```bash
curl -X POST "https://api.muapi.ai/api/v1/kling-4.5-text-to-video" \
  -H "x-api-key: ${MUAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"prompt":"A lone astronaut in a field of bioluminescent flowers","aspect_ratio":"16:9","resolution":"1080p","duration":10}'

# Response: {"request_id":"REQUEST_ID","status":"processing"}
curl "https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result" -H "x-api-key: ${MUAPI_API_KEY}"

# Upgrade a completed 480p draft to 1080p
curl -X POST "https://api.muapi.ai/api/v1/kling-4.5-draft-to-video" \
  -H "x-api-key: ${MUAPI_API_KEY}" -H "Content-Type: application/json" \
  -d '{"request_id":"DRAFT_REQUEST_ID"}'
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

**Is the Kling 4.5 API available?** Yes. Kling 4.5 Preview is live on Muapi with text-to-video, image-to-video, reference-to-video and draft-to-video endpoints.

**How much does it cost?** $0.246 per second at 1080p and $0.066 per second at 480p Draft Mode, billed on the requested duration.

**How long can a video be?** 3 to 45 seconds per request.

**What is Draft Mode?** A 480p generation at a lower price. Convert it to 1080p with draft-to-video within 7 days.

**Is this an official Kling SDK?** No. It is a client for Muapi's Kling endpoints.

## License

MIT. See [LICENSE](LICENSE).
