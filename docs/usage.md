# PGA TOUR API endpoint reference and client usage

This reference lists all 31 public PGA TOUR API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/pgatour`, `crawlora-pgatour`, and `crawlora-pgatour` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PGA TOUR locally; Crawlora is independent from and not endorsed by PGA TOUR or its owners.

The package tracks the public API contract revision `sha256:9a54cd8faaed7e4f42ad836b24d7ed014c35312d053cf848b0bcb1cc0e0829a8` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `pgatour`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `cupOptions` | `cup_options` | `pgatour.cup_options` | `GET /pgatour/cups/{cup_id}/options` | `cup_id` (path, required), `year` (query, optional) | Discover PGA Tour cup year and event selectors |
| `cups` | `cups` | `pgatour.cups` | `GET /pgatour/cups` | — | Discover PGA Tour cup standings |
| `cupStandings` | `cup_standings` | `pgatour.cup_standings` | `GET /pgatour/cups/{cup_id}` | `cup_id` (path, required), `year` (query, optional), `query_type` (query, optional; values: `THROUGH_EVENT`, `EVENT_ONLY`), `tournament_id` (query, optional) | Read PGA Tour cup standings |
| `holeByHole` | `hole_by_hole` | `pgatour.hole_by_hole` | `GET /pgatour/hole-by-hole` | `tournament_id` (query, required), `round` (query, optional) | Read the hole-by-hole scoring table of a PGA TOUR tournament |
| `leaderboard` | `leaderboard` | `pgatour.leaderboard` | `GET /pgatour/leaderboard` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`) | Get the website-default golf leaderboard |
| `player` | `player` | `pgatour.player` | `GET /pgatour/players/{player_id}` | `player_id` (path, required) | Read one PGA TOUR player profile |
| `playerCareer` | `player_career` | `pgatour.player_career` | `GET /pgatour/players/{player_id}/career` | `player_id` (path, required) | Read one PGA TOUR player's career summary |
| `playerResults` | `player_results` | `pgatour.player_results` | `GET /pgatour/players/{player_id}/results` | `player_id` (path, required), `type` (query, optional; values: `season`, `tournament`, `course`, `majors`, `career`), `tour` (query, optional), `season` (query, optional), `tournament_id` (query, optional), `course_id` (query, optional) | Read one PGA TOUR player's results |
| `players` | `players` | `pgatour.players` | `GET /pgatour/players` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`) | Get a professional golf player directory |
| `playerStats` | `player_stats` | `pgatour.player_stats` | `GET /pgatour/players/{player_id}/stats` | `player_id` (path, required), `tour` (query, optional), `season` (query, optional) | Read one PGA TOUR player's season statistics |
| `priorityRankings` | `priority_rankings` | `pgatour.priority_rankings` | `GET /pgatour/priority-rankings` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`), `year` (query, optional) | Read the PGA TOUR priority rankings |
| `records` | `records` | `pgatour.records` | `GET /pgatour/records` | — | List the PGA TOUR all-time record categories |
| `recordStat` | `record_stat` | `pgatour.record_stat` | `GET /pgatour/records/{record_id}` | `record_id` (path, required) | Read one PGA TOUR all-time record table |
| `schedule` | `schedule` | `pgatour.schedule` | `GET /pgatour/schedule` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`), `season` (query, optional) | Get the website-default golf schedule |
| `scheduleSeasons` | `schedule_seasons` | `pgatour.schedule_seasons` | `GET /pgatour/schedule/seasons` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`) | Discover PGA tour-specific schedule seasons |
| `scorecard` | `scorecard` | `pgatour.scorecard` | `GET /pgatour/scorecard` | `tournament_id` (query, required), `player_id` (query, required) | Read one PGA TOUR player's tournament scorecard |
| `scorecardStats` | `scorecard_stats` | `pgatour.scorecard_stats` | `GET /pgatour/scorecard-stats` | `tournament_id` (query, required), `player_id` (query, required) | Read one PGA TOUR player's scorecard statistics |
| `shotDetails` | `shot_details` | `pgatour.shot_details` | `GET /pgatour/shot-details` | `tournament_id` (query, required), `player_id` (query, required), `round` (query, required) | Read one PGA TOUR player's shot details for a round |
| `signatureStandings` | `signature_standings` | `pgatour.signature_standings` | `GET /pgatour/signature-standings` | — | Read the PGA TOUR signature-event standings |
| `statDetail` | `stat_detail` | `pgatour.stat_detail` | `GET /pgatour/stats/{stat_id}` | `stat_id` (path, required), `tour` (query, optional; values: `R`, `S`, `H`, `Y`), `year` (query, optional), `query_type` (query, optional; values: `THROUGH_EVENT`, `EVENT_ONLY`), `tournament_id` (query, optional) | Read a PGA Tour statistics table |
| `statOptions` | `stat_options` | `pgatour.stat_options` | `GET /pgatour/stats/{stat_id}/options` | `stat_id` (path, required), `tour` (query, optional; values: `R`, `S`, `H`, `Y`), `year` (query, optional) | Discover PGA Tour statistics selectors |
| `stats` | `stats` | `pgatour.stats` | `GET /pgatour/stats` | `tour` (query, optional; values: `R`, `S`, `H`, `Y`) | Get the golf statistics overview |
| `tournamentBroadcast` | `tournament_broadcast` | `pgatour.tournament_broadcast` | `GET /pgatour/tournaments/{year}/{slug}/{id}/broadcast` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA tournament broadcast coverage |
| `tournamentCourseStats` | `tournament_course_stats` | `pgatour.tournament_course_stats` | `GET /pgatour/tournaments/{year}/{slug}/{id}/course-stats` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA Tour tournament course statistics |
| `tournamentField` | `tournament_field` | `pgatour.tournament_field` | `GET /pgatour/tournaments/{year}/{slug}/{id}/field` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA Tour tournament field and alternates |
| `tournamentLeaderboard` | `tournament_leaderboard` | `pgatour.tournament_leaderboard` | `GET /pgatour/tournament-leaderboard` | `tournament_id` (query, required) | Read the leaderboard of any PGA TOUR tournament |
| `tournamentLinks` | `tournament_links` | `pgatour.tournament_links` | `GET /pgatour/tournament-links` | — | Discover PGA tournament URL contexts |
| `tournamentOverview` | `tournament_overview` | `pgatour.tournament_overview` | `GET /pgatour/tournaments/{year}/{slug}/{id}/overview` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA Tour tournament overview |
| `tournamentPastResults` | `tournament_past_results` | `pgatour.tournament_past_results` | `GET /pgatour/tournaments/{year}/{slug}/{id}/past-results` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA Tour tournament past results |
| `tournamentTeeTimes` | `tournament_tee_times` | `pgatour.tournament_tee_times` | `GET /pgatour/tournaments/{year}/{slug}/{id}/tee-times` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA Tour tournament tee times |
| `tournamentWeather` | `tournament_weather` | `pgatour.tournament_weather` | `GET /pgatour/tournaments/{year}/{slug}/{id}/weather` | `year` (path, required), `slug` (path, required), `id` (path, required) | Get PGA tournament weather forecast |

## Client forms

- JavaScript: import `PGATourClient` (also exported as `Client`) from `@crawlora-org/pgatour`; use `new PGATourClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PGATourClient` (also exported as `Client`) from `crawlora_pgatour`; use `with PGATourClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPGATourClient`, used with `async with` and `await`.
- Rust: add `crawlora-pgatour` with Cargo; import `Client` and the generated operation parameter struct, then call `client.pgatour.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
