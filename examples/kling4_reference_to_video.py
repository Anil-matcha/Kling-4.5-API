import os
from kling_api import KlingAPI

api = KlingAPI()
job = api.reference_to_video(
    "A cinematic product reveal of @image_1 with a slow camera orbit",
    images_list=[os.environ["MUAPI_REFERENCE_IMAGE_URL"]],
)
print(api.wait_for_completion(job["request_id"]))
