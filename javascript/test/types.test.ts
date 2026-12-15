import { PGATourClient } from "../src/index.js";

const client = new PGATourClient({ apiKey: "test-key" });
void client.cupStandings({"cup_id": "sample"});
void client.request("pgatour-cup-standings", {"cup_id": "sample"});
const streamResponse: Promise<Response> = client.request("pgatour-cup-standings", {"cup_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("pgatour-cup-standings", {"cup_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.cupStandings({"cup_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("pgatour-cup-standings", {"cup_id": "sample", "year": 1, "query_type": "THROUGH_EVENT", "tournament_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("pgatour-cup-standings", {"cup_id": "sample"}, { responseType: "text" });
void rawText;


void client.cups();
void client.request("pgatour-cups");
// @ts-expect-error The selected operation requires its documented params.
void client.cupStandings();
