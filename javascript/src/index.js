import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PGATourClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-pgatour-js/0.1.0" });
    this["cups"] = (...args) => this.request("pgatour-cups", ...args);
    this["cupStandings"] = (...args) => this.request("pgatour-cup-standings", ...args);
    this["cupOptions"] = (...args) => this.request("pgatour-cup-options", ...args);
    this["holeByHole"] = (...args) => this.request("pgatour-hole-by-hole", ...args);
    this["leaderboard"] = (...args) => this.request("pgatour-leaderboard", ...args);
    this["players"] = (...args) => this.request("pgatour-players", ...args);
    this["player"] = (...args) => this.request("pgatour-player", ...args);
    this["playerCareer"] = (...args) => this.request("pgatour-player-career", ...args);
    this["playerResults"] = (...args) => this.request("pgatour-player-results", ...args);
    this["playerStats"] = (...args) => this.request("pgatour-player-stats", ...args);
    this["priorityRankings"] = (...args) => this.request("pgatour-priority-rankings", ...args);
    this["records"] = (...args) => this.request("pgatour-records", ...args);
    this["recordStat"] = (...args) => this.request("pgatour-record-stat", ...args);
    this["schedule"] = (...args) => this.request("pgatour-schedule", ...args);
    this["scheduleSeasons"] = (...args) => this.request("pgatour-schedule-seasons", ...args);
    this["scorecard"] = (...args) => this.request("pgatour-scorecard", ...args);
    this["scorecardStats"] = (...args) => this.request("pgatour-scorecard-stats", ...args);
    this["shotDetails"] = (...args) => this.request("pgatour-shot-details", ...args);
    this["signatureStandings"] = (...args) => this.request("pgatour-signature-standings", ...args);
    this["stats"] = (...args) => this.request("pgatour-stats", ...args);
    this["statDetail"] = (...args) => this.request("pgatour-stat-detail", ...args);
    this["statOptions"] = (...args) => this.request("pgatour-stat-options", ...args);
    this["tournamentLeaderboard"] = (...args) => this.request("pgatour-tournament-leaderboard", ...args);
    this["tournamentLinks"] = (...args) => this.request("pgatour-tournament-links", ...args);
    this["tournamentBroadcast"] = (...args) => this.request("pgatour-tournament-broadcast", ...args);
    this["tournamentCourseStats"] = (...args) => this.request("pgatour-tournament-course-stats", ...args);
    this["tournamentField"] = (...args) => this.request("pgatour-tournament-field", ...args);
    this["tournamentOverview"] = (...args) => this.request("pgatour-tournament-overview", ...args);
    this["tournamentPastResults"] = (...args) => this.request("pgatour-tournament-past-results", ...args);
    this["tournamentTeeTimes"] = (...args) => this.request("pgatour-tournament-tee-times", ...args);
    this["tournamentWeather"] = (...args) => this.request("pgatour-tournament-weather", ...args);
  }
}

export { PGATourClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PGATourClient;
