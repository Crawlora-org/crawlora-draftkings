# Crawlora DraftKings Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `31`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| draftkings | `draftkings.casino_directory` | `draftkings-casino-directory` | `GET /draftkings/casino/directory` | none | `ApiKeyAuth` | `DraftkingsCasinoDirectoryResponse` |  |
| draftkings | `draftkings.casino_slots_guide` | `draftkings-casino-slots-guide` | `GET /draftkings/casino/slots-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoSlotsGuideResponse` |  |
| draftkings | `draftkings.casino_slots_categories` | `draftkings-casino-slots-categories` | `GET /draftkings/casino/slots/categories` | none | `ApiKeyAuth` | `DraftkingsCasinoSlotsCategoriesResponse` |  |
| draftkings | `draftkings.casino_cleopatra_guide` | `draftkings-casino-cleopatra-guide` | `GET /draftkings/casino/slots/cleopatra-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoCleopatraGuideResponse` |  |
| draftkings | `draftkings.casino_wheel_of_fortune_guide` | `draftkings-casino-wheel-of-fortune-guide` | `GET /draftkings/casino/slots/wheel-of-fortune-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoWheelOfFortuneGuideResponse` |  |
| draftkings | `draftkings.dfs_glossary` | `draftkings-dfs-glossary` | `GET /draftkings/dfs/glossary` | none | `ApiKeyAuth` | `DraftkingsDfsGlossaryResponse` |  |
| draftkings | `draftkings.dfs_guide` | `draftkings-dfs-guide` | `GET /draftkings/dfs/guide` | none | `ApiKeyAuth` | `DraftkingsDfsGuideResponse` |  |
| draftkings | `draftkings.dfs_nfl_best_ball_featured_contests` | `draftkings-dfs-nfl-best-ball-featured-contests` | `GET /draftkings/dfs/nfl-best-ball/featured-contests` | none | `ApiKeyAuth` | `DraftkingsDfsNflBestBallFeaturedContestsResponse` |  |
| draftkings | `draftkings.dfs_rules_and_scoring` | `draftkings-dfs-rules-and-scoring` | `GET /draftkings/dfs/rules-and-scoring` | none | `ApiKeyAuth` | `DraftkingsDfsRulesAndScoringResponse` |  |
| draftkings | `draftkings.dfs_sports` | `draftkings-dfs-sports` | `GET /draftkings/dfs/sports` | none | `ApiKeyAuth` | `DraftkingsDfsSportsResponse` |  |
| draftkings | `draftkings.pick6_rules` | `draftkings-pick6-rules` | `GET /draftkings/pick6/rules` | none | `ApiKeyAuth` | `DraftkingsPick6RulesResponse` |  |
| draftkings | `draftkings.pick6_rule_page` | `draftkings-pick6-rule-page` | `GET /draftkings/pick6/rules/{slug}` | `slug` (path String enum{nfl, nba, nhl, pga-full-tournament, pga-single-round, mlb, wnba, nascar, cfb, cbb, soccer, valorant, miscellaneous, league-of-legends, counter-strike, call-of-duty, nfl-season-long, nba-season-long} required) | `ApiKeyAuth` | `DraftkingsPick6RulePageResponse` |  |
| draftkings | `draftkings.pick6_sports` | `draftkings-pick6-sports` | `GET /draftkings/pick6/sports` | none | `ApiKeyAuth` | `DraftkingsPick6SportsResponse` |  |
| draftkings | `draftkings.predictions_availability` | `draftkings-predictions-availability` | `GET /draftkings/predictions/availability` | none | `ApiKeyAuth` | `DraftkingsPredictionsAvailabilityResponse` |  |
| draftkings | `draftkings.predictions_categories` | `draftkings-predictions-categories` | `GET /draftkings/predictions/categories` | none | `ApiKeyAuth` | `DraftkingsPredictionsCategoriesResponse` |  |
| draftkings | `draftkings.predictions_rules` | `draftkings-predictions-rules` | `GET /draftkings/predictions/rules` | none | `ApiKeyAuth` | `DraftkingsPredictionsRulesResponse` |  |
| draftkings | `draftkings.racing_race_info` | `draftkings-racing-race-info` | `GET /draftkings/racing/race/{race_id}` | `race_id` (path i64 required) | `ApiKeyAuth` | `DraftkingsRacingRaceInfoResponse` |  |
| draftkings | `draftkings.racing_schedule` | `draftkings-racing-schedule` | `GET /draftkings/racing/schedule` | none | `ApiKeyAuth` | `DraftkingsRacingScheduleResponse` |  |
| draftkings | `draftkings.racing_tracks` | `draftkings-racing-tracks` | `GET /draftkings/racing/tracks` | none | `ApiKeyAuth` | `DraftkingsRacingTracksResponse` |  |
| draftkings | `draftkings.event` | `draftkings-event` | `GET /draftkings/sportsbook/event` | `event_id` (query String required) | `ApiKeyAuth` | `DraftkingsEventResponse` |  |
| draftkings | `draftkings.event_context` | `draftkings-event-context` | `GET /draftkings/sportsbook/event-context` | `event_id` (query String required) | `ApiKeyAuth` | `DraftkingsEventContextResponse` |  |
| draftkings | `draftkings.event_markets` | `draftkings-event-markets` | `GET /draftkings/sportsbook/event-markets` | `event_id` (query String required)<br>`subcategory_id` (query String required) | `ApiKeyAuth` | `DraftkingsEventMarketsResponse` |  |
| draftkings | `draftkings.featured_leagues` | `draftkings-featured-leagues` | `GET /draftkings/sportsbook/featured-leagues` | none | `ApiKeyAuth` | `DraftkingsFeaturedLeaguesResponse` |  |
| draftkings | `draftkings.futures` | `draftkings-futures` | `GET /draftkings/sportsbook/futures` | `league_id` (query String required)<br>`subcategory_id` (query String required) | `ApiKeyAuth` | `DraftkingsFuturesResponse` |  |
| draftkings | `draftkings.league_events` | `draftkings-league-events` | `GET /draftkings/sportsbook/league-events` | `league_id` (query String required) | `ApiKeyAuth` | `DraftkingsLeagueEventsResponse` |  |
| draftkings | `draftkings.leagues` | `draftkings-leagues` | `GET /draftkings/sportsbook/leagues` | none | `ApiKeyAuth` | `DraftkingsLeaguesResponse` |  |
| draftkings | `draftkings.live` | `draftkings-live` | `GET /draftkings/sportsbook/live` | none | `ApiKeyAuth` | `DraftkingsLiveResponse` |  |
| draftkings | `draftkings.odds` | `draftkings-odds` | `GET /draftkings/sportsbook/odds` | `league_id` (query String required) | `ApiKeyAuth` | `DraftkingsOddsResponse` |  |
| draftkings | `draftkings.quick_links` | `draftkings-quick-links` | `GET /draftkings/sportsbook/quick-links` | none | `ApiKeyAuth` | `DraftkingsQuickLinksResponse` |  |
| draftkings | `draftkings.team` | `draftkings-team` | `GET /draftkings/sportsbook/team` | `team_id` (query String required)<br>`sport` (query String enum{football, hockey, basketball, baseball} required)<br>`slug` (query String required) | `ApiKeyAuth` | `DraftkingsTeamResponse` |  |
| draftkings | `draftkings.teams` | `draftkings-teams` | `GET /draftkings/sportsbook/teams` | `league` (query String enum{nfl, nhl, nba, cbb, mlb, cfb} required) | `ApiKeyAuth` | `DraftkingsTeamsResponse` |  |
