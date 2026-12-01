# crawlora-draftkings — DraftKings API client for Python

Python client for Crawlora's hosted DraftKings API. It exposes 31 API endpoints covering public sportsbook, racing, daily fantasy, Pick6, casino, and prediction-market catalogues. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-homepage); the package does not run a browser or scrape
DraftKings locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
DraftKings or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-pricing)

## Install

```sh
python -m pip install crawlora-draftkings
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_draftkings import DraftKingsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DraftKingsClient(api_key=api_key) as client:
    result_1 = client.casino_directory()
    print(result_1)
    result_2 = client.casino_slots_guide()
    print(result_2)
```

The package also exports `Client` as an alias for `DraftKingsClient`. Operation
methods are available directly in snake_case and through the `draftkings`
group. The async package client is `AsyncDraftKingsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_draftkings import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.casino_directory()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/examples/python.py) for a complete usage example.

## Supported DraftKings API endpoints

This package exposes every route below through direct snake_case methods and the `draftkings` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/draftkings/casino/directory` | `draftkings-casino-directory` | DraftKings Casino slots directory |
| `GET` | `/draftkings/casino/slots-guide` | `draftkings-casino-slots-guide` | DraftKings Casino slots guide |
| `GET` | `/draftkings/casino/slots/categories` | `draftkings-casino-slots-categories` | DraftKings Casino slot categories |
| `GET` | `/draftkings/casino/slots/cleopatra-guide` | `draftkings-casino-cleopatra-guide` | DraftKings Cleopatra slot guide |
| `GET` | `/draftkings/casino/slots/wheel-of-fortune-guide` | `draftkings-casino-wheel-of-fortune-guide` | DraftKings Wheel of Fortune slot guide |
| `GET` | `/draftkings/dfs/glossary` | `draftkings-dfs-glossary` | DraftKings Daily Fantasy glossary |
| `GET` | `/draftkings/dfs/guide` | `draftkings-dfs-guide` | DraftKings Daily Fantasy guide |
| `GET` | `/draftkings/dfs/nfl-best-ball/featured-contests` | `draftkings-dfs-nfl-best-ball-featured-contests` | DraftKings NFL Best Ball featured contests |
| `GET` | `/draftkings/dfs/rules-and-scoring` | `draftkings-dfs-rules-and-scoring` | DraftKings DFS Rules & Scoring |
| `GET` | `/draftkings/dfs/sports` | `draftkings-dfs-sports` | DraftKings Daily Fantasy sports catalog |
| `GET` | `/draftkings/pick6/rules` | `draftkings-pick6-rules` | DraftKings Pick6 rules |
| `GET` | `/draftkings/pick6/rules/{slug}` | `draftkings-pick6-rule-page` | DraftKings Pick6 sport-specific rules |
| `GET` | `/draftkings/pick6/sports` | `draftkings-pick6-sports` | DraftKings Pick6 sport directory |
| `GET` | `/draftkings/predictions/availability` | `draftkings-predictions-availability` | DraftKings Predictions availability map |
| `GET` | `/draftkings/predictions/categories` | `draftkings-predictions-categories` | DraftKings Predictions categories |
| `GET` | `/draftkings/predictions/rules` | `draftkings-predictions-rules` | DraftKings Predictions rules and settlement sources |
| `GET` | `/draftkings/racing/race/{race_id}` | `draftkings-racing-race-info` | DraftKings Racing race card and results |
| `GET` | `/draftkings/racing/schedule` | `draftkings-racing-schedule` | DraftKings Racing schedule |
| `GET` | `/draftkings/racing/tracks` | `draftkings-racing-tracks` | DraftKings Racing tracks |
| `GET` | `/draftkings/sportsbook/event` | `draftkings-event` | DraftKings Sportsbook event |
| `GET` | `/draftkings/sportsbook/event-context` | `draftkings-event-context` | DraftKings Sportsbook event context |
| `GET` | `/draftkings/sportsbook/event-markets` | `draftkings-event-markets` | DraftKings Sportsbook event markets |
| `GET` | `/draftkings/sportsbook/featured-leagues` | `draftkings-featured-leagues` | DraftKings Sportsbook featured leagues |
| `GET` | `/draftkings/sportsbook/futures` | `draftkings-futures` | DraftKings Sportsbook futures |
| `GET` | `/draftkings/sportsbook/league-events` | `draftkings-league-events` | DraftKings Sportsbook league event directory |
| `GET` | `/draftkings/sportsbook/leagues` | `draftkings-leagues` | DraftKings Sportsbook sports and leagues |
| `GET` | `/draftkings/sportsbook/live` | `draftkings-live` | DraftKings Sportsbook live events |
| `GET` | `/draftkings/sportsbook/odds` | `draftkings-odds` | DraftKings Sportsbook odds |
| `GET` | `/draftkings/sportsbook/quick-links` | `draftkings-quick-links` | DraftKings Sportsbook quick links |
| `GET` | `/draftkings/sportsbook/team` | `draftkings-team` | DraftKings Sportsbook team |
| `GET` | `/draftkings/sportsbook/teams` | `draftkings-teams` | DraftKings Sportsbook league teams |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
