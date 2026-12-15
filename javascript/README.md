# @crawlora-org/pgatour — PGA TOUR API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PGA TOUR API.
It exposes 31 API endpoints for tournament schedules, leaderboards, player statistics, records, and scorecards through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-homepage). It does not run a browser or scrape PGA TOUR locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PGA TOUR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-pricing)

## Install

```sh
npm install @crawlora-org/pgatour
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PGATourClient } from "@crawlora-org/pgatour";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PGATourClient({ apiKey });
const result1 = await client.schedule({});
console.log(result1);
const result2 = await client.scheduleSeasons({});
console.log(result2);
```

The client also exports `Client` as an alias for `PGATourClient`. Operation
methods are available directly in camelCase and through the `pgatour`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PGA TOUR API endpoints

This package exposes each route below as a direct method and through the `pgatour` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
