import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class PGATourClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cups(params?: OperationParamsMap["pgatour-cups"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cupStandings(params: OperationParamsMap["pgatour-cup-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cupOptions(params: OperationParamsMap["pgatour-cup-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  holeByHole(params: OperationParamsMap["pgatour-hole-by-hole"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboard(params?: OperationParamsMap["pgatour-leaderboard"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  players(params?: OperationParamsMap["pgatour-players"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["pgatour-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerCareer(params: OperationParamsMap["pgatour-player-career"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerResults(params: OperationParamsMap["pgatour-player-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerStats(params: OperationParamsMap["pgatour-player-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priorityRankings(params?: OperationParamsMap["pgatour-priority-rankings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  records(params?: OperationParamsMap["pgatour-records"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recordStat(params: OperationParamsMap["pgatour-record-stat"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  schedule(params?: OperationParamsMap["pgatour-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scheduleSeasons(params?: OperationParamsMap["pgatour-schedule-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scorecard(params: OperationParamsMap["pgatour-scorecard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scorecardStats(params: OperationParamsMap["pgatour-scorecard-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shotDetails(params: OperationParamsMap["pgatour-shot-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  signatureStandings(params?: OperationParamsMap["pgatour-signature-standings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stats(params?: OperationParamsMap["pgatour-stats"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statDetail(params: OperationParamsMap["pgatour-stat-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statOptions(params: OperationParamsMap["pgatour-stat-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentLeaderboard(params: OperationParamsMap["pgatour-tournament-leaderboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentLinks(params?: OperationParamsMap["pgatour-tournament-links"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentBroadcast(params: OperationParamsMap["pgatour-tournament-broadcast"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentCourseStats(params: OperationParamsMap["pgatour-tournament-course-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentField(params: OperationParamsMap["pgatour-tournament-field"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentOverview(params: OperationParamsMap["pgatour-tournament-overview"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentPastResults(params: OperationParamsMap["pgatour-tournament-past-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentTeeTimes(params: OperationParamsMap["pgatour-tournament-tee-times"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentWeather(params: OperationParamsMap["pgatour-tournament-weather"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cups(params?: OperationParamsMap["pgatour-cups"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cupStandings(params: OperationParamsMap["pgatour-cup-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cupOptions(params: OperationParamsMap["pgatour-cup-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  holeByHole(params: OperationParamsMap["pgatour-hole-by-hole"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboard(params?: OperationParamsMap["pgatour-leaderboard"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  players(params?: OperationParamsMap["pgatour-players"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["pgatour-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerCareer(params: OperationParamsMap["pgatour-player-career"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerResults(params: OperationParamsMap["pgatour-player-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerStats(params: OperationParamsMap["pgatour-player-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priorityRankings(params?: OperationParamsMap["pgatour-priority-rankings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  records(params?: OperationParamsMap["pgatour-records"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recordStat(params: OperationParamsMap["pgatour-record-stat"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  schedule(params?: OperationParamsMap["pgatour-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scheduleSeasons(params?: OperationParamsMap["pgatour-schedule-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scorecard(params: OperationParamsMap["pgatour-scorecard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scorecardStats(params: OperationParamsMap["pgatour-scorecard-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shotDetails(params: OperationParamsMap["pgatour-shot-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  signatureStandings(params?: OperationParamsMap["pgatour-signature-standings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stats(params?: OperationParamsMap["pgatour-stats"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statDetail(params: OperationParamsMap["pgatour-stat-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statOptions(params: OperationParamsMap["pgatour-stat-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentLeaderboard(params: OperationParamsMap["pgatour-tournament-leaderboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentLinks(params?: OperationParamsMap["pgatour-tournament-links"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentBroadcast(params: OperationParamsMap["pgatour-tournament-broadcast"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentCourseStats(params: OperationParamsMap["pgatour-tournament-course-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentField(params: OperationParamsMap["pgatour-tournament-field"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentOverview(params: OperationParamsMap["pgatour-tournament-overview"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentPastResults(params: OperationParamsMap["pgatour-tournament-past-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentTeeTimes(params: OperationParamsMap["pgatour-tournament-tee-times"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentWeather(params: OperationParamsMap["pgatour-tournament-weather"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  cups(...args: OperationRequestArgs<"pgatour-cups">): Promise<OperationResponseMap["pgatour-cups"]>;
  cupStandings(...args: OperationRequestArgs<"pgatour-cup-standings">): Promise<OperationResponseMap["pgatour-cup-standings"]>;
  cupOptions(...args: OperationRequestArgs<"pgatour-cup-options">): Promise<OperationResponseMap["pgatour-cup-options"]>;
  holeByHole(...args: OperationRequestArgs<"pgatour-hole-by-hole">): Promise<OperationResponseMap["pgatour-hole-by-hole"]>;
  leaderboard(...args: OperationRequestArgs<"pgatour-leaderboard">): Promise<OperationResponseMap["pgatour-leaderboard"]>;
  players(...args: OperationRequestArgs<"pgatour-players">): Promise<OperationResponseMap["pgatour-players"]>;
  player(...args: OperationRequestArgs<"pgatour-player">): Promise<OperationResponseMap["pgatour-player"]>;
  playerCareer(...args: OperationRequestArgs<"pgatour-player-career">): Promise<OperationResponseMap["pgatour-player-career"]>;
  playerResults(...args: OperationRequestArgs<"pgatour-player-results">): Promise<OperationResponseMap["pgatour-player-results"]>;
  playerStats(...args: OperationRequestArgs<"pgatour-player-stats">): Promise<OperationResponseMap["pgatour-player-stats"]>;
  priorityRankings(...args: OperationRequestArgs<"pgatour-priority-rankings">): Promise<OperationResponseMap["pgatour-priority-rankings"]>;
  records(...args: OperationRequestArgs<"pgatour-records">): Promise<OperationResponseMap["pgatour-records"]>;
  recordStat(...args: OperationRequestArgs<"pgatour-record-stat">): Promise<OperationResponseMap["pgatour-record-stat"]>;
  schedule(...args: OperationRequestArgs<"pgatour-schedule">): Promise<OperationResponseMap["pgatour-schedule"]>;
  scheduleSeasons(...args: OperationRequestArgs<"pgatour-schedule-seasons">): Promise<OperationResponseMap["pgatour-schedule-seasons"]>;
  scorecard(...args: OperationRequestArgs<"pgatour-scorecard">): Promise<OperationResponseMap["pgatour-scorecard"]>;
  scorecardStats(...args: OperationRequestArgs<"pgatour-scorecard-stats">): Promise<OperationResponseMap["pgatour-scorecard-stats"]>;
  shotDetails(...args: OperationRequestArgs<"pgatour-shot-details">): Promise<OperationResponseMap["pgatour-shot-details"]>;
  signatureStandings(...args: OperationRequestArgs<"pgatour-signature-standings">): Promise<OperationResponseMap["pgatour-signature-standings"]>;
  stats(...args: OperationRequestArgs<"pgatour-stats">): Promise<OperationResponseMap["pgatour-stats"]>;
  statDetail(...args: OperationRequestArgs<"pgatour-stat-detail">): Promise<OperationResponseMap["pgatour-stat-detail"]>;
  statOptions(...args: OperationRequestArgs<"pgatour-stat-options">): Promise<OperationResponseMap["pgatour-stat-options"]>;
  tournamentLeaderboard(...args: OperationRequestArgs<"pgatour-tournament-leaderboard">): Promise<OperationResponseMap["pgatour-tournament-leaderboard"]>;
  tournamentLinks(...args: OperationRequestArgs<"pgatour-tournament-links">): Promise<OperationResponseMap["pgatour-tournament-links"]>;
  tournamentBroadcast(...args: OperationRequestArgs<"pgatour-tournament-broadcast">): Promise<OperationResponseMap["pgatour-tournament-broadcast"]>;
  tournamentCourseStats(...args: OperationRequestArgs<"pgatour-tournament-course-stats">): Promise<OperationResponseMap["pgatour-tournament-course-stats"]>;
  tournamentField(...args: OperationRequestArgs<"pgatour-tournament-field">): Promise<OperationResponseMap["pgatour-tournament-field"]>;
  tournamentOverview(...args: OperationRequestArgs<"pgatour-tournament-overview">): Promise<OperationResponseMap["pgatour-tournament-overview"]>;
  tournamentPastResults(...args: OperationRequestArgs<"pgatour-tournament-past-results">): Promise<OperationResponseMap["pgatour-tournament-past-results"]>;
  tournamentTeeTimes(...args: OperationRequestArgs<"pgatour-tournament-tee-times">): Promise<OperationResponseMap["pgatour-tournament-tee-times"]>;
  tournamentWeather(...args: OperationRequestArgs<"pgatour-tournament-weather">): Promise<OperationResponseMap["pgatour-tournament-weather"]>;
}
export { PGATourClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default PGATourClient;
