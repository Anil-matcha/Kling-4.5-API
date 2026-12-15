import os

from kling_api import Kling45API

api = Kling45API()
job = api.image_to_video(
    "The camera slowly pushes in on @image_1 as a gentle breeze moves through the scene",
    start_image_url=os.environ["MUAPI_START_IMAGE_URL"],
    end_image_url=os.getenv("MUAPI_END_IMAGE_URL"),
    duration=10,
)
print(api.wait_for_completion(job["request_id"]))
