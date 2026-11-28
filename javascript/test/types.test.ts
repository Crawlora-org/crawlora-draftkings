import { DraftKingsClient } from "../src/index.js";

const client = new DraftKingsClient({ apiKey: "test-key" });
void client.pick6RulePage({"slug": "nfl"});
void client.request("draftkings-pick6-rule-page", {"slug": "nfl"});
const streamResponse: Promise<Response> = client.request("draftkings-pick6-rule-page", {"slug": "nfl"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("draftkings-pick6-rule-page", {"slug": "nfl"}, { responseType: "stream" });
const directStream: Promise<Response> = client.pick6RulePage({"slug": "nfl"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("draftkings-pick6-rule-page", {"slug": "nfl"}, { responseType: "text" });
const rawText: Promise<string> = client.request("draftkings-pick6-rule-page", {"slug": "nfl"}, { responseType: "text" });
void rawText;


void client.casinoDirectory();
void client.request("draftkings-casino-directory");
// @ts-expect-error The selected operation requires its documented params.
void client.pick6RulePage();
