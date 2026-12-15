# Crawlora PGA TOUR JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `31`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pgatour | `pgatour.cups` | `pgatour-cups` | `GET /pgatour/cups` | none | `ApiKeyAuth` | `PgatourCupsResponse` |  |
| pgatour | `pgatour.cupStandings` | `pgatour-cup-standings` | `GET /pgatour/cups/{cup_id}` | `cup_id` (path string required)<br>`year` (query number)<br>`query_type` (query "THROUGH_EVENT" \| "EVENT_ONLY")<br>`tournament_id` (query string) | `ApiKeyAuth` | `PgatourCupStandingsResponse` |  |
| pgatour | `pgatour.cupOptions` | `pgatour-cup-options` | `GET /pgatour/cups/{cup_id}/options` | `cup_id` (path string required)<br>`year` (query number) | `ApiKeyAuth` | `PgatourCupOptionsResponse` |  |
| pgatour | `pgatour.holeByHole` | `pgatour-hole-by-hole` | `GET /pgatour/hole-by-hole` | `tournament_id` (query string required)<br>`round` (query number) | `ApiKeyAuth` | `PgatourHoleByHoleResponse` |  |
| pgatour | `pgatour.leaderboard` | `pgatour-leaderboard` | `GET /pgatour/leaderboard` | `tour` (query "R" \| "S" \| "H" \| "Y") | `ApiKeyAuth` | `PgatourLeaderboardResponse` |  |
| pgatour | `pgatour.players` | `pgatour-players` | `GET /pgatour/players` | `tour` (query "R" \| "S" \| "H" \| "Y") | `ApiKeyAuth` | `PgatourPlayersResponse` |  |
| pgatour | `pgatour.player` | `pgatour-player` | `GET /pgatour/players/{player_id}` | `player_id` (path string required) | `ApiKeyAuth` | `PgatourPlayerResponse` |  |
| pgatour | `pgatour.playerCareer` | `pgatour-player-career` | `GET /pgatour/players/{player_id}/career` | `player_id` (path string required) | `ApiKeyAuth` | `PgatourPlayerCareerResponse` |  |
| pgatour | `pgatour.playerResults` | `pgatour-player-results` | `GET /pgatour/players/{player_id}/results` | `player_id` (path string required)<br>`type` (query "season" \| "tournament" \| "course" \| "majors" \| "career")<br>`tour` (query string)<br>`season` (query string)<br>`tournament_id` (query string)<br>`course_id` (query string) | `ApiKeyAuth` | `PgatourPlayerResultsResponse` |  |
| pgatour | `pgatour.playerStats` | `pgatour-player-stats` | `GET /pgatour/players/{player_id}/stats` | `player_id` (path string required)<br>`tour` (query string)<br>`season` (query string) | `ApiKeyAuth` | `PgatourPlayerStatsResponse` |  |
| pgatour | `pgatour.priorityRankings` | `pgatour-priority-rankings` | `GET /pgatour/priority-rankings` | `tour` (query "R" \| "S" \| "H" \| "Y")<br>`year` (query number) | `ApiKeyAuth` | `PgatourPriorityRankingsResponse` |  |
| pgatour | `pgatour.records` | `pgatour-records` | `GET /pgatour/records` | none | `ApiKeyAuth` | `PgatourRecordsResponse` |  |
| pgatour | `pgatour.recordStat` | `pgatour-record-stat` | `GET /pgatour/records/{record_id}` | `record_id` (path string required) | `ApiKeyAuth` | `PgatourRecordStatResponse` |  |
| pgatour | `pgatour.schedule` | `pgatour-schedule` | `GET /pgatour/schedule` | `tour` (query "R" \| "S" \| "H" \| "Y")<br>`season` (query number) | `ApiKeyAuth` | `PgatourScheduleResponse` |  |
| pgatour | `pgatour.scheduleSeasons` | `pgatour-schedule-seasons` | `GET /pgatour/schedule/seasons` | `tour` (query "R" \| "S" \| "H" \| "Y") | `ApiKeyAuth` | `PgatourScheduleSeasonsResponse` |  |
| pgatour | `pgatour.scorecard` | `pgatour-scorecard` | `GET /pgatour/scorecard` | `tournament_id` (query string required)<br>`player_id` (query string required) | `ApiKeyAuth` | `PgatourScorecardResponse` |  |
| pgatour | `pgatour.scorecardStats` | `pgatour-scorecard-stats` | `GET /pgatour/scorecard-stats` | `tournament_id` (query string required)<br>`player_id` (query string required) | `ApiKeyAuth` | `PgatourScorecardStatsResponse` |  |
| pgatour | `pgatour.shotDetails` | `pgatour-shot-details` | `GET /pgatour/shot-details` | `tournament_id` (query string required)<br>`player_id` (query string required)<br>`round` (query number required) | `ApiKeyAuth` | `PgatourShotDetailsResponse` |  |
| pgatour | `pgatour.signatureStandings` | `pgatour-signature-standings` | `GET /pgatour/signature-standings` | none | `ApiKeyAuth` | `PgatourSignatureStandingsResponse` |  |
| pgatour | `pgatour.stats` | `pgatour-stats` | `GET /pgatour/stats` | `tour` (query "R" \| "S" \| "H" \| "Y") | `ApiKeyAuth` | `PgatourStatsResponse` |  |
| pgatour | `pgatour.statDetail` | `pgatour-stat-detail` | `GET /pgatour/stats/{stat_id}` | `stat_id` (path string required)<br>`tour` (query "R" \| "S" \| "H" \| "Y")<br>`year` (query number)<br>`query_type` (query "THROUGH_EVENT" \| "EVENT_ONLY")<br>`tournament_id` (query string) | `ApiKeyAuth` | `PgatourStatDetailResponse` |  |
| pgatour | `pgatour.statOptions` | `pgatour-stat-options` | `GET /pgatour/stats/{stat_id}/options` | `stat_id` (path string required)<br>`tour` (query "R" \| "S" \| "H" \| "Y")<br>`year` (query number) | `ApiKeyAuth` | `PgatourStatOptionsResponse` |  |
| pgatour | `pgatour.tournamentLeaderboard` | `pgatour-tournament-leaderboard` | `GET /pgatour/tournament-leaderboard` | `tournament_id` (query string required) | `ApiKeyAuth` | `PgatourTournamentLeaderboardResponse` |  |
| pgatour | `pgatour.tournamentLinks` | `pgatour-tournament-links` | `GET /pgatour/tournament-links` | none | `ApiKeyAuth` | `PgatourTournamentLinksResponse` |  |
| pgatour | `pgatour.tournamentBroadcast` | `pgatour-tournament-broadcast` | `GET /pgatour/tournaments/{year}/{slug}/{id}/broadcast` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentBroadcastResponse` |  |
| pgatour | `pgatour.tournamentCourseStats` | `pgatour-tournament-course-stats` | `GET /pgatour/tournaments/{year}/{slug}/{id}/course-stats` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentCourseStatsResponse` |  |
| pgatour | `pgatour.tournamentField` | `pgatour-tournament-field` | `GET /pgatour/tournaments/{year}/{slug}/{id}/field` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentFieldResponse` |  |
| pgatour | `pgatour.tournamentOverview` | `pgatour-tournament-overview` | `GET /pgatour/tournaments/{year}/{slug}/{id}/overview` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentOverviewResponse` |  |
| pgatour | `pgatour.tournamentPastResults` | `pgatour-tournament-past-results` | `GET /pgatour/tournaments/{year}/{slug}/{id}/past-results` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentPastResultsResponse` |  |
| pgatour | `pgatour.tournamentTeeTimes` | `pgatour-tournament-tee-times` | `GET /pgatour/tournaments/{year}/{slug}/{id}/tee-times` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentTeeTimesResponse` |  |
| pgatour | `pgatour.tournamentWeather` | `pgatour-tournament-weather` | `GET /pgatour/tournaments/{year}/{slug}/{id}/weather` | `year` (path string required)<br>`slug` (path string required)<br>`id` (path string required) | `ApiKeyAuth` | `PgatourTournamentWeatherResponse` |  |
