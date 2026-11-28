import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class DraftKingsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-draftkings-js/0.1.0" });
    this["casinoDirectory"] = (...args) => this.request("draftkings-casino-directory", ...args);
    this["casinoSlotsGuide"] = (...args) => this.request("draftkings-casino-slots-guide", ...args);
    this["casinoSlotsCategories"] = (...args) => this.request("draftkings-casino-slots-categories", ...args);
    this["casinoCleopatraGuide"] = (...args) => this.request("draftkings-casino-cleopatra-guide", ...args);
    this["casinoWheelOfFortuneGuide"] = (...args) => this.request("draftkings-casino-wheel-of-fortune-guide", ...args);
    this["dfsGlossary"] = (...args) => this.request("draftkings-dfs-glossary", ...args);
    this["dfsGuide"] = (...args) => this.request("draftkings-dfs-guide", ...args);
    this["dfsNflBestBallFeaturedContests"] = (...args) => this.request("draftkings-dfs-nfl-best-ball-featured-contests", ...args);
    this["dfsRulesAndScoring"] = (...args) => this.request("draftkings-dfs-rules-and-scoring", ...args);
    this["dfsSports"] = (...args) => this.request("draftkings-dfs-sports", ...args);
    this["pick6Rules"] = (...args) => this.request("draftkings-pick6-rules", ...args);
    this["pick6RulePage"] = (...args) => this.request("draftkings-pick6-rule-page", ...args);
    this["pick6Sports"] = (...args) => this.request("draftkings-pick6-sports", ...args);
    this["predictionsAvailability"] = (...args) => this.request("draftkings-predictions-availability", ...args);
    this["predictionsCategories"] = (...args) => this.request("draftkings-predictions-categories", ...args);
    this["predictionsRules"] = (...args) => this.request("draftkings-predictions-rules", ...args);
    this["racingRaceInfo"] = (...args) => this.request("draftkings-racing-race-info", ...args);
    this["racingSchedule"] = (...args) => this.request("draftkings-racing-schedule", ...args);
    this["racingTracks"] = (...args) => this.request("draftkings-racing-tracks", ...args);
    this["event"] = (...args) => this.request("draftkings-event", ...args);
    this["eventContext"] = (...args) => this.request("draftkings-event-context", ...args);
    this["eventMarkets"] = (...args) => this.request("draftkings-event-markets", ...args);
    this["featuredLeagues"] = (...args) => this.request("draftkings-featured-leagues", ...args);
    this["futures"] = (...args) => this.request("draftkings-futures", ...args);
    this["leagueEvents"] = (...args) => this.request("draftkings-league-events", ...args);
    this["leagues"] = (...args) => this.request("draftkings-leagues", ...args);
    this["live"] = (...args) => this.request("draftkings-live", ...args);
    this["odds"] = (...args) => this.request("draftkings-odds", ...args);
    this["quickLinks"] = (...args) => this.request("draftkings-quick-links", ...args);
    this["team"] = (...args) => this.request("draftkings-team", ...args);
    this["teams"] = (...args) => this.request("draftkings-teams", ...args);
  }
}

export { DraftKingsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default DraftKingsClient;
