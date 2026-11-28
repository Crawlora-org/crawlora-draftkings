"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class DraftKingsClient(CrawloraClient):
    """Synchronous DraftKings API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-draftkings-python/0.1.0')
        super().__init__(*args, **kwargs)

    def casino_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-casino-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    def casino_slots_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-casino-slots-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def casino_slots_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-casino-slots-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def casino_cleopatra_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-casino-cleopatra-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def casino_wheel_of_fortune_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-casino-wheel-of-fortune-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def dfs_glossary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-dfs-glossary', params, response_type=response_type, timeout=timeout, headers=headers)

    def dfs_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-dfs-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def dfs_nfl_best_ball_featured_contests(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-dfs-nfl-best-ball-featured-contests', params, response_type=response_type, timeout=timeout, headers=headers)

    def dfs_rules_and_scoring(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-dfs-rules-and-scoring', params, response_type=response_type, timeout=timeout, headers=headers)

    def dfs_sports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-dfs-sports', params, response_type=response_type, timeout=timeout, headers=headers)

    def pick6_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-pick6-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    def pick6_rule_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-pick6-rule-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def pick6_sports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-pick6-sports', params, response_type=response_type, timeout=timeout, headers=headers)

    def predictions_availability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-predictions-availability', params, response_type=response_type, timeout=timeout, headers=headers)

    def predictions_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-predictions-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def predictions_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-predictions-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    def racing_race_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-racing-race-info', params, response_type=response_type, timeout=timeout, headers=headers)

    def racing_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-racing-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def racing_tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-racing-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-event-context', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-event-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    def featured_leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-featured-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    def futures(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-futures', params, response_type=response_type, timeout=timeout, headers=headers)

    def league_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-league-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    def live(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-live', params, response_type=response_type, timeout=timeout, headers=headers)

    def odds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-odds', params, response_type=response_type, timeout=timeout, headers=headers)

    def quick_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-quick-links', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('draftkings-teams', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncDraftKingsClient(AsyncCrawloraClient):
    """Asynchronous DraftKings API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-draftkings-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def casino_directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-casino-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    async def casino_slots_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-casino-slots-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def casino_slots_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-casino-slots-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def casino_cleopatra_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-casino-cleopatra-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def casino_wheel_of_fortune_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-casino-wheel-of-fortune-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dfs_glossary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-dfs-glossary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dfs_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-dfs-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dfs_nfl_best_ball_featured_contests(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-dfs-nfl-best-ball-featured-contests', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dfs_rules_and_scoring(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-dfs-rules-and-scoring', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dfs_sports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-dfs-sports', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pick6_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-pick6-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pick6_rule_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-pick6-rule-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pick6_sports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-pick6-sports', params, response_type=response_type, timeout=timeout, headers=headers)

    async def predictions_availability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-predictions-availability', params, response_type=response_type, timeout=timeout, headers=headers)

    async def predictions_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-predictions-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def predictions_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-predictions-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    async def racing_race_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-racing-race-info', params, response_type=response_type, timeout=timeout, headers=headers)

    async def racing_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-racing-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def racing_tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-racing-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-event-context', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-event-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def featured_leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-featured-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def futures(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-futures', params, response_type=response_type, timeout=timeout, headers=headers)

    async def league_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-league-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def live(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-live', params, response_type=response_type, timeout=timeout, headers=headers)

    async def odds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-odds', params, response_type=response_type, timeout=timeout, headers=headers)

    async def quick_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-quick-links', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('draftkings-teams', params, response_type=response_type, timeout=timeout, headers=headers)
