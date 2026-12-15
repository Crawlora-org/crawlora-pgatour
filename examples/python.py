import os

from crawlora_pgatour import PGATourClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PGATourClient(api_key=api_key) as client:
    schedule = client.schedule()
    print('schedule', schedule)
    schedule_seasons = client.schedule_seasons()
    print('schedule_seasons', schedule_seasons)
