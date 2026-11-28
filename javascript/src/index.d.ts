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

export class DraftKingsClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  casinoDirectory(params?: OperationParamsMap["draftkings-casino-directory"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  casinoSlotsGuide(params?: OperationParamsMap["draftkings-casino-slots-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  casinoSlotsCategories(params?: OperationParamsMap["draftkings-casino-slots-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  casinoCleopatraGuide(params?: OperationParamsMap["draftkings-casino-cleopatra-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  casinoWheelOfFortuneGuide(params?: OperationParamsMap["draftkings-casino-wheel-of-fortune-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dfsGlossary(params?: OperationParamsMap["draftkings-dfs-glossary"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dfsGuide(params?: OperationParamsMap["draftkings-dfs-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dfsNflBestBallFeaturedContests(params?: OperationParamsMap["draftkings-dfs-nfl-best-ball-featured-contests"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dfsRulesAndScoring(params?: OperationParamsMap["draftkings-dfs-rules-and-scoring"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dfsSports(params?: OperationParamsMap["draftkings-dfs-sports"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pick6Rules(params?: OperationParamsMap["draftkings-pick6-rules"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pick6RulePage(params: OperationParamsMap["draftkings-pick6-rule-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pick6Sports(params?: OperationParamsMap["draftkings-pick6-sports"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  predictionsAvailability(params?: OperationParamsMap["draftkings-predictions-availability"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  predictionsCategories(params?: OperationParamsMap["draftkings-predictions-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  predictionsRules(params?: OperationParamsMap["draftkings-predictions-rules"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  racingRaceInfo(params: OperationParamsMap["draftkings-racing-race-info"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  racingSchedule(params?: OperationParamsMap["draftkings-racing-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  racingTracks(params?: OperationParamsMap["draftkings-racing-tracks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["draftkings-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventContext(params: OperationParamsMap["draftkings-event-context"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventMarkets(params: OperationParamsMap["draftkings-event-markets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  featuredLeagues(params?: OperationParamsMap["draftkings-featured-leagues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  futures(params: OperationParamsMap["draftkings-futures"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagueEvents(params: OperationParamsMap["draftkings-league-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagues(params?: OperationParamsMap["draftkings-leagues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  live(params?: OperationParamsMap["draftkings-live"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  odds(params: OperationParamsMap["draftkings-odds"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  quickLinks(params?: OperationParamsMap["draftkings-quick-links"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["draftkings-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params: OperationParamsMap["draftkings-teams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  casinoDirectory(params?: OperationParamsMap["draftkings-casino-directory"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  casinoSlotsGuide(params?: OperationParamsMap["draftkings-casino-slots-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  casinoSlotsCategories(params?: OperationParamsMap["draftkings-casino-slots-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  casinoCleopatraGuide(params?: OperationParamsMap["draftkings-casino-cleopatra-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  casinoWheelOfFortuneGuide(params?: OperationParamsMap["draftkings-casino-wheel-of-fortune-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dfsGlossary(params?: OperationParamsMap["draftkings-dfs-glossary"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dfsGuide(params?: OperationParamsMap["draftkings-dfs-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dfsNflBestBallFeaturedContests(params?: OperationParamsMap["draftkings-dfs-nfl-best-ball-featured-contests"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dfsRulesAndScoring(params?: OperationParamsMap["draftkings-dfs-rules-and-scoring"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dfsSports(params?: OperationParamsMap["draftkings-dfs-sports"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pick6Rules(params?: OperationParamsMap["draftkings-pick6-rules"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pick6RulePage(params: OperationParamsMap["draftkings-pick6-rule-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pick6Sports(params?: OperationParamsMap["draftkings-pick6-sports"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  predictionsAvailability(params?: OperationParamsMap["draftkings-predictions-availability"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  predictionsCategories(params?: OperationParamsMap["draftkings-predictions-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  predictionsRules(params?: OperationParamsMap["draftkings-predictions-rules"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  racingRaceInfo(params: OperationParamsMap["draftkings-racing-race-info"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  racingSchedule(params?: OperationParamsMap["draftkings-racing-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  racingTracks(params?: OperationParamsMap["draftkings-racing-tracks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["draftkings-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventContext(params: OperationParamsMap["draftkings-event-context"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventMarkets(params: OperationParamsMap["draftkings-event-markets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  featuredLeagues(params?: OperationParamsMap["draftkings-featured-leagues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  futures(params: OperationParamsMap["draftkings-futures"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagueEvents(params: OperationParamsMap["draftkings-league-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagues(params?: OperationParamsMap["draftkings-leagues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  live(params?: OperationParamsMap["draftkings-live"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  odds(params: OperationParamsMap["draftkings-odds"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  quickLinks(params?: OperationParamsMap["draftkings-quick-links"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["draftkings-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params: OperationParamsMap["draftkings-teams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  casinoDirectory(...args: OperationRequestArgs<"draftkings-casino-directory">): Promise<OperationResponseMap["draftkings-casino-directory"]>;
  casinoSlotsGuide(...args: OperationRequestArgs<"draftkings-casino-slots-guide">): Promise<OperationResponseMap["draftkings-casino-slots-guide"]>;
  casinoSlotsCategories(...args: OperationRequestArgs<"draftkings-casino-slots-categories">): Promise<OperationResponseMap["draftkings-casino-slots-categories"]>;
  casinoCleopatraGuide(...args: OperationRequestArgs<"draftkings-casino-cleopatra-guide">): Promise<OperationResponseMap["draftkings-casino-cleopatra-guide"]>;
  casinoWheelOfFortuneGuide(...args: OperationRequestArgs<"draftkings-casino-wheel-of-fortune-guide">): Promise<OperationResponseMap["draftkings-casino-wheel-of-fortune-guide"]>;
  dfsGlossary(...args: OperationRequestArgs<"draftkings-dfs-glossary">): Promise<OperationResponseMap["draftkings-dfs-glossary"]>;
  dfsGuide(...args: OperationRequestArgs<"draftkings-dfs-guide">): Promise<OperationResponseMap["draftkings-dfs-guide"]>;
  dfsNflBestBallFeaturedContests(...args: OperationRequestArgs<"draftkings-dfs-nfl-best-ball-featured-contests">): Promise<OperationResponseMap["draftkings-dfs-nfl-best-ball-featured-contests"]>;
  dfsRulesAndScoring(...args: OperationRequestArgs<"draftkings-dfs-rules-and-scoring">): Promise<OperationResponseMap["draftkings-dfs-rules-and-scoring"]>;
  dfsSports(...args: OperationRequestArgs<"draftkings-dfs-sports">): Promise<OperationResponseMap["draftkings-dfs-sports"]>;
  pick6Rules(...args: OperationRequestArgs<"draftkings-pick6-rules">): Promise<OperationResponseMap["draftkings-pick6-rules"]>;
  pick6RulePage(...args: OperationRequestArgs<"draftkings-pick6-rule-page">): Promise<OperationResponseMap["draftkings-pick6-rule-page"]>;
  pick6Sports(...args: OperationRequestArgs<"draftkings-pick6-sports">): Promise<OperationResponseMap["draftkings-pick6-sports"]>;
  predictionsAvailability(...args: OperationRequestArgs<"draftkings-predictions-availability">): Promise<OperationResponseMap["draftkings-predictions-availability"]>;
  predictionsCategories(...args: OperationRequestArgs<"draftkings-predictions-categories">): Promise<OperationResponseMap["draftkings-predictions-categories"]>;
  predictionsRules(...args: OperationRequestArgs<"draftkings-predictions-rules">): Promise<OperationResponseMap["draftkings-predictions-rules"]>;
  racingRaceInfo(...args: OperationRequestArgs<"draftkings-racing-race-info">): Promise<OperationResponseMap["draftkings-racing-race-info"]>;
  racingSchedule(...args: OperationRequestArgs<"draftkings-racing-schedule">): Promise<OperationResponseMap["draftkings-racing-schedule"]>;
  racingTracks(...args: OperationRequestArgs<"draftkings-racing-tracks">): Promise<OperationResponseMap["draftkings-racing-tracks"]>;
  event(...args: OperationRequestArgs<"draftkings-event">): Promise<OperationResponseMap["draftkings-event"]>;
  eventContext(...args: OperationRequestArgs<"draftkings-event-context">): Promise<OperationResponseMap["draftkings-event-context"]>;
  eventMarkets(...args: OperationRequestArgs<"draftkings-event-markets">): Promise<OperationResponseMap["draftkings-event-markets"]>;
  featuredLeagues(...args: OperationRequestArgs<"draftkings-featured-leagues">): Promise<OperationResponseMap["draftkings-featured-leagues"]>;
  futures(...args: OperationRequestArgs<"draftkings-futures">): Promise<OperationResponseMap["draftkings-futures"]>;
  leagueEvents(...args: OperationRequestArgs<"draftkings-league-events">): Promise<OperationResponseMap["draftkings-league-events"]>;
  leagues(...args: OperationRequestArgs<"draftkings-leagues">): Promise<OperationResponseMap["draftkings-leagues"]>;
  live(...args: OperationRequestArgs<"draftkings-live">): Promise<OperationResponseMap["draftkings-live"]>;
  odds(...args: OperationRequestArgs<"draftkings-odds">): Promise<OperationResponseMap["draftkings-odds"]>;
  quickLinks(...args: OperationRequestArgs<"draftkings-quick-links">): Promise<OperationResponseMap["draftkings-quick-links"]>;
  team(...args: OperationRequestArgs<"draftkings-team">): Promise<OperationResponseMap["draftkings-team"]>;
  teams(...args: OperationRequestArgs<"draftkings-teams">): Promise<OperationResponseMap["draftkings-teams"]>;
}
export { DraftKingsClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default DraftKingsClient;
