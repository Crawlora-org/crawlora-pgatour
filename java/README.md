# Crawlora PGA TOUR API client for Java

The official Java client for Crawlora's hosted PGA TOUR API. It exposes 31 endpoints covering tournament schedules, leaderboards, player statistics, records, and scorecards. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-pgatour</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-console) to get an API key.

```java
import net.crawlora.pgatour.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.schedule(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported PGA TOUR API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pgatour/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-pgatour)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-java-api-docs)
