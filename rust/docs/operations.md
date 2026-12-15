# Crawlora PGA TOUR Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `31`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pgatour | `pgatour.cups` | `pgatour-cups` | `GET /pgatour/cups` | none | `ApiKeyAuth` | `PgatourCupsResponse` |  |
| pgatour | `pgatour.cup_standings` | `pgatour-cup-standings` | `GET /pgatour/cups/{cup_id}` | `cup_id` (path String required)<br>`year` (query i64)<br>`query_type` (query String enum{THROUGH_EVENT, EVENT_ONLY})<br>`tournament_id` (query String) | `ApiKeyAuth` | `PgatourCupStandingsResponse` |  |
| pgatour | `pgatour.cup_options` | `pgatour-cup-options` | `GET /pgatour/cups/{cup_id}/options` | `cup_id` (path String required)<br>`year` (query i64) | `ApiKeyAuth` | `PgatourCupOptionsResponse` |  |
| pgatour | `pgatour.hole_by_hole` | `pgatour-hole-by-hole` | `GET /pgatour/hole-by-hole` | `tournament_id` (query String required)<br>`round` (query i64) | `ApiKeyAuth` | `PgatourHoleByHoleResponse` |  |
| pgatour | `pgatour.leaderboard` | `pgatour-leaderboard` | `GET /pgatour/leaderboard` | `tour` (query String enum{R, S, H, Y}) | `ApiKeyAuth` | `PgatourLeaderboardResponse` |  |
| pgatour | `pgatour.players` | `pgatour-players` | `GET /pgatour/players` | `tour` (query String enum{R, S, H, Y}) | `ApiKeyAuth` | `PgatourPlayersResponse` |  |
| pgatour | `pgatour.player` | `pgatour-player` | `GET /pgatour/players/{player_id}` | `player_id` (path String required) | `ApiKeyAuth` | `PgatourPlayerResponse` |  |
| pgatour | `pgatour.player_career` | `pgatour-player-career` | `GET /pgatour/players/{player_id}/career` | `player_id` (path String required) | `ApiKeyAuth` | `PgatourPlayerCareerResponse` |  |
| pgatour | `pgatour.player_results` | `pgatour-player-results` | `GET /pgatour/players/{player_id}/results` | `player_id` (path String required)<br>`type` (query String enum{season, tournament, course, majors, career})<br>`tour` (query String)<br>`season` (query String)<br>`tournament_id` (query String)<br>`course_id` (query String) | `ApiKeyAuth` | `PgatourPlayerResultsResponse` |  |
| pgatour | `pgatour.player_stats` | `pgatour-player-stats` | `GET /pgatour/players/{player_id}/stats` | `player_id` (path String required)<br>`tour` (query String)<br>`season` (query String) | `ApiKeyAuth` | `PgatourPlayerStatsResponse` |  |
| pgatour | `pgatour.priority_rankings` | `pgatour-priority-rankings` | `GET /pgatour/priority-rankings` | `tour` (query String enum{R, S, H, Y})<br>`year` (query i64) | `ApiKeyAuth` | `PgatourPriorityRankingsResponse` |  |
| pgatour | `pgatour.records` | `pgatour-records` | `GET /pgatour/records` | none | `ApiKeyAuth` | `PgatourRecordsResponse` |  |
| pgatour | `pgatour.record_stat` | `pgatour-record-stat` | `GET /pgatour/records/{record_id}` | `record_id` (path String required) | `ApiKeyAuth` | `PgatourRecordStatResponse` |  |
| pgatour | `pgatour.schedule` | `pgatour-schedule` | `GET /pgatour/schedule` | `tour` (query String enum{R, S, H, Y})<br>`season` (query i64) | `ApiKeyAuth` | `PgatourScheduleResponse` |  |
| pgatour | `pgatour.schedule_seasons` | `pgatour-schedule-seasons` | `GET /pgatour/schedule/seasons` | `tour` (query String enum{R, S, H, Y}) | `ApiKeyAuth` | `PgatourScheduleSeasonsResponse` |  |
| pgatour | `pgatour.scorecard` | `pgatour-scorecard` | `GET /pgatour/scorecard` | `tournament_id` (query String required)<br>`player_id` (query String required) | `ApiKeyAuth` | `PgatourScorecardResponse` |  |
| pgatour | `pgatour.scorecard_stats` | `pgatour-scorecard-stats` | `GET /pgatour/scorecard-stats` | `tournament_id` (query String required)<br>`player_id` (query String required) | `ApiKeyAuth` | `PgatourScorecardStatsResponse` |  |
| pgatour | `pgatour.shot_details` | `pgatour-shot-details` | `GET /pgatour/shot-details` | `tournament_id` (query String required)<br>`player_id` (query String required)<br>`round` (query i64 required) | `ApiKeyAuth` | `PgatourShotDetailsResponse` |  |
| pgatour | `pgatour.signature_standings` | `pgatour-signature-standings` | `GET /pgatour/signature-standings` | none | `ApiKeyAuth` | `PgatourSignatureStandingsResponse` |  |
| pgatour | `pgatour.stats` | `pgatour-stats` | `GET /pgatour/stats` | `tour` (query String enum{R, S, H, Y}) | `ApiKeyAuth` | `PgatourStatsResponse` |  |
| pgatour | `pgatour.stat_detail` | `pgatour-stat-detail` | `GET /pgatour/stats/{stat_id}` | `stat_id` (path String required)<br>`tour` (query String enum{R, S, H, Y})<br>`year` (query i64)<br>`query_type` (query String enum{THROUGH_EVENT, EVENT_ONLY})<br>`tournament_id` (query String) | `ApiKeyAuth` | `PgatourStatDetailResponse` |  |
| pgatour | `pgatour.stat_options` | `pgatour-stat-options` | `GET /pgatour/stats/{stat_id}/options` | `stat_id` (path String required)<br>`tour` (query String enum{R, S, H, Y})<br>`year` (query i64) | `ApiKeyAuth` | `PgatourStatOptionsResponse` |  |
| pgatour | `pgatour.tournament_leaderboard` | `pgatour-tournament-leaderboard` | `GET /pgatour/tournament-leaderboard` | `tournament_id` (query String required) | `ApiKeyAuth` | `PgatourTournamentLeaderboardResponse` |  |
| pgatour | `pgatour.tournament_links` | `pgatour-tournament-links` | `GET /pgatour/tournament-links` | none | `ApiKeyAuth` | `PgatourTournamentLinksResponse` |  |
| pgatour | `pgatour.tournament_broadcast` | `pgatour-tournament-broadcast` | `GET /pgatour/tournaments/{year}/{slug}/{id}/broadcast` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentBroadcastResponse` |  |
| pgatour | `pgatour.tournament_course_stats` | `pgatour-tournament-course-stats` | `GET /pgatour/tournaments/{year}/{slug}/{id}/course-stats` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentCourseStatsResponse` |  |
| pgatour | `pgatour.tournament_field` | `pgatour-tournament-field` | `GET /pgatour/tournaments/{year}/{slug}/{id}/field` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentFieldResponse` |  |
| pgatour | `pgatour.tournament_overview` | `pgatour-tournament-overview` | `GET /pgatour/tournaments/{year}/{slug}/{id}/overview` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentOverviewResponse` |  |
| pgatour | `pgatour.tournament_past_results` | `pgatour-tournament-past-results` | `GET /pgatour/tournaments/{year}/{slug}/{id}/past-results` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentPastResultsResponse` |  |
| pgatour | `pgatour.tournament_tee_times` | `pgatour-tournament-tee-times` | `GET /pgatour/tournaments/{year}/{slug}/{id}/tee-times` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentTeeTimesResponse` |  |
| pgatour | `pgatour.tournament_weather` | `pgatour-tournament-weather` | `GET /pgatour/tournaments/{year}/{slug}/{id}/weather` | `year` (path String required)<br>`slug` (path String required)<br>`id` (path String required) | `ApiKeyAuth` | `PgatourTournamentWeatherResponse` |  |
