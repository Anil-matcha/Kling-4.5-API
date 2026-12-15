from kling_api import Kling45API

api = Kling45API()
# resolution="480p" makes a cheap draft ($0.066/s); the default 1080p is $0.246/s.
job = api.text_to_video("A lighthouse keeper climbs a spiral staircase at dusk, lantern in hand, as waves crash below",
                        duration=10, resolution="1080p")
print(api.wait_for_completion(job["request_id"]))
