from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSportsbookTeamsResponseDoc = TypedDict('ModelSportsbookTeamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookTeamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookTeamsResponse = TypedDict('ModelSportsbookTeamsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'teams': NotRequired[list[ModelSportsbookTeam]],
}, total=False)

ModelSportsbookTeam = TypedDict('ModelSportsbookTeam', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSportsbookTeamResponseDoc = TypedDict('ModelSportsbookTeamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookTeamDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookTeamDetailResponse = TypedDict('ModelSportsbookTeamDetailResponse', {
    'abbreviation': NotRequired[str],
    'city': NotRequired[str],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'leagues': NotRequired[list[ModelSportsbookTeamLeagueRef]],
    'name': NotRequired[str],
    'primary_color': NotRequired[str],
    'secondary_color': NotRequired[str],
    'short_name': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'sport_id': NotRequired[str],
}, total=False)

ModelSportsbookTeamLeagueRef = TypedDict('ModelSportsbookTeamLeagueRef', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportsbookQuickLinksResponseDoc = TypedDict('ModelSportsbookQuickLinksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookQuickLinksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookQuickLinksResponse = TypedDict('ModelSportsbookQuickLinksResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'links': NotRequired[list[ModelSportsbookQuickLink]],
    'source_url': NotRequired[str],
}, total=False)

ModelSportsbookQuickLink = TypedDict('ModelSportsbookQuickLink', {
    'league_id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'sport_id': NotRequired[str],
}, total=False)

ModelSportsbookOddsResponseDoc = TypedDict('ModelSportsbookOddsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookOddsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookOddsResponse = TypedDict('ModelSportsbookOddsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelSportsbookEvent]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'league_id': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelSportsbookEvent = TypedDict('ModelSportsbookEvent', {
    'id': NotRequired[str],
    'markets': NotRequired[list[ModelSportsbookMarket]],
    'name': NotRequired[str],
    'participants': NotRequired[list[ModelSportsbookParticipant]],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelSportsbookParticipant = TypedDict('ModelSportsbookParticipant', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'role': NotRequired[str],
}, total=False)

ModelSportsbookMarket = TypedDict('ModelSportsbookMarket', {
    'id': NotRequired[str],
    'selections': NotRequired[list[ModelSportsbookSelection]],
    'subcategory_id': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSportsbookSelection = TypedDict('ModelSportsbookSelection', {
    'label': NotRequired[str],
    'odds': NotRequired[ModelSportsbookOdds],
    'outcome_type': NotRequired[str],
    'points': NotRequired[float],
}, total=False)

ModelSportsbookOdds = TypedDict('ModelSportsbookOdds', {
    'american': NotRequired[str],
    'decimal': NotRequired[str],
    'fractional': NotRequired[str],
}, total=False)

ModelSportsbookLiveResponseDoc = TypedDict('ModelSportsbookLiveResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookLiveResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookLiveResponse = TypedDict('ModelSportsbookLiveResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelSportsbookLiveEvent]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelSportsbookLiveEvent = TypedDict('ModelSportsbookLiveEvent', {
    'categories': NotRequired[list[ModelSportsbookMarketCategory]],
    'id': NotRequired[str],
    'league_id': NotRequired[str],
    'markets': NotRequired[list[ModelSportsbookMarket]],
    'name': NotRequired[str],
    'participants': NotRequired[list[ModelSportsbookParticipant]],
    'period': NotRequired[str],
    'score': NotRequired[ModelSportsbookLiveScore],
    'sport_id': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'subcategories': NotRequired[list[ModelSportsbookMarketSubcategory]],
}, total=False)

ModelSportsbookMarketSubcategory = TypedDict('ModelSportsbookMarketSubcategory', {
    'category_id': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSportsbookLiveScore = TypedDict('ModelSportsbookLiveScore', {
    'current': NotRequired[ModelSportsbookLiveScoreLine],
    'on_serve': NotRequired[str],
    'periods': NotRequired[list[ModelSportsbookLiveScorePeriod]],
}, total=False)

ModelSportsbookLiveScorePeriod = TypedDict('ModelSportsbookLiveScorePeriod', {
    'away': NotRequired[str],
    'home': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSportsbookLiveScoreLine = TypedDict('ModelSportsbookLiveScoreLine', {
    'away': NotRequired[str],
    'home': NotRequired[str],
}, total=False)

ModelSportsbookMarketCategory = TypedDict('ModelSportsbookMarketCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSportsbookLeaguesResponseDoc = TypedDict('ModelSportsbookLeaguesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookLeaguesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookLeaguesResponse = TypedDict('ModelSportsbookLeaguesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'sports': NotRequired[list[ModelSportsbookSport]],
}, total=False)

ModelSportsbookSport = TypedDict('ModelSportsbookSport', {
    'id': NotRequired[str],
    'leagues': NotRequired[list[ModelSportsbookLeague]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportsbookLeague = TypedDict('ModelSportsbookLeague', {
    'has_live_offers': NotRequired[bool],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelSportsbookLeagueEventsResponseDoc = TypedDict('ModelSportsbookLeagueEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookLeagueEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookLeagueEventsResponse = TypedDict('ModelSportsbookLeagueEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelSportsbookLeagueEvent]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'league_id': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'sport_id': NotRequired[str],
}, total=False)

ModelSportsbookLeagueEvent = TypedDict('ModelSportsbookLeagueEvent', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'participant_type': NotRequired[str],
    'participants': NotRequired[list[ModelSportsbookParticipant]],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelSportsbookFuturesResponseDoc = TypedDict('ModelSportsbookFuturesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookFuturesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookFuturesResponse = TypedDict('ModelSportsbookFuturesResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelSportsbookEvent]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'league_id': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'subcategory_id': NotRequired[str],
}, total=False)

ModelSportsbookFeaturedLeaguesResponseDoc = TypedDict('ModelSportsbookFeaturedLeaguesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookFeaturedLeaguesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookFeaturedLeaguesResponse = TypedDict('ModelSportsbookFeaturedLeaguesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'leagues': NotRequired[list[ModelSportsbookFeaturedLeague]],
    'source_url': NotRequired[str],
}, total=False)

ModelSportsbookFeaturedLeague = TypedDict('ModelSportsbookFeaturedLeague', {
    'featured_order': NotRequired[int],
    'has_live_offers': NotRequired[bool],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'sport': NotRequired[str],
    'sport_id': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelSportsbookEventMarketsResponseDoc = TypedDict('ModelSportsbookEventMarketsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookEventMarketsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookEventMarketsResponse = TypedDict('ModelSportsbookEventMarketsResponse', {
    'count': NotRequired[int],
    'event_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'markets': NotRequired[list[ModelSportsbookMarket]],
    'source_url': NotRequired[str],
    'subcategory_id': NotRequired[str],
}, total=False)

ModelSportsbookEventContextResponseDoc = TypedDict('ModelSportsbookEventContextResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookEventContextResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookEventContextResponse = TypedDict('ModelSportsbookEventContextResponse', {
    'event_id': NotRequired[str],
    'event_seo_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'league_id': NotRequired[str],
    'league_seo_id': NotRequired[str],
    'source_url': NotRequired[str],
    'sport_id': NotRequired[str],
    'sport_seo_id': NotRequired[str],
}, total=False)

ModelSportsbookEventResponseDoc = TypedDict('ModelSportsbookEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSportsbookEventResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSportsbookEventResponse = TypedDict('ModelSportsbookEventResponse', {
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'league_id': NotRequired[str],
    'name': NotRequired[str],
    'participants': NotRequired[list[ModelSportsbookParticipant]],
    'source_url': NotRequired[str],
    'sport_id': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelRacingRacingTracksResponseDoc = TypedDict('ModelRacingRacingTracksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRacingRacingTracksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRacingRacingTracksResponse = TypedDict('ModelRacingRacingTracksResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'tracks': NotRequired[list[ModelRacingRacingTrack]],
}, total=False)

ModelRacingRacingTrack = TypedDict('ModelRacingRacingTrack', {
    'active': NotRequired[bool],
    'code': NotRequired[str],
    'country_code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'live_stream_state': NotRequired[str],
    'name': NotRequired[str],
    'race_count': NotRequired[int],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelRacingRacingScheduleResponseDoc = TypedDict('ModelRacingRacingScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRacingRacingScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRacingRacingScheduleResponse = TypedDict('ModelRacingRacingScheduleResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'races': NotRequired[list[ModelRacingRacingRace]],
    'source_url': NotRequired[str],
}, total=False)

ModelRacingRacingRace = TypedDict('ModelRacingRacingRace', {
    'extras': NotRequired[dict[str, Any]],
    'post_time_utc': NotRequired[str],
    'race_id': NotRequired[str],
    'race_number': NotRequired[int],
    'status': NotRequired[str],
    'track_id': NotRequired[str],
    'track_name': NotRequired[str],
}, total=False)

ModelRacingRacingRaceInfoResponseDoc = TypedDict('ModelRacingRacingRaceInfoResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelRacingRacingRaceInfoResponse],
    'msg': NotRequired[str],
}, total=False)

ModelRacingRacingRaceInfoResponse = TypedDict('ModelRacingRacingRaceInfoResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'is_historic': NotRequired[bool],
    'race': NotRequired[ModelRacingRacingRaceCard],
    'source_url': NotRequired[str],
    'track': NotRequired[ModelRacingRacingRaceTrack],
}, total=False)

ModelRacingRacingRaceTrack = TypedDict('ModelRacingRacingRaceTrack', {
    'code': NotRequired[str],
    'country_code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelRacingRacingRaceCard = TypedDict('ModelRacingRacingRaceCard', {
    'distance': NotRequired[str],
    'entries': NotRequired[list[ModelRacingRacingRaceEntry]],
    'entry_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'has_changes': NotRequired[bool],
    'has_results': NotRequired[bool],
    'id': NotRequired[str],
    'live_odds_available': NotRequired[bool],
    'live_stream_status': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[int],
    'post_time_utc': NotRequired[str],
    'purse': NotRequired[int],
    'replay_status': NotRequired[str],
    'runner_count': NotRequired[int],
    'status': NotRequired[str],
    'surface': NotRequired[str],
    'surface_condition': NotRequired[str],
    'track_type': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelRacingRacingRaceEntry = TypedDict('ModelRacingRacingRaceEntry', {
    'extras': NotRequired[dict[str, Any]],
    'finish_position': NotRequired[int],
    'horse': NotRequired[ModelRacingRacingHorse],
    'live_odds': NotRequired[str],
    'live_odds_favorite': NotRequired[bool],
    'morning_line_favorite': NotRequired[bool],
    'morning_line_odds': NotRequired[str],
    'post_position': NotRequired[int],
    'program_number': NotRequired[str],
    'scratched': NotRequired[bool],
    'weight': NotRequired[str],
}, total=False)

ModelRacingRacingHorse = TypedDict('ModelRacingRacingHorse', {
    'age': NotRequired[str],
    'color': NotRequired[str],
    'dam_name': NotRequired[str],
    'name': NotRequired[str],
    'sex': NotRequired[str],
    'sire_name': NotRequired[str],
    'where_bred': NotRequired[str],
    'year_of_birth': NotRequired[int],
}, total=False)

ModelPredictionsPredictionsRulesResponseDoc = TypedDict('ModelPredictionsPredictionsRulesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPredictionsPredictionsRulesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsRulesResponse = TypedDict('ModelPredictionsPredictionsRulesResponse', {
    'fetched_at': NotRequired[str],
    'rule_source_count': NotRequired[int],
    'rule_sources': NotRequired[list[ModelPredictionsPredictionsRuleSource]],
    'settlement_category_count': NotRequired[int],
    'settlement_link_count': NotRequired[int],
    'settlement_sources': NotRequired[list[ModelPredictionsPredictionsSettlementSource]],
    'source_url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsSettlementSource = TypedDict('ModelPredictionsPredictionsSettlementSource', {
    'category': NotRequired[str],
    'links': NotRequired[list[ModelPredictionsPredictionsRuleSource]],
}, total=False)

ModelPredictionsPredictionsRuleSource = TypedDict('ModelPredictionsPredictionsRuleSource', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsCategoriesResponseDoc = TypedDict('ModelPredictionsPredictionsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPredictionsPredictionsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsCategoriesResponse = TypedDict('ModelPredictionsPredictionsCategoriesResponse', {
    'categories': NotRequired[list[ModelPredictionsPredictionsCategory]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league_count': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsCategory = TypedDict('ModelPredictionsPredictionsCategory', {
    'id': NotRequired[str],
    'leagues': NotRequired[list[ModelPredictionsPredictionsLeague]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsLeague = TypedDict('ModelPredictionsPredictionsLeague', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsAvailabilityResponseDoc = TypedDict('ModelPredictionsPredictionsAvailabilityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPredictionsPredictionsAvailabilityResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsAvailabilityResponse = TypedDict('ModelPredictionsPredictionsAvailabilityResponse', {
    'fetched_at': NotRequired[str],
    'map_note': NotRequired[str],
    'map_title': NotRequired[str],
    'region_count': NotRequired[int],
    'regions': NotRequired[list[ModelPredictionsPredictionsAvailabilityRegion]],
    'source_url': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsAvailabilityRegion = TypedDict('ModelPredictionsPredictionsAvailabilityRegion', {
    'description': NotRequired[str],
    'name': NotRequired[str],
    'region_id': NotRequired[str],
    'status': NotRequired[ModelPredictionsPredictionsAvailabilityStatus],
    'status_description': NotRequired[str],
    'status_label': NotRequired[str],
}, total=False)

ModelPredictionsPredictionsAvailabilityStatus = Literal['all_markets_available', 'financial_markets_only', 'sports_markets_unavailable', 'no_markets_available']

ModelPick6Pick6SportsResponseDoc = TypedDict('ModelPick6Pick6SportsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPick6Pick6SportsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPick6Pick6SportsResponse = TypedDict('ModelPick6Pick6SportsResponse', {
    'categories': NotRequired[list[ModelPick6Pick6SportCategory]],
    'category_count': NotRequired[int],
    'linked_page_count': NotRequired[int],
    'listed_item_count': NotRequired[int],
    'restrictions': NotRequired[list[ModelPick6Pick6SportsRestriction]],
    'source_url': NotRequired[str],
    'verified_on': NotRequired[str],
}, total=False)

ModelPick6Pick6SportsRestriction = TypedDict('ModelPick6Pick6SportsRestriction', {
    'jurisdictions': NotRequired[list[str]],
    'note': NotRequired[str],
    'sport_codes': NotRequired[list[str]],
}, total=False)

ModelPick6Pick6SportCategory = TypedDict('ModelPick6Pick6SportCategory', {
    'items': NotRequired[list[ModelPick6Pick6Sport]],
    'name': NotRequired[str],
}, total=False)

ModelPick6Pick6Sport = TypedDict('ModelPick6Pick6Sport', {
    'has_help_center_link': NotRequired[bool],
    'name': NotRequired[str],
    'sport_code': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPick6Pick6RuleDetailResponseDoc = TypedDict('ModelPick6Pick6RuleDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPick6Pick6RuleDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPick6Pick6RuleDetailResponse = TypedDict('ModelPick6Pick6RuleDetailResponse', {
    'fetched_at': NotRequired[str],
    'section_count': NotRequired[int],
    'sections': NotRequired[list[ModelPick6Pick6RuleSection]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelPick6Pick6RuleSection = TypedDict('ModelPick6Pick6RuleSection', {
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelPick6Pick6RulesResponseDoc = TypedDict('ModelPick6Pick6RulesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPick6Pick6RulesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPick6Pick6RulesResponse = TypedDict('ModelPick6Pick6RulesResponse', {
    'fetched_at': NotRequired[str],
    'rule_page_count': NotRequired[int],
    'rule_pages': NotRequired[list[ModelPick6Pick6RulePage]],
    'section_count': NotRequired[int],
    'sections': NotRequired[list[ModelPick6Pick6RuleSection]],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelPick6Pick6RulePage = TypedDict('ModelPick6Pick6RulePage', {
    'detail_endpoint_supported': NotRequired[bool],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelDfsDfsSportsResponseDoc = TypedDict('ModelDfsDfsSportsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDfsDfssportsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDfsDfssportsResponse = TypedDict('ModelDfsDfssportsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'region_code': NotRequired[str],
    'source_url': NotRequired[str],
    'sports': NotRequired[list[ModelDfsDfssport]],
}, total=False)

ModelDfsDfssport = TypedDict('ModelDfsDfssport', {
    'full_name': NotRequired[str],
    'has_public_contests': NotRequired[bool],
    'id': NotRequired[int],
    'is_enabled': NotRequired[bool],
    'region_full_name': NotRequired[str],
    'sort_order': NotRequired[int],
    'sport_code': NotRequired[str],
}, total=False)

ModelDfsDfsRulesAndScoringResponseDoc = TypedDict('ModelDfsDfsRulesAndScoringResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDfsDfsrulesAndScoringResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDfsDfsrulesAndScoringResponse = TypedDict('ModelDfsDfsrulesAndScoringResponse', {
    'fetched_at': NotRequired[str],
    'game_type_count': NotRequired[int],
    'overview': NotRequired[ModelDfsDfsscoringRule],
    'rule_count': NotRequired[int],
    'source_url': NotRequired[str],
    'sport_count': NotRequired[int],
    'sports': NotRequired[list[ModelDfsDfsrulesSport]],
}, total=False)

ModelDfsDfsrulesSport = TypedDict('ModelDfsDfsrulesSport', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'rule_count': NotRequired[int],
    'rules': NotRequired[list[ModelDfsDfsscoringRule]],
    'slug': NotRequired[str],
    'sort_order': NotRequired[int],
}, total=False)

ModelDfsDfsscoringRule = TypedDict('ModelDfsDfsscoringRule', {
    'content_html': NotRequired[str],
    'content_text': NotRequired[str],
    'game_types': NotRequired[list[int]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'sort_order': NotRequired[int],
}, total=False)

ModelDfsDfsNflbestBallFeaturedContestsResponseDoc = TypedDict('ModelDfsDfsNflbestBallFeaturedContestsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDfsDfsnflbestBallContestsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDfsDfsnflbestBallContestsResponse = TypedDict('ModelDfsDfsnflbestBallContestsResponse', {
    'contest_count': NotRequired[int],
    'contests': NotRequired[list[ModelDfsDfsnflbestBallContest]],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelDfsDfsnflbestBallContest = TypedDict('ModelDfsDfsnflbestBallContest', {
    'entry_fee_label': NotRequired[str],
    'maximum_entries': NotRequired[int],
    'name': NotRequired[str],
    'top_prize_label': NotRequired[str],
}, total=False)

ModelDfsDfsGuideResponseDoc = TypedDict('ModelDfsDfsGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDfsDfsguideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDfsDfsguideResponse = TypedDict('ModelDfsDfsguideResponse', {
    'contest_type_count': NotRequired[int],
    'contest_types': NotRequired[list[ModelDfsDfscontestType]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'sport_page_count': NotRequired[int],
    'sport_pages': NotRequired[list[ModelDfsDfssportPage]],
}, total=False)

ModelDfsDfssportPage = TypedDict('ModelDfsDfssportPage', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelDfsDfscontestType = TypedDict('ModelDfsDfscontestType', {
    'description': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelDfsDfsGlossaryResponseDoc = TypedDict('ModelDfsDfsGlossaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDfsDfsglossaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDfsDfsglossaryResponse = TypedDict('ModelDfsDfsglossaryResponse', {
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'term_count': NotRequired[int],
    'terms': NotRequired[list[ModelDfsDfsglossaryTerm]],
}, total=False)

ModelDfsDfsglossaryTerm = TypedDict('ModelDfsDfsglossaryTerm', {
    'definition': NotRequired[str],
    'term': NotRequired[str],
}, total=False)

ModelCasinoCasinoWheelOfFortuneGuideResponseDoc = TypedDict('ModelCasinoCasinoWheelOfFortuneGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCasinoCasinoWheelOfFortuneGuideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCasinoCasinoWheelOfFortuneGuideResponse = TypedDict('ModelCasinoCasinoWheelOfFortuneGuideResponse', {
    'fetched_at': NotRequired[str],
    'other_sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'section_count': NotRequired[int],
    'sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsGuideSection = TypedDict('ModelCasinoCasinoSlotsGuideSection', {
    'id': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCasinoCasinoCleopatraGuideResponseDoc = TypedDict('ModelCasinoCasinoCleopatraGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCasinoCasinoCleopatraGuideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCasinoCasinoCleopatraGuideResponse = TypedDict('ModelCasinoCasinoCleopatraGuideResponse', {
    'fetched_at': NotRequired[str],
    'other_sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'section_count': NotRequired[int],
    'sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsCategoriesResponseDoc = TypedDict('ModelCasinoCasinoSlotsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCasinoCasinoSlotsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsCategoriesResponse = TypedDict('ModelCasinoCasinoSlotsCategoriesResponse', {
    'categories': NotRequired[list[ModelCasinoCasinoSlotsCategory]],
    'category_count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsCategory = TypedDict('ModelCasinoCasinoSlotsCategory', {
    'category_id': NotRequired[str],
    'kind': NotRequired[Literal['dynamic_games', 'top_games']],
    'name': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsGuideResponseDoc = TypedDict('ModelCasinoCasinoSlotsGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCasinoCasinoSlotsGuideResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCasinoCasinoSlotsGuideResponse = TypedDict('ModelCasinoCasinoSlotsGuideResponse', {
    'fetched_at': NotRequired[str],
    'other_sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'section_count': NotRequired[int],
    'sections': NotRequired[list[ModelCasinoCasinoSlotsGuideSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelCasinoCasinoDirectoryResponseDoc = TypedDict('ModelCasinoCasinoDirectoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCasinoCasinoDirectoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCasinoCasinoDirectoryResponse = TypedDict('ModelCasinoCasinoDirectoryResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'links': NotRequired[list[ModelCasinoCasinoLink]],
    'source_url': NotRequired[str],
}, total=False)

ModelCasinoCasinoLink = TypedDict('ModelCasinoCasinoLink', {
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

DraftkingsCasinoDirectoryResponse = ModelCasinoCasinoDirectoryResponseDoc
DraftkingsCasinoDirectoryParams = TypedDict('DraftkingsCasinoDirectoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsCasinoSlotsGuideResponse = ModelCasinoCasinoSlotsGuideResponseDoc
DraftkingsCasinoSlotsGuideParams = TypedDict('DraftkingsCasinoSlotsGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsCasinoSlotsCategoriesResponse = ModelCasinoCasinoSlotsCategoriesResponseDoc
DraftkingsCasinoSlotsCategoriesParams = TypedDict('DraftkingsCasinoSlotsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsCasinoCleopatraGuideResponse = ModelCasinoCasinoCleopatraGuideResponseDoc
DraftkingsCasinoCleopatraGuideParams = TypedDict('DraftkingsCasinoCleopatraGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsCasinoWheelOfFortuneGuideResponse = ModelCasinoCasinoWheelOfFortuneGuideResponseDoc
DraftkingsCasinoWheelOfFortuneGuideParams = TypedDict('DraftkingsCasinoWheelOfFortuneGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsDfsGlossaryResponse = ModelDfsDfsGlossaryResponseDoc
DraftkingsDfsGlossaryParams = TypedDict('DraftkingsDfsGlossaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsDfsGuideResponse = ModelDfsDfsGuideResponseDoc
DraftkingsDfsGuideParams = TypedDict('DraftkingsDfsGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsDfsNflBestBallFeaturedContestsResponse = ModelDfsDfsNflbestBallFeaturedContestsResponseDoc
DraftkingsDfsNflBestBallFeaturedContestsParams = TypedDict('DraftkingsDfsNflBestBallFeaturedContestsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsDfsRulesAndScoringResponse = ModelDfsDfsRulesAndScoringResponseDoc
DraftkingsDfsRulesAndScoringParams = TypedDict('DraftkingsDfsRulesAndScoringParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsDfsSportsResponse = ModelDfsDfsSportsResponseDoc
DraftkingsDfsSportsParams = TypedDict('DraftkingsDfsSportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsPick6RulesResponse = ModelPick6Pick6RulesResponseDoc
DraftkingsPick6RulesParams = TypedDict('DraftkingsPick6RulesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsPick6RulePageResponse = ModelPick6Pick6RuleDetailResponseDoc
DraftkingsPick6RulePageParams = TypedDict('DraftkingsPick6RulePageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[Literal['nfl', 'nba', 'nhl', 'pga-full-tournament', 'pga-single-round', 'mlb', 'wnba', 'nascar', 'cfb', 'cbb', 'soccer', 'valorant', 'miscellaneous', 'league-of-legends', 'counter-strike', 'call-of-duty', 'nfl-season-long', 'nba-season-long']],
}, total=False)

DraftkingsPick6SportsResponse = ModelPick6Pick6SportsResponseDoc
DraftkingsPick6SportsParams = TypedDict('DraftkingsPick6SportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsPredictionsAvailabilityResponse = ModelPredictionsPredictionsAvailabilityResponseDoc
DraftkingsPredictionsAvailabilityParams = TypedDict('DraftkingsPredictionsAvailabilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsPredictionsCategoriesResponse = ModelPredictionsPredictionsCategoriesResponseDoc
DraftkingsPredictionsCategoriesParams = TypedDict('DraftkingsPredictionsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsPredictionsRulesResponse = ModelPredictionsPredictionsRulesResponseDoc
DraftkingsPredictionsRulesParams = TypedDict('DraftkingsPredictionsRulesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsRacingRaceInfoResponse = ModelRacingRacingRaceInfoResponseDoc
DraftkingsRacingRaceInfoParams = TypedDict('DraftkingsRacingRaceInfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'race_id': Required[int],
}, total=False)

DraftkingsRacingScheduleResponse = ModelRacingRacingScheduleResponseDoc
DraftkingsRacingScheduleParams = TypedDict('DraftkingsRacingScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsRacingTracksResponse = ModelRacingRacingTracksResponseDoc
DraftkingsRacingTracksParams = TypedDict('DraftkingsRacingTracksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsEventResponse = ModelSportsbookEventResponseDoc
DraftkingsEventParams = TypedDict('DraftkingsEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventContextResponse = ModelSportsbookEventContextResponseDoc
DraftkingsEventContextParams = TypedDict('DraftkingsEventContextParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventMarketsResponse = ModelSportsbookEventMarketsResponseDoc
DraftkingsEventMarketsParams = TypedDict('DraftkingsEventMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsFeaturedLeaguesResponse = ModelSportsbookFeaturedLeaguesResponseDoc
DraftkingsFeaturedLeaguesParams = TypedDict('DraftkingsFeaturedLeaguesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsFuturesResponse = ModelSportsbookFuturesResponseDoc
DraftkingsFuturesParams = TypedDict('DraftkingsFuturesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsLeagueEventsResponse = ModelSportsbookLeagueEventsResponseDoc
DraftkingsLeagueEventsParams = TypedDict('DraftkingsLeagueEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league_id': Required[str],
}, total=False)

DraftkingsLeaguesResponse = ModelSportsbookLeaguesResponseDoc
DraftkingsLeaguesParams = TypedDict('DraftkingsLeaguesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsLiveResponse = ModelSportsbookLiveResponseDoc
DraftkingsLiveParams = TypedDict('DraftkingsLiveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsOddsResponse = ModelSportsbookOddsResponseDoc
DraftkingsOddsParams = TypedDict('DraftkingsOddsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league_id': Required[str],
}, total=False)

DraftkingsQuickLinksResponse = ModelSportsbookQuickLinksResponseDoc
DraftkingsQuickLinksParams = TypedDict('DraftkingsQuickLinksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DraftkingsTeamResponse = ModelSportsbookTeamResponseDoc
DraftkingsTeamParams = TypedDict('DraftkingsTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team_id': Required[str],
    'sport': Required[Literal['football', 'hockey', 'basketball', 'baseball']],
    'slug': Required[str],
}, total=False)

DraftkingsTeamsResponse = ModelSportsbookTeamsResponseDoc
DraftkingsTeamsParams = TypedDict('DraftkingsTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nhl', 'nba', 'cbb', 'mlb', 'cfb']],
}, total=False)

class DraftkingsGroup:
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryTextResponseParams]) -> str: ...
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryDefaultParams]) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideTextResponseParams]) -> str: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideDefaultParams]) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesTextResponseParams]) -> str: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesDefaultParams]) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideTextResponseParams]) -> str: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideDefaultParams]) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideTextResponseParams]) -> str: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideDefaultParams]) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryTextResponseParams]) -> str: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryDefaultParams]) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideTextResponseParams]) -> str: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideDefaultParams]) -> DraftkingsDfsGuideResponse: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams]) -> str: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsDefaultParams]) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringTextResponseParams]) -> str: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringDefaultParams]) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsTextResponseParams]) -> str: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsDefaultParams]) -> DraftkingsDfsSportsResponse: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesTextResponseParams]) -> str: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesDefaultParams]) -> DraftkingsPick6RulesResponse: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageTextResponseParams]) -> str: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageDefaultParams]) -> DraftkingsPick6RulePageResponse: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsTextResponseParams]) -> str: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsDefaultParams]) -> DraftkingsPick6SportsResponse: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityTextResponseParams]) -> str: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityDefaultParams]) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesTextResponseParams]) -> str: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesDefaultParams]) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesTextResponseParams]) -> str: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesDefaultParams]) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoStreamParams]) -> BinaryIO: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoTextResponseParams]) -> str: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoDefaultParams]) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleTextResponseParams]) -> str: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleDefaultParams]) -> DraftkingsRacingScheduleResponse: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksStreamParams]) -> BinaryIO: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksTextResponseParams]) -> str: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksDefaultParams]) -> DraftkingsRacingTracksResponse: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventDefaultParams]) -> DraftkingsEventResponse: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextStreamParams]) -> BinaryIO: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextTextResponseParams]) -> str: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextDefaultParams]) -> DraftkingsEventContextResponse: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsTextResponseParams]) -> str: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsDefaultParams]) -> DraftkingsEventMarketsResponse: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesTextResponseParams]) -> str: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesDefaultParams]) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesStreamParams]) -> BinaryIO: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesTextResponseParams]) -> str: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesDefaultParams]) -> DraftkingsFuturesResponse: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsTextResponseParams]) -> str: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsDefaultParams]) -> DraftkingsLeagueEventsResponse: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesDefaultParams]) -> DraftkingsLeaguesResponse: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveStreamParams]) -> BinaryIO: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveTextResponseParams]) -> str: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveDefaultParams]) -> DraftkingsLiveResponse: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsStreamParams]) -> BinaryIO: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsTextResponseParams]) -> str: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsDefaultParams]) -> DraftkingsOddsResponse: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksStreamParams]) -> BinaryIO: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksTextResponseParams]) -> str: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksDefaultParams]) -> DraftkingsQuickLinksResponse: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamDefaultParams]) -> DraftkingsTeamResponse: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsDefaultParams]) -> DraftkingsTeamsResponse: ...

OperationId = Literal[
    'draftkings-casino-directory',
    'draftkings-casino-slots-guide',
    'draftkings-casino-slots-categories',
    'draftkings-casino-cleopatra-guide',
    'draftkings-casino-wheel-of-fortune-guide',
    'draftkings-dfs-glossary',
    'draftkings-dfs-guide',
    'draftkings-dfs-nfl-best-ball-featured-contests',
    'draftkings-dfs-rules-and-scoring',
    'draftkings-dfs-sports',
    'draftkings-pick6-rules',
    'draftkings-pick6-rule-page',
    'draftkings-pick6-sports',
    'draftkings-predictions-availability',
    'draftkings-predictions-categories',
    'draftkings-predictions-rules',
    'draftkings-racing-race-info',
    'draftkings-racing-schedule',
    'draftkings-racing-tracks',
    'draftkings-event',
    'draftkings-event-context',
    'draftkings-event-markets',
    'draftkings-featured-leagues',
    'draftkings-futures',
    'draftkings-league-events',
    'draftkings-leagues',
    'draftkings-live',
    'draftkings-odds',
    'draftkings-quick-links',
    'draftkings-team',
    'draftkings-teams',
]

class CrawloraClient:
    draftkings: DraftkingsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-casino-directory'],
        params: DraftkingsCasinoDirectoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-casino-slots-guide'],
        params: DraftkingsCasinoSlotsGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-casino-slots-categories'],
        params: DraftkingsCasinoSlotsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-casino-cleopatra-guide'],
        params: DraftkingsCasinoCleopatraGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-casino-wheel-of-fortune-guide'],
        params: DraftkingsCasinoWheelOfFortuneGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-dfs-glossary'],
        params: DraftkingsDfsGlossaryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-dfs-guide'],
        params: DraftkingsDfsGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-dfs-nfl-best-ball-featured-contests'],
        params: DraftkingsDfsNflBestBallFeaturedContestsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-dfs-rules-and-scoring'],
        params: DraftkingsDfsRulesAndScoringParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-dfs-sports'],
        params: DraftkingsDfsSportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsSportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-pick6-rules'],
        params: DraftkingsPick6RulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6RulesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-pick6-rule-page'],
        params: DraftkingsPick6RulePageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6RulePageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-pick6-sports'],
        params: DraftkingsPick6SportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6SportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-predictions-availability'],
        params: DraftkingsPredictionsAvailabilityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-predictions-categories'],
        params: DraftkingsPredictionsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-predictions-rules'],
        params: DraftkingsPredictionsRulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-racing-race-info'],
        params: DraftkingsRacingRaceInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-racing-schedule'],
        params: DraftkingsRacingScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-racing-tracks'],
        params: DraftkingsRacingTracksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingTracksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-event'],
        params: DraftkingsEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-event-context'],
        params: DraftkingsEventContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventContextResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-event-markets'],
        params: DraftkingsEventMarketsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-featured-leagues'],
        params: DraftkingsFeaturedLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-futures'],
        params: DraftkingsFuturesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsFuturesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-league-events'],
        params: DraftkingsLeagueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLeagueEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-leagues'],
        params: DraftkingsLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLeaguesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-live'],
        params: DraftkingsLiveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLiveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-odds'],
        params: DraftkingsOddsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsOddsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-quick-links'],
        params: DraftkingsQuickLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsQuickLinksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-team'],
        params: DraftkingsTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['draftkings-teams'],
        params: DraftkingsTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-casino-directory'],
        params: DraftkingsCasinoDirectoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-casino-slots-guide'],
        params: DraftkingsCasinoSlotsGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-casino-slots-categories'],
        params: DraftkingsCasinoSlotsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-casino-cleopatra-guide'],
        params: DraftkingsCasinoCleopatraGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-casino-wheel-of-fortune-guide'],
        params: DraftkingsCasinoWheelOfFortuneGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-dfs-glossary'],
        params: DraftkingsDfsGlossaryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-dfs-guide'],
        params: DraftkingsDfsGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-dfs-nfl-best-ball-featured-contests'],
        params: DraftkingsDfsNflBestBallFeaturedContestsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-dfs-rules-and-scoring'],
        params: DraftkingsDfsRulesAndScoringParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-dfs-sports'],
        params: DraftkingsDfsSportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsDfsSportsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-pick6-rules'],
        params: DraftkingsPick6RulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6RulesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-pick6-rule-page'],
        params: DraftkingsPick6RulePageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6RulePageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-pick6-sports'],
        params: DraftkingsPick6SportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPick6SportsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-predictions-availability'],
        params: DraftkingsPredictionsAvailabilityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-predictions-categories'],
        params: DraftkingsPredictionsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-predictions-rules'],
        params: DraftkingsPredictionsRulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-racing-race-info'],
        params: DraftkingsRacingRaceInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-racing-schedule'],
        params: DraftkingsRacingScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-racing-tracks'],
        params: DraftkingsRacingTracksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsRacingTracksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-event'],
        params: DraftkingsEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-event-context'],
        params: DraftkingsEventContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventContextResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-event-markets'],
        params: DraftkingsEventMarketsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsEventMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-featured-leagues'],
        params: DraftkingsFeaturedLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-futures'],
        params: DraftkingsFuturesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsFuturesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-league-events'],
        params: DraftkingsLeagueEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLeagueEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-leagues'],
        params: DraftkingsLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLeaguesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-live'],
        params: DraftkingsLiveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsLiveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-odds'],
        params: DraftkingsOddsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsOddsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-quick-links'],
        params: DraftkingsQuickLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsQuickLinksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-team'],
        params: DraftkingsTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['draftkings-teams'],
        params: DraftkingsTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DraftkingsTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class DraftKingsClient(CrawloraClient):
    def __enter__(self) -> DraftKingsClient: ...
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryTextResponseParams]) -> str: ...
    @overload
    def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryDefaultParams]) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideTextResponseParams]) -> str: ...
    @overload
    def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideDefaultParams]) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesTextResponseParams]) -> str: ...
    @overload
    def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesDefaultParams]) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideTextResponseParams]) -> str: ...
    @overload
    def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideDefaultParams]) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideStreamParams]) -> BinaryIO: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideTextResponseParams]) -> str: ...
    @overload
    def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideDefaultParams]) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryTextResponseParams]) -> str: ...
    @overload
    def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryDefaultParams]) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideTextResponseParams]) -> str: ...
    @overload
    def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideDefaultParams]) -> DraftkingsDfsGuideResponse: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams]) -> str: ...
    @overload
    def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsDefaultParams]) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringTextResponseParams]) -> str: ...
    @overload
    def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringDefaultParams]) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsStreamParams]) -> BinaryIO: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsTextResponseParams]) -> str: ...
    @overload
    def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsDefaultParams]) -> DraftkingsDfsSportsResponse: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesTextResponseParams]) -> str: ...
    @overload
    def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesDefaultParams]) -> DraftkingsPick6RulesResponse: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageTextResponseParams]) -> str: ...
    @overload
    def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageDefaultParams]) -> DraftkingsPick6RulePageResponse: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsStreamParams]) -> BinaryIO: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsTextResponseParams]) -> str: ...
    @overload
    def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsDefaultParams]) -> DraftkingsPick6SportsResponse: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityTextResponseParams]) -> str: ...
    @overload
    def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityDefaultParams]) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesTextResponseParams]) -> str: ...
    @overload
    def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesDefaultParams]) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesStreamParams]) -> BinaryIO: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesTextResponseParams]) -> str: ...
    @overload
    def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesDefaultParams]) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoStreamParams]) -> BinaryIO: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoTextResponseParams]) -> str: ...
    @overload
    def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoDefaultParams]) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleTextResponseParams]) -> str: ...
    @overload
    def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleDefaultParams]) -> DraftkingsRacingScheduleResponse: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksStreamParams]) -> BinaryIO: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksTextResponseParams]) -> str: ...
    @overload
    def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksDefaultParams]) -> DraftkingsRacingTracksResponse: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[DraftkingsEventDefaultParams]) -> DraftkingsEventResponse: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextStreamParams]) -> BinaryIO: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextTextResponseParams]) -> str: ...
    @overload
    def event_context(self, **params: Unpack[DraftkingsEventContextDefaultParams]) -> DraftkingsEventContextResponse: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsTextResponseParams]) -> str: ...
    @overload
    def event_markets(self, **params: Unpack[DraftkingsEventMarketsDefaultParams]) -> DraftkingsEventMarketsResponse: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesTextResponseParams]) -> str: ...
    @overload
    def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesDefaultParams]) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesStreamParams]) -> BinaryIO: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesTextResponseParams]) -> str: ...
    @overload
    def futures(self, **params: Unpack[DraftkingsFuturesDefaultParams]) -> DraftkingsFuturesResponse: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsStreamParams]) -> BinaryIO: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsTextResponseParams]) -> str: ...
    @overload
    def league_events(self, **params: Unpack[DraftkingsLeagueEventsDefaultParams]) -> DraftkingsLeagueEventsResponse: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[DraftkingsLeaguesDefaultParams]) -> DraftkingsLeaguesResponse: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveStreamParams]) -> BinaryIO: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveTextResponseParams]) -> str: ...
    @overload
    def live(self, **params: Unpack[DraftkingsLiveDefaultParams]) -> DraftkingsLiveResponse: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsStreamParams]) -> BinaryIO: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsTextResponseParams]) -> str: ...
    @overload
    def odds(self, **params: Unpack[DraftkingsOddsDefaultParams]) -> DraftkingsOddsResponse: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksStreamParams]) -> BinaryIO: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksTextResponseParams]) -> str: ...
    @overload
    def quick_links(self, **params: Unpack[DraftkingsQuickLinksDefaultParams]) -> DraftkingsQuickLinksResponse: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[DraftkingsTeamDefaultParams]) -> DraftkingsTeamResponse: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[DraftkingsTeamsDefaultParams]) -> DraftkingsTeamsResponse: ...

class AsyncDraftKingsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncDraftKingsClient: ...
    draftkings: _AsyncDraftkingsGroup
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryTextResponseParams]) -> str: ...
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryDefaultParams]) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideDefaultParams]) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesDefaultParams]) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideDefaultParams]) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideDefaultParams]) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryTextResponseParams]) -> str: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryDefaultParams]) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideTextResponseParams]) -> str: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideDefaultParams]) -> DraftkingsDfsGuideResponse: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams]) -> str: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsDefaultParams]) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringTextResponseParams]) -> str: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringDefaultParams]) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsTextResponseParams]) -> str: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsDefaultParams]) -> DraftkingsDfsSportsResponse: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesTextResponseParams]) -> str: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesDefaultParams]) -> DraftkingsPick6RulesResponse: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageTextResponseParams]) -> str: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageDefaultParams]) -> DraftkingsPick6RulePageResponse: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsTextResponseParams]) -> str: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsDefaultParams]) -> DraftkingsPick6SportsResponse: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityDefaultParams]) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesDefaultParams]) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesTextResponseParams]) -> str: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesDefaultParams]) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoTextResponseParams]) -> str: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoDefaultParams]) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleTextResponseParams]) -> str: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleDefaultParams]) -> DraftkingsRacingScheduleResponse: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksTextResponseParams]) -> str: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksDefaultParams]) -> DraftkingsRacingTracksResponse: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventDefaultParams]) -> DraftkingsEventResponse: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextStreamParams]) -> BinaryIO: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextTextResponseParams]) -> str: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextDefaultParams]) -> DraftkingsEventContextResponse: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsTextResponseParams]) -> str: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsDefaultParams]) -> DraftkingsEventMarketsResponse: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesTextResponseParams]) -> str: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesDefaultParams]) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesStreamParams]) -> BinaryIO: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesTextResponseParams]) -> str: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesDefaultParams]) -> DraftkingsFuturesResponse: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsTextResponseParams]) -> str: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsDefaultParams]) -> DraftkingsLeagueEventsResponse: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesDefaultParams]) -> DraftkingsLeaguesResponse: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveStreamParams]) -> BinaryIO: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveTextResponseParams]) -> str: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveDefaultParams]) -> DraftkingsLiveResponse: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsStreamParams]) -> BinaryIO: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsTextResponseParams]) -> str: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsDefaultParams]) -> DraftkingsOddsResponse: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksTextResponseParams]) -> str: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksDefaultParams]) -> DraftkingsQuickLinksResponse: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamDefaultParams]) -> DraftkingsTeamResponse: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsDefaultParams]) -> DraftkingsTeamsResponse: ...

class _AsyncDraftkingsGroup:
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryTextResponseParams]) -> str: ...
    @overload
    async def casino_directory(self, **params: Unpack[DraftkingsCasinoDirectoryDefaultParams]) -> DraftkingsCasinoDirectoryResponse: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_slots_guide(self, **params: Unpack[DraftkingsCasinoSlotsGuideDefaultParams]) -> DraftkingsCasinoSlotsGuideResponse: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def casino_slots_categories(self, **params: Unpack[DraftkingsCasinoSlotsCategoriesDefaultParams]) -> DraftkingsCasinoSlotsCategoriesResponse: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_cleopatra_guide(self, **params: Unpack[DraftkingsCasinoCleopatraGuideDefaultParams]) -> DraftkingsCasinoCleopatraGuideResponse: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideTextResponseParams]) -> str: ...
    @overload
    async def casino_wheel_of_fortune_guide(self, **params: Unpack[DraftkingsCasinoWheelOfFortuneGuideDefaultParams]) -> DraftkingsCasinoWheelOfFortuneGuideResponse: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryTextResponseParams]) -> str: ...
    @overload
    async def dfs_glossary(self, **params: Unpack[DraftkingsDfsGlossaryDefaultParams]) -> DraftkingsDfsGlossaryResponse: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideTextResponseParams]) -> str: ...
    @overload
    async def dfs_guide(self, **params: Unpack[DraftkingsDfsGuideDefaultParams]) -> DraftkingsDfsGuideResponse: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams]) -> str: ...
    @overload
    async def dfs_nfl_best_ball_featured_contests(self, **params: Unpack[DraftkingsDfsNflBestBallFeaturedContestsDefaultParams]) -> DraftkingsDfsNflBestBallFeaturedContestsResponse: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringTextResponseParams]) -> str: ...
    @overload
    async def dfs_rules_and_scoring(self, **params: Unpack[DraftkingsDfsRulesAndScoringDefaultParams]) -> DraftkingsDfsRulesAndScoringResponse: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsStreamParams]) -> BinaryIO: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsTextResponseParams]) -> str: ...
    @overload
    async def dfs_sports(self, **params: Unpack[DraftkingsDfsSportsDefaultParams]) -> DraftkingsDfsSportsResponse: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesTextResponseParams]) -> str: ...
    @overload
    async def pick6_rules(self, **params: Unpack[DraftkingsPick6RulesDefaultParams]) -> DraftkingsPick6RulesResponse: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageTextResponseParams]) -> str: ...
    @overload
    async def pick6_rule_page(self, **params: Unpack[DraftkingsPick6RulePageDefaultParams]) -> DraftkingsPick6RulePageResponse: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsStreamParams]) -> BinaryIO: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsTextResponseParams]) -> str: ...
    @overload
    async def pick6_sports(self, **params: Unpack[DraftkingsPick6SportsDefaultParams]) -> DraftkingsPick6SportsResponse: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityTextResponseParams]) -> str: ...
    @overload
    async def predictions_availability(self, **params: Unpack[DraftkingsPredictionsAvailabilityDefaultParams]) -> DraftkingsPredictionsAvailabilityResponse: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def predictions_categories(self, **params: Unpack[DraftkingsPredictionsCategoriesDefaultParams]) -> DraftkingsPredictionsCategoriesResponse: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesStreamParams]) -> BinaryIO: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesTextResponseParams]) -> str: ...
    @overload
    async def predictions_rules(self, **params: Unpack[DraftkingsPredictionsRulesDefaultParams]) -> DraftkingsPredictionsRulesResponse: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoTextResponseParams]) -> str: ...
    @overload
    async def racing_race_info(self, **params: Unpack[DraftkingsRacingRaceInfoDefaultParams]) -> DraftkingsRacingRaceInfoResponse: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleTextResponseParams]) -> str: ...
    @overload
    async def racing_schedule(self, **params: Unpack[DraftkingsRacingScheduleDefaultParams]) -> DraftkingsRacingScheduleResponse: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksTextResponseParams]) -> str: ...
    @overload
    async def racing_tracks(self, **params: Unpack[DraftkingsRacingTracksDefaultParams]) -> DraftkingsRacingTracksResponse: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[DraftkingsEventDefaultParams]) -> DraftkingsEventResponse: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextStreamParams]) -> BinaryIO: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextTextResponseParams]) -> str: ...
    @overload
    async def event_context(self, **params: Unpack[DraftkingsEventContextDefaultParams]) -> DraftkingsEventContextResponse: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsTextResponseParams]) -> str: ...
    @overload
    async def event_markets(self, **params: Unpack[DraftkingsEventMarketsDefaultParams]) -> DraftkingsEventMarketsResponse: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesTextResponseParams]) -> str: ...
    @overload
    async def featured_leagues(self, **params: Unpack[DraftkingsFeaturedLeaguesDefaultParams]) -> DraftkingsFeaturedLeaguesResponse: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesStreamParams]) -> BinaryIO: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesTextResponseParams]) -> str: ...
    @overload
    async def futures(self, **params: Unpack[DraftkingsFuturesDefaultParams]) -> DraftkingsFuturesResponse: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsTextResponseParams]) -> str: ...
    @overload
    async def league_events(self, **params: Unpack[DraftkingsLeagueEventsDefaultParams]) -> DraftkingsLeagueEventsResponse: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[DraftkingsLeaguesDefaultParams]) -> DraftkingsLeaguesResponse: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveStreamParams]) -> BinaryIO: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveTextResponseParams]) -> str: ...
    @overload
    async def live(self, **params: Unpack[DraftkingsLiveDefaultParams]) -> DraftkingsLiveResponse: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsStreamParams]) -> BinaryIO: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsTextResponseParams]) -> str: ...
    @overload
    async def odds(self, **params: Unpack[DraftkingsOddsDefaultParams]) -> DraftkingsOddsResponse: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksTextResponseParams]) -> str: ...
    @overload
    async def quick_links(self, **params: Unpack[DraftkingsQuickLinksDefaultParams]) -> DraftkingsQuickLinksResponse: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[DraftkingsTeamDefaultParams]) -> DraftkingsTeamResponse: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[DraftkingsTeamsDefaultParams]) -> DraftkingsTeamsResponse: ...

DraftkingsCasinoDirectoryDefaultParams = TypedDict('DraftkingsCasinoDirectoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsCasinoDirectoryTextResponseParams = TypedDict('DraftkingsCasinoDirectoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsCasinoDirectoryStreamParams = TypedDict('DraftkingsCasinoDirectoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsCasinoSlotsGuideDefaultParams = TypedDict('DraftkingsCasinoSlotsGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsCasinoSlotsGuideTextResponseParams = TypedDict('DraftkingsCasinoSlotsGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsCasinoSlotsGuideStreamParams = TypedDict('DraftkingsCasinoSlotsGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsCasinoSlotsCategoriesDefaultParams = TypedDict('DraftkingsCasinoSlotsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsCasinoSlotsCategoriesTextResponseParams = TypedDict('DraftkingsCasinoSlotsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsCasinoSlotsCategoriesStreamParams = TypedDict('DraftkingsCasinoSlotsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsCasinoCleopatraGuideDefaultParams = TypedDict('DraftkingsCasinoCleopatraGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsCasinoCleopatraGuideTextResponseParams = TypedDict('DraftkingsCasinoCleopatraGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsCasinoCleopatraGuideStreamParams = TypedDict('DraftkingsCasinoCleopatraGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsCasinoWheelOfFortuneGuideDefaultParams = TypedDict('DraftkingsCasinoWheelOfFortuneGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsCasinoWheelOfFortuneGuideTextResponseParams = TypedDict('DraftkingsCasinoWheelOfFortuneGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsCasinoWheelOfFortuneGuideStreamParams = TypedDict('DraftkingsCasinoWheelOfFortuneGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsDfsGlossaryDefaultParams = TypedDict('DraftkingsDfsGlossaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsDfsGlossaryTextResponseParams = TypedDict('DraftkingsDfsGlossaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsDfsGlossaryStreamParams = TypedDict('DraftkingsDfsGlossaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsDfsGuideDefaultParams = TypedDict('DraftkingsDfsGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsDfsGuideTextResponseParams = TypedDict('DraftkingsDfsGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsDfsGuideStreamParams = TypedDict('DraftkingsDfsGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsDfsNflBestBallFeaturedContestsDefaultParams = TypedDict('DraftkingsDfsNflBestBallFeaturedContestsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams = TypedDict('DraftkingsDfsNflBestBallFeaturedContestsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsDfsNflBestBallFeaturedContestsStreamParams = TypedDict('DraftkingsDfsNflBestBallFeaturedContestsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsDfsRulesAndScoringDefaultParams = TypedDict('DraftkingsDfsRulesAndScoringDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsDfsRulesAndScoringTextResponseParams = TypedDict('DraftkingsDfsRulesAndScoringTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsDfsRulesAndScoringStreamParams = TypedDict('DraftkingsDfsRulesAndScoringStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsDfsSportsDefaultParams = TypedDict('DraftkingsDfsSportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsDfsSportsTextResponseParams = TypedDict('DraftkingsDfsSportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsDfsSportsStreamParams = TypedDict('DraftkingsDfsSportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsPick6RulesDefaultParams = TypedDict('DraftkingsPick6RulesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsPick6RulesTextResponseParams = TypedDict('DraftkingsPick6RulesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsPick6RulesStreamParams = TypedDict('DraftkingsPick6RulesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsPick6RulePageDefaultParams = TypedDict('DraftkingsPick6RulePageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[Literal['nfl', 'nba', 'nhl', 'pga-full-tournament', 'pga-single-round', 'mlb', 'wnba', 'nascar', 'cfb', 'cbb', 'soccer', 'valorant', 'miscellaneous', 'league-of-legends', 'counter-strike', 'call-of-duty', 'nfl-season-long', 'nba-season-long']],
}, total=False)

DraftkingsPick6RulePageTextResponseParams = TypedDict('DraftkingsPick6RulePageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[Literal['nfl', 'nba', 'nhl', 'pga-full-tournament', 'pga-single-round', 'mlb', 'wnba', 'nascar', 'cfb', 'cbb', 'soccer', 'valorant', 'miscellaneous', 'league-of-legends', 'counter-strike', 'call-of-duty', 'nfl-season-long', 'nba-season-long']],
}, total=False)

DraftkingsPick6RulePageStreamParams = TypedDict('DraftkingsPick6RulePageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[Literal['nfl', 'nba', 'nhl', 'pga-full-tournament', 'pga-single-round', 'mlb', 'wnba', 'nascar', 'cfb', 'cbb', 'soccer', 'valorant', 'miscellaneous', 'league-of-legends', 'counter-strike', 'call-of-duty', 'nfl-season-long', 'nba-season-long']],
}, total=False)

DraftkingsPick6SportsDefaultParams = TypedDict('DraftkingsPick6SportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsPick6SportsTextResponseParams = TypedDict('DraftkingsPick6SportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsPick6SportsStreamParams = TypedDict('DraftkingsPick6SportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsPredictionsAvailabilityDefaultParams = TypedDict('DraftkingsPredictionsAvailabilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsPredictionsAvailabilityTextResponseParams = TypedDict('DraftkingsPredictionsAvailabilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsPredictionsAvailabilityStreamParams = TypedDict('DraftkingsPredictionsAvailabilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsPredictionsCategoriesDefaultParams = TypedDict('DraftkingsPredictionsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsPredictionsCategoriesTextResponseParams = TypedDict('DraftkingsPredictionsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsPredictionsCategoriesStreamParams = TypedDict('DraftkingsPredictionsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsPredictionsRulesDefaultParams = TypedDict('DraftkingsPredictionsRulesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsPredictionsRulesTextResponseParams = TypedDict('DraftkingsPredictionsRulesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsPredictionsRulesStreamParams = TypedDict('DraftkingsPredictionsRulesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsRacingRaceInfoDefaultParams = TypedDict('DraftkingsRacingRaceInfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'race_id': Required[int],
}, total=False)

DraftkingsRacingRaceInfoTextResponseParams = TypedDict('DraftkingsRacingRaceInfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'race_id': Required[int],
}, total=False)

DraftkingsRacingRaceInfoStreamParams = TypedDict('DraftkingsRacingRaceInfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'race_id': Required[int],
}, total=False)

DraftkingsRacingScheduleDefaultParams = TypedDict('DraftkingsRacingScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsRacingScheduleTextResponseParams = TypedDict('DraftkingsRacingScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsRacingScheduleStreamParams = TypedDict('DraftkingsRacingScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsRacingTracksDefaultParams = TypedDict('DraftkingsRacingTracksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsRacingTracksTextResponseParams = TypedDict('DraftkingsRacingTracksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsRacingTracksStreamParams = TypedDict('DraftkingsRacingTracksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsEventDefaultParams = TypedDict('DraftkingsEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventTextResponseParams = TypedDict('DraftkingsEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventStreamParams = TypedDict('DraftkingsEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventContextDefaultParams = TypedDict('DraftkingsEventContextDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventContextTextResponseParams = TypedDict('DraftkingsEventContextTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventContextStreamParams = TypedDict('DraftkingsEventContextStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_id': Required[str],
}, total=False)

DraftkingsEventMarketsDefaultParams = TypedDict('DraftkingsEventMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsEventMarketsTextResponseParams = TypedDict('DraftkingsEventMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsEventMarketsStreamParams = TypedDict('DraftkingsEventMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsFeaturedLeaguesDefaultParams = TypedDict('DraftkingsFeaturedLeaguesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsFeaturedLeaguesTextResponseParams = TypedDict('DraftkingsFeaturedLeaguesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsFeaturedLeaguesStreamParams = TypedDict('DraftkingsFeaturedLeaguesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsFuturesDefaultParams = TypedDict('DraftkingsFuturesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsFuturesTextResponseParams = TypedDict('DraftkingsFuturesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsFuturesStreamParams = TypedDict('DraftkingsFuturesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league_id': Required[str],
    'subcategory_id': Required[str],
}, total=False)

DraftkingsLeagueEventsDefaultParams = TypedDict('DraftkingsLeagueEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league_id': Required[str],
}, total=False)

DraftkingsLeagueEventsTextResponseParams = TypedDict('DraftkingsLeagueEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league_id': Required[str],
}, total=False)

DraftkingsLeagueEventsStreamParams = TypedDict('DraftkingsLeagueEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league_id': Required[str],
}, total=False)

DraftkingsLeaguesDefaultParams = TypedDict('DraftkingsLeaguesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsLeaguesTextResponseParams = TypedDict('DraftkingsLeaguesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsLeaguesStreamParams = TypedDict('DraftkingsLeaguesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsLiveDefaultParams = TypedDict('DraftkingsLiveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsLiveTextResponseParams = TypedDict('DraftkingsLiveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsLiveStreamParams = TypedDict('DraftkingsLiveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsOddsDefaultParams = TypedDict('DraftkingsOddsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league_id': Required[str],
}, total=False)

DraftkingsOddsTextResponseParams = TypedDict('DraftkingsOddsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league_id': Required[str],
}, total=False)

DraftkingsOddsStreamParams = TypedDict('DraftkingsOddsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league_id': Required[str],
}, total=False)

DraftkingsQuickLinksDefaultParams = TypedDict('DraftkingsQuickLinksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DraftkingsQuickLinksTextResponseParams = TypedDict('DraftkingsQuickLinksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DraftkingsQuickLinksStreamParams = TypedDict('DraftkingsQuickLinksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DraftkingsTeamDefaultParams = TypedDict('DraftkingsTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team_id': Required[str],
    'sport': Required[Literal['football', 'hockey', 'basketball', 'baseball']],
    'slug': Required[str],
}, total=False)

DraftkingsTeamTextResponseParams = TypedDict('DraftkingsTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team_id': Required[str],
    'sport': Required[Literal['football', 'hockey', 'basketball', 'baseball']],
    'slug': Required[str],
}, total=False)

DraftkingsTeamStreamParams = TypedDict('DraftkingsTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team_id': Required[str],
    'sport': Required[Literal['football', 'hockey', 'basketball', 'baseball']],
    'slug': Required[str],
}, total=False)

DraftkingsTeamsDefaultParams = TypedDict('DraftkingsTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nhl', 'nba', 'cbb', 'mlb', 'cfb']],
}, total=False)

DraftkingsTeamsTextResponseParams = TypedDict('DraftkingsTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nhl', 'nba', 'cbb', 'mlb', 'cfb']],
}, total=False)

DraftkingsTeamsStreamParams = TypedDict('DraftkingsTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nhl', 'nba', 'cbb', 'mlb', 'cfb']],
}, total=False)
