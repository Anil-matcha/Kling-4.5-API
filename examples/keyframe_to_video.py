import os
from kling_api import KlingAPI

api = KlingAPI()
job = api.keyframe_to_video(
    "The camera slowly pushes in as the subject turns toward the light",
    os.environ["MUAPI_INPUT_IMAGE_URL"],
    last_image=os.getenv("MUAPI_LAST_IMAGE_URL"),
)
print(api.wait_for_completion(job["request_id"]))
