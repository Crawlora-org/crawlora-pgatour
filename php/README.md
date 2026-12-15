# Crawlora PGA TOUR API client for PHP (`crawlora/pgatour`)

This PHP package calls Crawlora's hosted PGA TOUR API at `https://api.crawlora.net/api/v1`. It exposes 31 endpoints covering tournament schedules, leaderboards, player statistics, records, and scorecards. It does not call or scrape PGA TOUR directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-pricing)

## Install

```sh
composer require crawlora/pgatour
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Pgatour\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("pgatour-schedule", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 31 API operations.

## Supported PGA TOUR API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-pgatour). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/docs/usage.md).
