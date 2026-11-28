# Crawlora DraftKings JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `31`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| draftkings | `draftkings.casinoDirectory` | `draftkings-casino-directory` | `GET /draftkings/casino/directory` | none | `ApiKeyAuth` | `DraftkingsCasinoDirectoryResponse` |  |
| draftkings | `draftkings.casinoSlotsGuide` | `draftkings-casino-slots-guide` | `GET /draftkings/casino/slots-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoSlotsGuideResponse` |  |
| draftkings | `draftkings.casinoSlotsCategories` | `draftkings-casino-slots-categories` | `GET /draftkings/casino/slots/categories` | none | `ApiKeyAuth` | `DraftkingsCasinoSlotsCategoriesResponse` |  |
| draftkings | `draftkings.casinoCleopatraGuide` | `draftkings-casino-cleopatra-guide` | `GET /draftkings/casino/slots/cleopatra-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoCleopatraGuideResponse` |  |
| draftkings | `draftkings.casinoWheelOfFortuneGuide` | `draftkings-casino-wheel-of-fortune-guide` | `GET /draftkings/casino/slots/wheel-of-fortune-guide` | none | `ApiKeyAuth` | `DraftkingsCasinoWheelOfFortuneGuideResponse` |  |
| draftkings | `draftkings.dfsGlossary` | `draftkings-dfs-glossary` | `GET /draftkings/dfs/glossary` | none | `ApiKeyAuth` | `DraftkingsDfsGlossaryResponse` |  |
| draftkings | `draftkings.dfsGuide` | `draftkings-dfs-guide` | `GET /draftkings/dfs/guide` | none | `ApiKeyAuth` | `DraftkingsDfsGuideResponse` |  |
| draftkings | `draftkings.dfsNflBestBallFeaturedContests` | `draftkings-dfs-nfl-best-ball-featured-contests` | `GET /draftkings/dfs/nfl-best-ball/featured-contests` | none | `ApiKeyAuth` | `DraftkingsDfsNflBestBallFeaturedContestsResponse` |  |
| draftkings | `draftkings.dfsRulesAndScoring` | `draftkings-dfs-rules-and-scoring` | `GET /draftkings/dfs/rules-and-scoring` | none | `ApiKeyAuth` | `DraftkingsDfsRulesAndScoringResponse` |  |
| draftkings | `draftkings.dfsSports` | `draftkings-dfs-sports` | `GET /draftkings/dfs/sports` | none | `ApiKeyAuth` | `DraftkingsDfsSportsResponse` |  |
| draftkings | `draftkings.pick6Rules` | `draftkings-pick6-rules` | `GET /draftkings/pick6/rules` | none | `ApiKeyAuth` | `DraftkingsPick6RulesResponse` |  |
| draftkings | `draftkings.pick6RulePage` | `draftkings-pick6-rule-page` | `GET /draftkings/pick6/rules/{slug}` | `slug` (path "nfl" \| "nba" \| "nhl" \| "pga-full-tournament" \| "pga-single-round" \| "mlb" \| "wnba" \| "nascar" \| "cfb" \| "cbb" \| "soccer" \| "valorant" \| "miscellaneous" \| "league-of-legends" \| "counter-strike" \| "call-of-duty" \| "nfl-season-long" \| "nba-season-long" required) | `ApiKeyAuth` | `DraftkingsPick6RulePageResponse` |  |
| draftkings | `draftkings.pick6Sports` | `draftkings-pick6-sports` | `GET /draftkings/pick6/sports` | none | `ApiKeyAuth` | `DraftkingsPick6SportsResponse` |  |
| draftkings | `draftkings.predictionsAvailability` | `draftkings-predictions-availability` | `GET /draftkings/predictions/availability` | none | `ApiKeyAuth` | `DraftkingsPredictionsAvailabilityResponse` |  |
| draftkings | `draftkings.predictionsCategories` | `draftkings-predictions-categories` | `GET /draftkings/predictions/categories` | none | `ApiKeyAuth` | `DraftkingsPredictionsCategoriesResponse` |  |
| draftkings | `draftkings.predictionsRules` | `draftkings-predictions-rules` | `GET /draftkings/predictions/rules` | none | `ApiKeyAuth` | `DraftkingsPredictionsRulesResponse` |  |
| draftkings | `draftkings.racingRaceInfo` | `draftkings-racing-race-info` | `GET /draftkings/racing/race/{race_id}` | `race_id` (path number required) | `ApiKeyAuth` | `DraftkingsRacingRaceInfoResponse` |  |
| draftkings | `draftkings.racingSchedule` | `draftkings-racing-schedule` | `GET /draftkings/racing/schedule` | none | `ApiKeyAuth` | `DraftkingsRacingScheduleResponse` |  |
| draftkings | `draftkings.racingTracks` | `draftkings-racing-tracks` | `GET /draftkings/racing/tracks` | none | `ApiKeyAuth` | `DraftkingsRacingTracksResponse` |  |
| draftkings | `draftkings.event` | `draftkings-event` | `GET /draftkings/sportsbook/event` | `event_id` (query string required) | `ApiKeyAuth` | `DraftkingsEventResponse` |  |
| draftkings | `draftkings.eventContext` | `draftkings-event-context` | `GET /draftkings/sportsbook/event-context` | `event_id` (query string required) | `ApiKeyAuth` | `DraftkingsEventContextResponse` |  |
| draftkings | `draftkings.eventMarkets` | `draftkings-event-markets` | `GET /draftkings/sportsbook/event-markets` | `event_id` (query string required)<br>`subcategory_id` (query string required) | `ApiKeyAuth` | `DraftkingsEventMarketsResponse` |  |
| draftkings | `draftkings.featuredLeagues` | `draftkings-featured-leagues` | `GET /draftkings/sportsbook/featured-leagues` | none | `ApiKeyAuth` | `DraftkingsFeaturedLeaguesResponse` |  |
| draftkings | `draftkings.futures` | `draftkings-futures` | `GET /draftkings/sportsbook/futures` | `league_id` (query string required)<br>`subcategory_id` (query string required) | `ApiKeyAuth` | `DraftkingsFuturesResponse` |  |
| draftkings | `draftkings.leagueEvents` | `draftkings-league-events` | `GET /draftkings/sportsbook/league-events` | `league_id` (query string required) | `ApiKeyAuth` | `DraftkingsLeagueEventsResponse` |  |
| draftkings | `draftkings.leagues` | `draftkings-leagues` | `GET /draftkings/sportsbook/leagues` | none | `ApiKeyAuth` | `DraftkingsLeaguesResponse` |  |
| draftkings | `draftkings.live` | `draftkings-live` | `GET /draftkings/sportsbook/live` | none | `ApiKeyAuth` | `DraftkingsLiveResponse` |  |
| draftkings | `draftkings.odds` | `draftkings-odds` | `GET /draftkings/sportsbook/odds` | `league_id` (query string required) | `ApiKeyAuth` | `DraftkingsOddsResponse` |  |
| draftkings | `draftkings.quickLinks` | `draftkings-quick-links` | `GET /draftkings/sportsbook/quick-links` | none | `ApiKeyAuth` | `DraftkingsQuickLinksResponse` |  |
| draftkings | `draftkings.team` | `draftkings-team` | `GET /draftkings/sportsbook/team` | `team_id` (query string required)<br>`sport` (query "football" \| "hockey" \| "basketball" \| "baseball" required)<br>`slug` (query string required) | `ApiKeyAuth` | `DraftkingsTeamResponse` |  |
| draftkings | `draftkings.teams` | `draftkings-teams` | `GET /draftkings/sportsbook/teams` | `league` (query "nfl" \| "nhl" \| "nba" \| "cbb" \| "mlb" \| "cfb" required) | `ApiKeyAuth` | `DraftkingsTeamsResponse` |  |
