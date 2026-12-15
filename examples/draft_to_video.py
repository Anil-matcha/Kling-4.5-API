from kling_api import Kling45API

api = Kling45API()
# 1. Preview the prompt cheaply as a 480p draft.
draft = api.text_to_video("A lone astronaut walks across a red desert at sunrise", duration=8, resolution="480p")
print("draft:", api.wait_for_completion(draft["request_id"]))

# 2. Happy with it? Convert the draft to 1080p within 14 days.
final = api.draft_to_video(draft["request_id"])
print("1080p:", api.wait_for_completion(final["request_id"]))
