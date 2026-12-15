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

ModelPgatourResponseDoc = TypedDict('ModelPgatourResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelPgatourTournamentLinksResponseDoc = TypedDict('ModelPgatourTournamentLinksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPgatourTournamentLinks],
    'msg': NotRequired[str],
}, total=False)

ModelPgatourTournamentLinks = TypedDict('ModelPgatourTournamentLinks', {
    'links': NotRequired[list[ModelPgatourTournamentLink]],
    'unlinked_tournament_ids': NotRequired[list[str]],
}, total=False)

ModelPgatourTournamentLink = TypedDict('ModelPgatourTournamentLink', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'source_path': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelPgatourStatOptionsResponseDoc = TypedDict('ModelPgatourStatOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPgatourStatChoices],
    'msg': NotRequired[str],
}, total=False)

ModelPgatourStatChoices = TypedDict('ModelPgatourStatChoices', {
    'queryTypes': NotRequired[list[str]],
    'statId': NotRequired[str],
    'tourCode': NotRequired[str],
    'tournamentPills': NotRequired[list[ModelPgatourStatTournament]],
    'year': NotRequired[int],
    'yearPills': NotRequired[list[ModelPgatourStatYear]],
}, total=False)

ModelPgatourStatYear = TypedDict('ModelPgatourStatYear', {
    'displaySeason': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelPgatourStatTournament = TypedDict('ModelPgatourStatTournament', {
    'displayName': NotRequired[str],
    'tournamentId': NotRequired[str],
}, total=False)

ModelPgatourScheduleSeasonsResponseDoc = TypedDict('ModelPgatourScheduleSeasonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelPgatourSeasonChoice]],
    'msg': NotRequired[str],
}, total=False)

ModelPgatourSeasonChoice = TypedDict('ModelPgatourSeasonChoice', {
    'display': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

PgatourCupsResponse = ModelPgatourResponseDoc
PgatourCupsParams = TypedDict('PgatourCupsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PgatourCupStandingsResponse = ModelPgatourResponseDoc
PgatourCupStandingsParams = TypedDict('PgatourCupStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cup_id': Required[str],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourCupOptionsResponse = ModelPgatourResponseDoc
PgatourCupOptionsParams = TypedDict('PgatourCupOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cup_id': Required[str],
    'year': NotRequired[int],
}, total=False)

PgatourHoleByHoleResponse = ModelPgatourResponseDoc
PgatourHoleByHoleParams = TypedDict('PgatourHoleByHoleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament_id': Required[str],
    'round': NotRequired[int],
}, total=False)

PgatourLeaderboardResponse = ModelPgatourResponseDoc
PgatourLeaderboardParams = TypedDict('PgatourLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayersResponse = ModelPgatourResponseDoc
PgatourPlayersParams = TypedDict('PgatourPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayerResponse = ModelPgatourResponseDoc
PgatourPlayerParams = TypedDict('PgatourPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerCareerResponse = ModelPgatourResponseDoc
PgatourPlayerCareerParams = TypedDict('PgatourPlayerCareerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerResultsResponse = ModelPgatourResponseDoc
PgatourPlayerResultsParams = TypedDict('PgatourPlayerResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'type': NotRequired[Literal['season', 'tournament', 'course', 'majors', 'career']],
    'tour': NotRequired[str],
    'season': NotRequired[str],
    'tournament_id': NotRequired[str],
    'course_id': NotRequired[str],
}, total=False)

PgatourPlayerStatsResponse = ModelPgatourResponseDoc
PgatourPlayerStatsParams = TypedDict('PgatourPlayerStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[str],
    'tour': NotRequired[str],
    'season': NotRequired[str],
}, total=False)

PgatourPriorityRankingsResponse = ModelPgatourResponseDoc
PgatourPriorityRankingsParams = TypedDict('PgatourPriorityRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourRecordsResponse = ModelPgatourResponseDoc
PgatourRecordsParams = TypedDict('PgatourRecordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PgatourRecordStatResponse = ModelPgatourResponseDoc
PgatourRecordStatParams = TypedDict('PgatourRecordStatParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'record_id': Required[str],
}, total=False)

PgatourScheduleResponse = ModelPgatourResponseDoc
PgatourScheduleParams = TypedDict('PgatourScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'season': NotRequired[int],
}, total=False)

PgatourScheduleSeasonsResponse = ModelPgatourScheduleSeasonsResponseDoc
PgatourScheduleSeasonsParams = TypedDict('PgatourScheduleSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourScorecardResponse = ModelPgatourResponseDoc
PgatourScorecardParams = TypedDict('PgatourScorecardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardStatsResponse = ModelPgatourResponseDoc
PgatourScorecardStatsParams = TypedDict('PgatourScorecardStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourShotDetailsResponse = ModelPgatourResponseDoc
PgatourShotDetailsParams = TypedDict('PgatourShotDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament_id': Required[str],
    'player_id': Required[str],
    'round': Required[int],
}, total=False)

PgatourSignatureStandingsResponse = ModelPgatourResponseDoc
PgatourSignatureStandingsParams = TypedDict('PgatourSignatureStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PgatourStatsResponse = ModelPgatourResponseDoc
PgatourStatsParams = TypedDict('PgatourStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourStatDetailResponse = ModelPgatourResponseDoc
PgatourStatDetailParams = TypedDict('PgatourStatDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourStatOptionsResponse = ModelPgatourStatOptionsResponseDoc
PgatourStatOptionsParams = TypedDict('PgatourStatOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourTournamentLeaderboardResponse = ModelPgatourResponseDoc
PgatourTournamentLeaderboardParams = TypedDict('PgatourTournamentLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament_id': Required[str],
}, total=False)

PgatourTournamentLinksResponse = ModelPgatourTournamentLinksResponseDoc
PgatourTournamentLinksParams = TypedDict('PgatourTournamentLinksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PgatourTournamentBroadcastResponse = ModelPgatourResponseDoc
PgatourTournamentBroadcastParams = TypedDict('PgatourTournamentBroadcastParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentCourseStatsResponse = ModelPgatourResponseDoc
PgatourTournamentCourseStatsParams = TypedDict('PgatourTournamentCourseStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentFieldResponse = ModelPgatourResponseDoc
PgatourTournamentFieldParams = TypedDict('PgatourTournamentFieldParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentOverviewResponse = ModelPgatourResponseDoc
PgatourTournamentOverviewParams = TypedDict('PgatourTournamentOverviewParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentPastResultsResponse = ModelPgatourResponseDoc
PgatourTournamentPastResultsParams = TypedDict('PgatourTournamentPastResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentTeeTimesResponse = ModelPgatourResponseDoc
PgatourTournamentTeeTimesParams = TypedDict('PgatourTournamentTeeTimesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentWeatherResponse = ModelPgatourResponseDoc
PgatourTournamentWeatherParams = TypedDict('PgatourTournamentWeatherParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

class PgatourGroup:
    @overload
    def cups(self, **params: Unpack[PgatourCupsStreamParams]) -> BinaryIO: ...
    @overload
    def cups(self, **params: Unpack[PgatourCupsTextResponseParams]) -> str: ...
    @overload
    def cups(self, **params: Unpack[PgatourCupsDefaultParams]) -> PgatourCupsResponse: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsTextResponseParams]) -> str: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsDefaultParams]) -> PgatourCupStandingsResponse: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsTextResponseParams]) -> str: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsDefaultParams]) -> PgatourCupOptionsResponse: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleStreamParams]) -> BinaryIO: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleTextResponseParams]) -> str: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleDefaultParams]) -> PgatourHoleByHoleResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardDefaultParams]) -> PgatourLeaderboardResponse: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersDefaultParams]) -> PgatourPlayersResponse: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerDefaultParams]) -> PgatourPlayerResponse: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerStreamParams]) -> BinaryIO: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerTextResponseParams]) -> str: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerDefaultParams]) -> PgatourPlayerCareerResponse: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsStreamParams]) -> BinaryIO: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsTextResponseParams]) -> str: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsDefaultParams]) -> PgatourPlayerResultsResponse: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsDefaultParams]) -> PgatourPlayerStatsResponse: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsTextResponseParams]) -> str: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsDefaultParams]) -> PgatourPriorityRankingsResponse: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsTextResponseParams]) -> str: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsDefaultParams]) -> PgatourRecordsResponse: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatStreamParams]) -> BinaryIO: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatTextResponseParams]) -> str: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatDefaultParams]) -> PgatourRecordStatResponse: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleDefaultParams]) -> PgatourScheduleResponse: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsTextResponseParams]) -> str: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsDefaultParams]) -> PgatourScheduleSeasonsResponse: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardStreamParams]) -> BinaryIO: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardTextResponseParams]) -> str: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardDefaultParams]) -> PgatourScorecardResponse: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsStreamParams]) -> BinaryIO: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsTextResponseParams]) -> str: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsDefaultParams]) -> PgatourScorecardStatsResponse: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsTextResponseParams]) -> str: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsDefaultParams]) -> PgatourShotDetailsResponse: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsTextResponseParams]) -> str: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsDefaultParams]) -> PgatourSignatureStandingsResponse: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsDefaultParams]) -> PgatourStatsResponse: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailStreamParams]) -> BinaryIO: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailTextResponseParams]) -> str: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailDefaultParams]) -> PgatourStatDetailResponse: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsTextResponseParams]) -> str: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsDefaultParams]) -> PgatourStatOptionsResponse: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardTextResponseParams]) -> str: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardDefaultParams]) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksTextResponseParams]) -> str: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksDefaultParams]) -> PgatourTournamentLinksResponse: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastTextResponseParams]) -> str: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastDefaultParams]) -> PgatourTournamentBroadcastResponse: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsTextResponseParams]) -> str: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsDefaultParams]) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldTextResponseParams]) -> str: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldDefaultParams]) -> PgatourTournamentFieldResponse: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewTextResponseParams]) -> str: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewDefaultParams]) -> PgatourTournamentOverviewResponse: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsTextResponseParams]) -> str: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsDefaultParams]) -> PgatourTournamentPastResultsResponse: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesTextResponseParams]) -> str: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesDefaultParams]) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherTextResponseParams]) -> str: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherDefaultParams]) -> PgatourTournamentWeatherResponse: ...

OperationId = Literal[
    'pgatour-cups',
    'pgatour-cup-standings',
    'pgatour-cup-options',
    'pgatour-hole-by-hole',
    'pgatour-leaderboard',
    'pgatour-players',
    'pgatour-player',
    'pgatour-player-career',
    'pgatour-player-results',
    'pgatour-player-stats',
    'pgatour-priority-rankings',
    'pgatour-records',
    'pgatour-record-stat',
    'pgatour-schedule',
    'pgatour-schedule-seasons',
    'pgatour-scorecard',
    'pgatour-scorecard-stats',
    'pgatour-shot-details',
    'pgatour-signature-standings',
    'pgatour-stats',
    'pgatour-stat-detail',
    'pgatour-stat-options',
    'pgatour-tournament-leaderboard',
    'pgatour-tournament-links',
    'pgatour-tournament-broadcast',
    'pgatour-tournament-course-stats',
    'pgatour-tournament-field',
    'pgatour-tournament-overview',
    'pgatour-tournament-past-results',
    'pgatour-tournament-tee-times',
    'pgatour-tournament-weather',
]

class CrawloraClient:
    pgatour: PgatourGroup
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
        operation_id: Literal['pgatour-cups'],
        params: PgatourCupsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-cup-standings'],
        params: PgatourCupStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-cup-options'],
        params: PgatourCupOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-hole-by-hole'],
        params: PgatourHoleByHoleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourHoleByHoleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-leaderboard'],
        params: PgatourLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-players'],
        params: PgatourPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-player'],
        params: PgatourPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-player-career'],
        params: PgatourPlayerCareerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerCareerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-player-results'],
        params: PgatourPlayerResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-player-stats'],
        params: PgatourPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-priority-rankings'],
        params: PgatourPriorityRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPriorityRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-records'],
        params: PgatourRecordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourRecordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-record-stat'],
        params: PgatourRecordStatParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourRecordStatResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-schedule'],
        params: PgatourScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-schedule-seasons'],
        params: PgatourScheduleSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScheduleSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-scorecard'],
        params: PgatourScorecardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScorecardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-scorecard-stats'],
        params: PgatourScorecardStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScorecardStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-shot-details'],
        params: PgatourShotDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourShotDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-signature-standings'],
        params: PgatourSignatureStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourSignatureStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-stats'],
        params: PgatourStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-stat-detail'],
        params: PgatourStatDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-stat-options'],
        params: PgatourStatOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-leaderboard'],
        params: PgatourTournamentLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-links'],
        params: PgatourTournamentLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentLinksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-broadcast'],
        params: PgatourTournamentBroadcastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentBroadcastResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-course-stats'],
        params: PgatourTournamentCourseStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-field'],
        params: PgatourTournamentFieldParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentFieldResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-overview'],
        params: PgatourTournamentOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentOverviewResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-past-results'],
        params: PgatourTournamentPastResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentPastResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-tee-times'],
        params: PgatourTournamentTeeTimesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pgatour-tournament-weather'],
        params: PgatourTournamentWeatherParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentWeatherResponse: ...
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
        operation_id: Literal['pgatour-cups'],
        params: PgatourCupsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-cup-standings'],
        params: PgatourCupStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-cup-options'],
        params: PgatourCupOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourCupOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-hole-by-hole'],
        params: PgatourHoleByHoleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourHoleByHoleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-leaderboard'],
        params: PgatourLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-players'],
        params: PgatourPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-player'],
        params: PgatourPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-player-career'],
        params: PgatourPlayerCareerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerCareerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-player-results'],
        params: PgatourPlayerResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-player-stats'],
        params: PgatourPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPlayerStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-priority-rankings'],
        params: PgatourPriorityRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourPriorityRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-records'],
        params: PgatourRecordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourRecordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-record-stat'],
        params: PgatourRecordStatParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourRecordStatResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-schedule'],
        params: PgatourScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-schedule-seasons'],
        params: PgatourScheduleSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScheduleSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-scorecard'],
        params: PgatourScorecardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScorecardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-scorecard-stats'],
        params: PgatourScorecardStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourScorecardStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-shot-details'],
        params: PgatourShotDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourShotDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-signature-standings'],
        params: PgatourSignatureStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourSignatureStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-stats'],
        params: PgatourStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-stat-detail'],
        params: PgatourStatDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-stat-options'],
        params: PgatourStatOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourStatOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-leaderboard'],
        params: PgatourTournamentLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-links'],
        params: PgatourTournamentLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentLinksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-broadcast'],
        params: PgatourTournamentBroadcastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentBroadcastResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-course-stats'],
        params: PgatourTournamentCourseStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-field'],
        params: PgatourTournamentFieldParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentFieldResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-overview'],
        params: PgatourTournamentOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentOverviewResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-past-results'],
        params: PgatourTournamentPastResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentPastResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-tee-times'],
        params: PgatourTournamentTeeTimesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pgatour-tournament-weather'],
        params: PgatourTournamentWeatherParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PgatourTournamentWeatherResponse: ...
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

class PGATourClient(CrawloraClient):
    def __enter__(self) -> PGATourClient: ...
    @overload
    def cups(self, **params: Unpack[PgatourCupsStreamParams]) -> BinaryIO: ...
    @overload
    def cups(self, **params: Unpack[PgatourCupsTextResponseParams]) -> str: ...
    @overload
    def cups(self, **params: Unpack[PgatourCupsDefaultParams]) -> PgatourCupsResponse: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsTextResponseParams]) -> str: ...
    @overload
    def cup_standings(self, **params: Unpack[PgatourCupStandingsDefaultParams]) -> PgatourCupStandingsResponse: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsTextResponseParams]) -> str: ...
    @overload
    def cup_options(self, **params: Unpack[PgatourCupOptionsDefaultParams]) -> PgatourCupOptionsResponse: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleStreamParams]) -> BinaryIO: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleTextResponseParams]) -> str: ...
    @overload
    def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleDefaultParams]) -> PgatourHoleByHoleResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[PgatourLeaderboardDefaultParams]) -> PgatourLeaderboardResponse: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[PgatourPlayersDefaultParams]) -> PgatourPlayersResponse: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[PgatourPlayerDefaultParams]) -> PgatourPlayerResponse: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerStreamParams]) -> BinaryIO: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerTextResponseParams]) -> str: ...
    @overload
    def player_career(self, **params: Unpack[PgatourPlayerCareerDefaultParams]) -> PgatourPlayerCareerResponse: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsStreamParams]) -> BinaryIO: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsTextResponseParams]) -> str: ...
    @overload
    def player_results(self, **params: Unpack[PgatourPlayerResultsDefaultParams]) -> PgatourPlayerResultsResponse: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def player_stats(self, **params: Unpack[PgatourPlayerStatsDefaultParams]) -> PgatourPlayerStatsResponse: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsTextResponseParams]) -> str: ...
    @overload
    def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsDefaultParams]) -> PgatourPriorityRankingsResponse: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsTextResponseParams]) -> str: ...
    @overload
    def records(self, **params: Unpack[PgatourRecordsDefaultParams]) -> PgatourRecordsResponse: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatStreamParams]) -> BinaryIO: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatTextResponseParams]) -> str: ...
    @overload
    def record_stat(self, **params: Unpack[PgatourRecordStatDefaultParams]) -> PgatourRecordStatResponse: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[PgatourScheduleDefaultParams]) -> PgatourScheduleResponse: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsTextResponseParams]) -> str: ...
    @overload
    def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsDefaultParams]) -> PgatourScheduleSeasonsResponse: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardStreamParams]) -> BinaryIO: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardTextResponseParams]) -> str: ...
    @overload
    def scorecard(self, **params: Unpack[PgatourScorecardDefaultParams]) -> PgatourScorecardResponse: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsStreamParams]) -> BinaryIO: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsTextResponseParams]) -> str: ...
    @overload
    def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsDefaultParams]) -> PgatourScorecardStatsResponse: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsTextResponseParams]) -> str: ...
    @overload
    def shot_details(self, **params: Unpack[PgatourShotDetailsDefaultParams]) -> PgatourShotDetailsResponse: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsTextResponseParams]) -> str: ...
    @overload
    def signature_standings(self, **params: Unpack[PgatourSignatureStandingsDefaultParams]) -> PgatourSignatureStandingsResponse: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[PgatourStatsDefaultParams]) -> PgatourStatsResponse: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailStreamParams]) -> BinaryIO: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailTextResponseParams]) -> str: ...
    @overload
    def stat_detail(self, **params: Unpack[PgatourStatDetailDefaultParams]) -> PgatourStatDetailResponse: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsTextResponseParams]) -> str: ...
    @overload
    def stat_options(self, **params: Unpack[PgatourStatOptionsDefaultParams]) -> PgatourStatOptionsResponse: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardTextResponseParams]) -> str: ...
    @overload
    def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardDefaultParams]) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksTextResponseParams]) -> str: ...
    @overload
    def tournament_links(self, **params: Unpack[PgatourTournamentLinksDefaultParams]) -> PgatourTournamentLinksResponse: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastTextResponseParams]) -> str: ...
    @overload
    def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastDefaultParams]) -> PgatourTournamentBroadcastResponse: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsTextResponseParams]) -> str: ...
    @overload
    def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsDefaultParams]) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldTextResponseParams]) -> str: ...
    @overload
    def tournament_field(self, **params: Unpack[PgatourTournamentFieldDefaultParams]) -> PgatourTournamentFieldResponse: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewTextResponseParams]) -> str: ...
    @overload
    def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewDefaultParams]) -> PgatourTournamentOverviewResponse: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsTextResponseParams]) -> str: ...
    @overload
    def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsDefaultParams]) -> PgatourTournamentPastResultsResponse: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesTextResponseParams]) -> str: ...
    @overload
    def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesDefaultParams]) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherTextResponseParams]) -> str: ...
    @overload
    def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherDefaultParams]) -> PgatourTournamentWeatherResponse: ...

class AsyncPGATourClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPGATourClient: ...
    pgatour: _AsyncPgatourGroup
    @overload
    async def cups(self, **params: Unpack[PgatourCupsStreamParams]) -> BinaryIO: ...
    @overload
    async def cups(self, **params: Unpack[PgatourCupsTextResponseParams]) -> str: ...
    @overload
    async def cups(self, **params: Unpack[PgatourCupsDefaultParams]) -> PgatourCupsResponse: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsTextResponseParams]) -> str: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsDefaultParams]) -> PgatourCupStandingsResponse: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsTextResponseParams]) -> str: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsDefaultParams]) -> PgatourCupOptionsResponse: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleStreamParams]) -> BinaryIO: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleTextResponseParams]) -> str: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleDefaultParams]) -> PgatourHoleByHoleResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardDefaultParams]) -> PgatourLeaderboardResponse: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersDefaultParams]) -> PgatourPlayersResponse: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerDefaultParams]) -> PgatourPlayerResponse: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerStreamParams]) -> BinaryIO: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerTextResponseParams]) -> str: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerDefaultParams]) -> PgatourPlayerCareerResponse: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsTextResponseParams]) -> str: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsDefaultParams]) -> PgatourPlayerResultsResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsDefaultParams]) -> PgatourPlayerStatsResponse: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsTextResponseParams]) -> str: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsDefaultParams]) -> PgatourPriorityRankingsResponse: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsTextResponseParams]) -> str: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsDefaultParams]) -> PgatourRecordsResponse: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatStreamParams]) -> BinaryIO: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatTextResponseParams]) -> str: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatDefaultParams]) -> PgatourRecordStatResponse: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleDefaultParams]) -> PgatourScheduleResponse: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsTextResponseParams]) -> str: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsDefaultParams]) -> PgatourScheduleSeasonsResponse: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardStreamParams]) -> BinaryIO: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardTextResponseParams]) -> str: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardDefaultParams]) -> PgatourScorecardResponse: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsTextResponseParams]) -> str: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsDefaultParams]) -> PgatourScorecardStatsResponse: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsTextResponseParams]) -> str: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsDefaultParams]) -> PgatourShotDetailsResponse: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsTextResponseParams]) -> str: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsDefaultParams]) -> PgatourSignatureStandingsResponse: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsDefaultParams]) -> PgatourStatsResponse: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailTextResponseParams]) -> str: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailDefaultParams]) -> PgatourStatDetailResponse: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsTextResponseParams]) -> str: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsDefaultParams]) -> PgatourStatOptionsResponse: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardDefaultParams]) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksTextResponseParams]) -> str: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksDefaultParams]) -> PgatourTournamentLinksResponse: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastTextResponseParams]) -> str: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastDefaultParams]) -> PgatourTournamentBroadcastResponse: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsTextResponseParams]) -> str: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsDefaultParams]) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldTextResponseParams]) -> str: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldDefaultParams]) -> PgatourTournamentFieldResponse: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewTextResponseParams]) -> str: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewDefaultParams]) -> PgatourTournamentOverviewResponse: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsTextResponseParams]) -> str: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsDefaultParams]) -> PgatourTournamentPastResultsResponse: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesTextResponseParams]) -> str: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesDefaultParams]) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherTextResponseParams]) -> str: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherDefaultParams]) -> PgatourTournamentWeatherResponse: ...

class _AsyncPgatourGroup:
    @overload
    async def cups(self, **params: Unpack[PgatourCupsStreamParams]) -> BinaryIO: ...
    @overload
    async def cups(self, **params: Unpack[PgatourCupsTextResponseParams]) -> str: ...
    @overload
    async def cups(self, **params: Unpack[PgatourCupsDefaultParams]) -> PgatourCupsResponse: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsTextResponseParams]) -> str: ...
    @overload
    async def cup_standings(self, **params: Unpack[PgatourCupStandingsDefaultParams]) -> PgatourCupStandingsResponse: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsTextResponseParams]) -> str: ...
    @overload
    async def cup_options(self, **params: Unpack[PgatourCupOptionsDefaultParams]) -> PgatourCupOptionsResponse: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleStreamParams]) -> BinaryIO: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleTextResponseParams]) -> str: ...
    @overload
    async def hole_by_hole(self, **params: Unpack[PgatourHoleByHoleDefaultParams]) -> PgatourHoleByHoleResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[PgatourLeaderboardDefaultParams]) -> PgatourLeaderboardResponse: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[PgatourPlayersDefaultParams]) -> PgatourPlayersResponse: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[PgatourPlayerDefaultParams]) -> PgatourPlayerResponse: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerStreamParams]) -> BinaryIO: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerTextResponseParams]) -> str: ...
    @overload
    async def player_career(self, **params: Unpack[PgatourPlayerCareerDefaultParams]) -> PgatourPlayerCareerResponse: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsTextResponseParams]) -> str: ...
    @overload
    async def player_results(self, **params: Unpack[PgatourPlayerResultsDefaultParams]) -> PgatourPlayerResultsResponse: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def player_stats(self, **params: Unpack[PgatourPlayerStatsDefaultParams]) -> PgatourPlayerStatsResponse: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsTextResponseParams]) -> str: ...
    @overload
    async def priority_rankings(self, **params: Unpack[PgatourPriorityRankingsDefaultParams]) -> PgatourPriorityRankingsResponse: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsTextResponseParams]) -> str: ...
    @overload
    async def records(self, **params: Unpack[PgatourRecordsDefaultParams]) -> PgatourRecordsResponse: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatStreamParams]) -> BinaryIO: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatTextResponseParams]) -> str: ...
    @overload
    async def record_stat(self, **params: Unpack[PgatourRecordStatDefaultParams]) -> PgatourRecordStatResponse: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[PgatourScheduleDefaultParams]) -> PgatourScheduleResponse: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsTextResponseParams]) -> str: ...
    @overload
    async def schedule_seasons(self, **params: Unpack[PgatourScheduleSeasonsDefaultParams]) -> PgatourScheduleSeasonsResponse: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardStreamParams]) -> BinaryIO: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardTextResponseParams]) -> str: ...
    @overload
    async def scorecard(self, **params: Unpack[PgatourScorecardDefaultParams]) -> PgatourScorecardResponse: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsTextResponseParams]) -> str: ...
    @overload
    async def scorecard_stats(self, **params: Unpack[PgatourScorecardStatsDefaultParams]) -> PgatourScorecardStatsResponse: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsTextResponseParams]) -> str: ...
    @overload
    async def shot_details(self, **params: Unpack[PgatourShotDetailsDefaultParams]) -> PgatourShotDetailsResponse: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsTextResponseParams]) -> str: ...
    @overload
    async def signature_standings(self, **params: Unpack[PgatourSignatureStandingsDefaultParams]) -> PgatourSignatureStandingsResponse: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[PgatourStatsDefaultParams]) -> PgatourStatsResponse: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailTextResponseParams]) -> str: ...
    @overload
    async def stat_detail(self, **params: Unpack[PgatourStatDetailDefaultParams]) -> PgatourStatDetailResponse: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsTextResponseParams]) -> str: ...
    @overload
    async def stat_options(self, **params: Unpack[PgatourStatOptionsDefaultParams]) -> PgatourStatOptionsResponse: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def tournament_leaderboard(self, **params: Unpack[PgatourTournamentLeaderboardDefaultParams]) -> PgatourTournamentLeaderboardResponse: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksTextResponseParams]) -> str: ...
    @overload
    async def tournament_links(self, **params: Unpack[PgatourTournamentLinksDefaultParams]) -> PgatourTournamentLinksResponse: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastTextResponseParams]) -> str: ...
    @overload
    async def tournament_broadcast(self, **params: Unpack[PgatourTournamentBroadcastDefaultParams]) -> PgatourTournamentBroadcastResponse: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsTextResponseParams]) -> str: ...
    @overload
    async def tournament_course_stats(self, **params: Unpack[PgatourTournamentCourseStatsDefaultParams]) -> PgatourTournamentCourseStatsResponse: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldTextResponseParams]) -> str: ...
    @overload
    async def tournament_field(self, **params: Unpack[PgatourTournamentFieldDefaultParams]) -> PgatourTournamentFieldResponse: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewTextResponseParams]) -> str: ...
    @overload
    async def tournament_overview(self, **params: Unpack[PgatourTournamentOverviewDefaultParams]) -> PgatourTournamentOverviewResponse: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsTextResponseParams]) -> str: ...
    @overload
    async def tournament_past_results(self, **params: Unpack[PgatourTournamentPastResultsDefaultParams]) -> PgatourTournamentPastResultsResponse: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesTextResponseParams]) -> str: ...
    @overload
    async def tournament_tee_times(self, **params: Unpack[PgatourTournamentTeeTimesDefaultParams]) -> PgatourTournamentTeeTimesResponse: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherTextResponseParams]) -> str: ...
    @overload
    async def tournament_weather(self, **params: Unpack[PgatourTournamentWeatherDefaultParams]) -> PgatourTournamentWeatherResponse: ...

PgatourCupsDefaultParams = TypedDict('PgatourCupsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PgatourCupsTextResponseParams = TypedDict('PgatourCupsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PgatourCupsStreamParams = TypedDict('PgatourCupsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PgatourCupStandingsDefaultParams = TypedDict('PgatourCupStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourCupStandingsTextResponseParams = TypedDict('PgatourCupStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourCupStandingsStreamParams = TypedDict('PgatourCupStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourCupOptionsDefaultParams = TypedDict('PgatourCupOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
}, total=False)

PgatourCupOptionsTextResponseParams = TypedDict('PgatourCupOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
}, total=False)

PgatourCupOptionsStreamParams = TypedDict('PgatourCupOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cup_id': Required[str],
    'year': NotRequired[int],
}, total=False)

PgatourHoleByHoleDefaultParams = TypedDict('PgatourHoleByHoleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament_id': Required[str],
    'round': NotRequired[int],
}, total=False)

PgatourHoleByHoleTextResponseParams = TypedDict('PgatourHoleByHoleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament_id': Required[str],
    'round': NotRequired[int],
}, total=False)

PgatourHoleByHoleStreamParams = TypedDict('PgatourHoleByHoleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament_id': Required[str],
    'round': NotRequired[int],
}, total=False)

PgatourLeaderboardDefaultParams = TypedDict('PgatourLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourLeaderboardTextResponseParams = TypedDict('PgatourLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourLeaderboardStreamParams = TypedDict('PgatourLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayersDefaultParams = TypedDict('PgatourPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayersTextResponseParams = TypedDict('PgatourPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayersStreamParams = TypedDict('PgatourPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourPlayerDefaultParams = TypedDict('PgatourPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerTextResponseParams = TypedDict('PgatourPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerStreamParams = TypedDict('PgatourPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerCareerDefaultParams = TypedDict('PgatourPlayerCareerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerCareerTextResponseParams = TypedDict('PgatourPlayerCareerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerCareerStreamParams = TypedDict('PgatourPlayerCareerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
}, total=False)

PgatourPlayerResultsDefaultParams = TypedDict('PgatourPlayerResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'type': NotRequired[Literal['season', 'tournament', 'course', 'majors', 'career']],
    'tour': NotRequired[str],
    'season': NotRequired[str],
    'tournament_id': NotRequired[str],
    'course_id': NotRequired[str],
}, total=False)

PgatourPlayerResultsTextResponseParams = TypedDict('PgatourPlayerResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'type': NotRequired[Literal['season', 'tournament', 'course', 'majors', 'career']],
    'tour': NotRequired[str],
    'season': NotRequired[str],
    'tournament_id': NotRequired[str],
    'course_id': NotRequired[str],
}, total=False)

PgatourPlayerResultsStreamParams = TypedDict('PgatourPlayerResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'type': NotRequired[Literal['season', 'tournament', 'course', 'majors', 'career']],
    'tour': NotRequired[str],
    'season': NotRequired[str],
    'tournament_id': NotRequired[str],
    'course_id': NotRequired[str],
}, total=False)

PgatourPlayerStatsDefaultParams = TypedDict('PgatourPlayerStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[str],
    'tour': NotRequired[str],
    'season': NotRequired[str],
}, total=False)

PgatourPlayerStatsTextResponseParams = TypedDict('PgatourPlayerStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[str],
    'tour': NotRequired[str],
    'season': NotRequired[str],
}, total=False)

PgatourPlayerStatsStreamParams = TypedDict('PgatourPlayerStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[str],
    'tour': NotRequired[str],
    'season': NotRequired[str],
}, total=False)

PgatourPriorityRankingsDefaultParams = TypedDict('PgatourPriorityRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourPriorityRankingsTextResponseParams = TypedDict('PgatourPriorityRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourPriorityRankingsStreamParams = TypedDict('PgatourPriorityRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourRecordsDefaultParams = TypedDict('PgatourRecordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PgatourRecordsTextResponseParams = TypedDict('PgatourRecordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PgatourRecordsStreamParams = TypedDict('PgatourRecordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PgatourRecordStatDefaultParams = TypedDict('PgatourRecordStatDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'record_id': Required[str],
}, total=False)

PgatourRecordStatTextResponseParams = TypedDict('PgatourRecordStatTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'record_id': Required[str],
}, total=False)

PgatourRecordStatStreamParams = TypedDict('PgatourRecordStatStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'record_id': Required[str],
}, total=False)

PgatourScheduleDefaultParams = TypedDict('PgatourScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'season': NotRequired[int],
}, total=False)

PgatourScheduleTextResponseParams = TypedDict('PgatourScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'season': NotRequired[int],
}, total=False)

PgatourScheduleStreamParams = TypedDict('PgatourScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'season': NotRequired[int],
}, total=False)

PgatourScheduleSeasonsDefaultParams = TypedDict('PgatourScheduleSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourScheduleSeasonsTextResponseParams = TypedDict('PgatourScheduleSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourScheduleSeasonsStreamParams = TypedDict('PgatourScheduleSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourScorecardDefaultParams = TypedDict('PgatourScorecardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardTextResponseParams = TypedDict('PgatourScorecardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardStreamParams = TypedDict('PgatourScorecardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardStatsDefaultParams = TypedDict('PgatourScorecardStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardStatsTextResponseParams = TypedDict('PgatourScorecardStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourScorecardStatsStreamParams = TypedDict('PgatourScorecardStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
}, total=False)

PgatourShotDetailsDefaultParams = TypedDict('PgatourShotDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
    'round': Required[int],
}, total=False)

PgatourShotDetailsTextResponseParams = TypedDict('PgatourShotDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
    'round': Required[int],
}, total=False)

PgatourShotDetailsStreamParams = TypedDict('PgatourShotDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament_id': Required[str],
    'player_id': Required[str],
    'round': Required[int],
}, total=False)

PgatourSignatureStandingsDefaultParams = TypedDict('PgatourSignatureStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PgatourSignatureStandingsTextResponseParams = TypedDict('PgatourSignatureStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PgatourSignatureStandingsStreamParams = TypedDict('PgatourSignatureStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PgatourStatsDefaultParams = TypedDict('PgatourStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourStatsTextResponseParams = TypedDict('PgatourStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourStatsStreamParams = TypedDict('PgatourStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
}, total=False)

PgatourStatDetailDefaultParams = TypedDict('PgatourStatDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourStatDetailTextResponseParams = TypedDict('PgatourStatDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourStatDetailStreamParams = TypedDict('PgatourStatDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
    'query_type': NotRequired[Literal['THROUGH_EVENT', 'EVENT_ONLY']],
    'tournament_id': NotRequired[str],
}, total=False)

PgatourStatOptionsDefaultParams = TypedDict('PgatourStatOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourStatOptionsTextResponseParams = TypedDict('PgatourStatOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourStatOptionsStreamParams = TypedDict('PgatourStatOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'stat_id': Required[str],
    'tour': NotRequired[Literal['R', 'S', 'H', 'Y']],
    'year': NotRequired[int],
}, total=False)

PgatourTournamentLeaderboardDefaultParams = TypedDict('PgatourTournamentLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament_id': Required[str],
}, total=False)

PgatourTournamentLeaderboardTextResponseParams = TypedDict('PgatourTournamentLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament_id': Required[str],
}, total=False)

PgatourTournamentLeaderboardStreamParams = TypedDict('PgatourTournamentLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament_id': Required[str],
}, total=False)

PgatourTournamentLinksDefaultParams = TypedDict('PgatourTournamentLinksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PgatourTournamentLinksTextResponseParams = TypedDict('PgatourTournamentLinksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PgatourTournamentLinksStreamParams = TypedDict('PgatourTournamentLinksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PgatourTournamentBroadcastDefaultParams = TypedDict('PgatourTournamentBroadcastDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentBroadcastTextResponseParams = TypedDict('PgatourTournamentBroadcastTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentBroadcastStreamParams = TypedDict('PgatourTournamentBroadcastStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentCourseStatsDefaultParams = TypedDict('PgatourTournamentCourseStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentCourseStatsTextResponseParams = TypedDict('PgatourTournamentCourseStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentCourseStatsStreamParams = TypedDict('PgatourTournamentCourseStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentFieldDefaultParams = TypedDict('PgatourTournamentFieldDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentFieldTextResponseParams = TypedDict('PgatourTournamentFieldTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentFieldStreamParams = TypedDict('PgatourTournamentFieldStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentOverviewDefaultParams = TypedDict('PgatourTournamentOverviewDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentOverviewTextResponseParams = TypedDict('PgatourTournamentOverviewTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentOverviewStreamParams = TypedDict('PgatourTournamentOverviewStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentPastResultsDefaultParams = TypedDict('PgatourTournamentPastResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentPastResultsTextResponseParams = TypedDict('PgatourTournamentPastResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentPastResultsStreamParams = TypedDict('PgatourTournamentPastResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentTeeTimesDefaultParams = TypedDict('PgatourTournamentTeeTimesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentTeeTimesTextResponseParams = TypedDict('PgatourTournamentTeeTimesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentTeeTimesStreamParams = TypedDict('PgatourTournamentTeeTimesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentWeatherDefaultParams = TypedDict('PgatourTournamentWeatherDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentWeatherTextResponseParams = TypedDict('PgatourTournamentWeatherTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)

PgatourTournamentWeatherStreamParams = TypedDict('PgatourTournamentWeatherStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[str],
    'slug': Required[str],
    'id': Required[str],
}, total=False)
