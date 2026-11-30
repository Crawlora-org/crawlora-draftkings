# DraftKings API endpoint reference and client usage

This reference lists all 31 public DraftKings API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/draftkings`, `crawlora-draftkings`, and `crawlora-draftkings` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape DraftKings locally; Crawlora is independent from and not endorsed by DraftKings or its owners.

The package tracks the public API contract revision `sha256:014229576ba3c74751e3381478fb8da30081cd0d1c514894b0ca83eb56dc23bc` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `draftkings`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `casinoCleopatraGuide` | `casino_cleopatra_guide` | `draftkings.casino_cleopatra_guide` | `GET /draftkings/casino/slots/cleopatra-guide` | — | DraftKings Cleopatra slot guide |
| `casinoDirectory` | `casino_directory` | `draftkings.casino_directory` | `GET /draftkings/casino/directory` | — | DraftKings Casino slots directory |
| `casinoSlotsCategories` | `casino_slots_categories` | `draftkings.casino_slots_categories` | `GET /draftkings/casino/slots/categories` | — | DraftKings Casino slot categories |
| `casinoSlotsGuide` | `casino_slots_guide` | `draftkings.casino_slots_guide` | `GET /draftkings/casino/slots-guide` | — | DraftKings Casino slots guide |
| `casinoWheelOfFortuneGuide` | `casino_wheel_of_fortune_guide` | `draftkings.casino_wheel_of_fortune_guide` | `GET /draftkings/casino/slots/wheel-of-fortune-guide` | — | DraftKings Wheel of Fortune slot guide |
| `dfsGlossary` | `dfs_glossary` | `draftkings.dfs_glossary` | `GET /draftkings/dfs/glossary` | — | DraftKings Daily Fantasy glossary |
| `dfsGuide` | `dfs_guide` | `draftkings.dfs_guide` | `GET /draftkings/dfs/guide` | — | DraftKings Daily Fantasy guide |
| `dfsNflBestBallFeaturedContests` | `dfs_nfl_best_ball_featured_contests` | `draftkings.dfs_nfl_best_ball_featured_contests` | `GET /draftkings/dfs/nfl-best-ball/featured-contests` | — | DraftKings NFL Best Ball featured contests |
| `dfsRulesAndScoring` | `dfs_rules_and_scoring` | `draftkings.dfs_rules_and_scoring` | `GET /draftkings/dfs/rules-and-scoring` | — | DraftKings DFS Rules & Scoring |
| `dfsSports` | `dfs_sports` | `draftkings.dfs_sports` | `GET /draftkings/dfs/sports` | — | DraftKings Daily Fantasy sports catalog |
| `event` | `event` | `draftkings.event` | `GET /draftkings/sportsbook/event` | `event_id` (query, required) | DraftKings Sportsbook event |
| `eventContext` | `event_context` | `draftkings.event_context` | `GET /draftkings/sportsbook/event-context` | `event_id` (query, required) | DraftKings Sportsbook event context |
| `eventMarkets` | `event_markets` | `draftkings.event_markets` | `GET /draftkings/sportsbook/event-markets` | `event_id` (query, required), `subcategory_id` (query, required) | DraftKings Sportsbook event markets |
| `featuredLeagues` | `featured_leagues` | `draftkings.featured_leagues` | `GET /draftkings/sportsbook/featured-leagues` | — | DraftKings Sportsbook featured leagues |
| `futures` | `futures` | `draftkings.futures` | `GET /draftkings/sportsbook/futures` | `league_id` (query, required), `subcategory_id` (query, required) | DraftKings Sportsbook futures |
| `leagueEvents` | `league_events` | `draftkings.league_events` | `GET /draftkings/sportsbook/league-events` | `league_id` (query, required) | DraftKings Sportsbook league event directory |
| `leagues` | `leagues` | `draftkings.leagues` | `GET /draftkings/sportsbook/leagues` | — | DraftKings Sportsbook sports and leagues |
| `live` | `live` | `draftkings.live` | `GET /draftkings/sportsbook/live` | — | DraftKings Sportsbook live events |
| `odds` | `odds` | `draftkings.odds` | `GET /draftkings/sportsbook/odds` | `league_id` (query, required) | DraftKings Sportsbook odds |
| `pick6RulePage` | `pick6_rule_page` | `draftkings.pick6_rule_page` | `GET /draftkings/pick6/rules/{slug}` | `slug` (path, required; values: `nfl`, `nba`, `nhl`, `pga-full-tournament`, `pga-single-round`, `mlb`, `wnba`, `nascar`, `cfb`, `cbb`, `soccer`, `valorant`, `miscellaneous`, `league-of-legends`, `counter-strike`, `call-of-duty`, `nfl-season-long`, `nba-season-long`) | DraftKings Pick6 sport-specific rules |
| `pick6Rules` | `pick6_rules` | `draftkings.pick6_rules` | `GET /draftkings/pick6/rules` | — | DraftKings Pick6 rules |
| `pick6Sports` | `pick6_sports` | `draftkings.pick6_sports` | `GET /draftkings/pick6/sports` | — | DraftKings Pick6 sport directory |
| `predictionsAvailability` | `predictions_availability` | `draftkings.predictions_availability` | `GET /draftkings/predictions/availability` | — | DraftKings Predictions availability map |
| `predictionsCategories` | `predictions_categories` | `draftkings.predictions_categories` | `GET /draftkings/predictions/categories` | — | DraftKings Predictions categories |
| `predictionsRules` | `predictions_rules` | `draftkings.predictions_rules` | `GET /draftkings/predictions/rules` | — | DraftKings Predictions rules and settlement sources |
| `quickLinks` | `quick_links` | `draftkings.quick_links` | `GET /draftkings/sportsbook/quick-links` | — | DraftKings Sportsbook quick links |
| `racingRaceInfo` | `racing_race_info` | `draftkings.racing_race_info` | `GET /draftkings/racing/race/{race_id}` | `race_id` (path, required) | DraftKings Racing race card and results |
| `racingSchedule` | `racing_schedule` | `draftkings.racing_schedule` | `GET /draftkings/racing/schedule` | — | DraftKings Racing schedule |
| `racingTracks` | `racing_tracks` | `draftkings.racing_tracks` | `GET /draftkings/racing/tracks` | — | DraftKings Racing tracks |
| `team` | `team` | `draftkings.team` | `GET /draftkings/sportsbook/team` | `team_id` (query, required), `sport` (query, required; values: `football`, `hockey`, `basketball`, `baseball`), `slug` (query, required) | DraftKings Sportsbook team |
| `teams` | `teams` | `draftkings.teams` | `GET /draftkings/sportsbook/teams` | `league` (query, required; values: `nfl`, `nhl`, `nba`, `cbb`, `mlb`, `cfb`) | DraftKings Sportsbook league teams |

## Client forms

- JavaScript: import `DraftKingsClient` (also exported as `Client`) from `@crawlora-org/draftkings`; use `new DraftKingsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `DraftKingsClient` (also exported as `Client`) from `crawlora_draftkings`; use `with DraftKingsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncDraftKingsClient`, used with `async with` and `await`.
- Rust: add `crawlora-draftkings` with Cargo; import `Client` and the generated operation parameter struct, then call `client.draftkings.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-draftkings/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
