import os

from kling_api import Kling45API

api = Kling45API()
job = api.reference_to_video(
    "@Image1 walks through a sunlit greenhouse and smiles at the camera",
    images_list=[os.environ["MUAPI_REFERENCE_IMAGE_URL"]],
    duration=10,
)
print(api.wait_for_completion(job["request_id"]))
