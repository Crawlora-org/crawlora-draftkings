# Crawlora DraftKings API client for Ruby (`crawlora-draftkings`)

This Ruby gem calls Crawlora's hosted DraftKings API at `https://api.crawlora.net/api/v1`. It exposes 31 endpoints covering public sportsbook, racing, daily fantasy, Pick6, casino, and prediction-market catalogues; it does not call or scrape DraftKings directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-pricing)

## Install

```ruby
gem "crawlora-draftkings"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/draftkings"

client = Crawlora::Draftkings::Client.new
result = client.request("draftkings-casino-directory", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 31 API operations.

```ruby
client = Crawlora::Draftkings::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported DraftKings API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-draftkings) for account setup, the API operation reference, and release history.
