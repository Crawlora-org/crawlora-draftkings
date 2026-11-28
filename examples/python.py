import os

from crawlora_draftkings import DraftKingsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DraftKingsClient(api_key=api_key) as client:
    casino_directory = client.casino_directory()
    print('casino_directory', casino_directory)
    casino_slots_guide = client.casino_slots_guide()
    print('casino_slots_guide', casino_slots_guide)
