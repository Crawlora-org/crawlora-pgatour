# PGA TOUR clients for Crawlora

Official Crawlora client packages for the hosted PGA TOUR API. Access 31 API endpoints covering tournament schedules, leaderboards, player statistics, records, and scorecards from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape PGA TOUR locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by PGA TOUR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/pgatour`](javascript/README.md)
- Python: [`crawlora-pgatour`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-pgatour`](go.mod)
- Ruby: [`crawlora-pgatour`](ruby/README.md)
- Java: [`net.crawlora:crawlora-pgatour:0.1.0`](java/README.md)
- PHP: [`crawlora/pgatour`](php/README.md)
- Rust: [`crawlora-pgatour`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 31 selected public PGA TOUR API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pgatour/cups` | `pgatour-cups` | Discover PGA Tour cup standings |
| `GET` | `/pgatour/cups/{cup_id}` | `pgatour-cup-standings` | Read PGA Tour cup standings |
| `GET` | `/pgatour/cups/{cup_id}/options` | `pgatour-cup-options` | Discover PGA Tour cup year and event selectors |
| `GET` | `/pgatour/hole-by-hole` | `pgatour-hole-by-hole` | Read the hole-by-hole scoring table of a PGA TOUR tournament |
| `GET` | `/pgatour/leaderboard` | `pgatour-leaderboard` | Get the website-default golf leaderboard |
| `GET` | `/pgatour/players` | `pgatour-players` | Get a professional golf player directory |
| `GET` | `/pgatour/players/{player_id}` | `pgatour-player` | Read one PGA TOUR player profile |
| `GET` | `/pgatour/players/{player_id}/career` | `pgatour-player-career` | Read one PGA TOUR player's career summary |
| `GET` | `/pgatour/players/{player_id}/results` | `pgatour-player-results` | Read one PGA TOUR player's results |
| `GET` | `/pgatour/players/{player_id}/stats` | `pgatour-player-stats` | Read one PGA TOUR player's season statistics |
| `GET` | `/pgatour/priority-rankings` | `pgatour-priority-rankings` | Read the PGA TOUR priority rankings |
| `GET` | `/pgatour/records` | `pgatour-records` | List the PGA TOUR all-time record categories |
| `GET` | `/pgatour/records/{record_id}` | `pgatour-record-stat` | Read one PGA TOUR all-time record table |
| `GET` | `/pgatour/schedule` | `pgatour-schedule` | Get the website-default golf schedule |
| `GET` | `/pgatour/schedule/seasons` | `pgatour-schedule-seasons` | Discover PGA tour-specific schedule seasons |
| `GET` | `/pgatour/scorecard` | `pgatour-scorecard` | Read one PGA TOUR player's tournament scorecard |
| `GET` | `/pgatour/scorecard-stats` | `pgatour-scorecard-stats` | Read one PGA TOUR player's scorecard statistics |
| `GET` | `/pgatour/shot-details` | `pgatour-shot-details` | Read one PGA TOUR player's shot details for a round |
| `GET` | `/pgatour/signature-standings` | `pgatour-signature-standings` | Read the PGA TOUR signature-event standings |
| `GET` | `/pgatour/stats` | `pgatour-stats` | Get the golf statistics overview |
| `GET` | `/pgatour/stats/{stat_id}` | `pgatour-stat-detail` | Read a PGA Tour statistics table |
| `GET` | `/pgatour/stats/{stat_id}/options` | `pgatour-stat-options` | Discover PGA Tour statistics selectors |
| `GET` | `/pgatour/tournament-leaderboard` | `pgatour-tournament-leaderboard` | Read the leaderboard of any PGA TOUR tournament |
| `GET` | `/pgatour/tournament-links` | `pgatour-tournament-links` | Discover PGA tournament URL contexts |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/broadcast` | `pgatour-tournament-broadcast` | Get PGA tournament broadcast coverage |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/course-stats` | `pgatour-tournament-course-stats` | Get PGA Tour tournament course statistics |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/field` | `pgatour-tournament-field` | Get PGA Tour tournament field and alternates |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/overview` | `pgatour-tournament-overview` | Get PGA Tour tournament overview |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/past-results` | `pgatour-tournament-past-results` | Get PGA Tour tournament past results |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/tee-times` | `pgatour-tournament-tee-times` | Get PGA Tour tournament tee times |
| `GET` | `/pgatour/tournaments/{year}/{slug}/{id}/weather` | `pgatour-tournament-weather` | Get PGA tournament weather forecast |

## License

MIT. See [LICENSE](LICENSE).
