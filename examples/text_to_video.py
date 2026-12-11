from kling_api import KlingAPI

api = KlingAPI()  # KLING_MODEL defaults to kling-4.0 (live)
job = api.text_to_video("A cinematic tracking shot of a silver sports car in a rain-soaked city at night")
print(api.wait_for_completion(job["request_id"]))
