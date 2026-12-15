import { PGATourClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PGATourClient({ apiKey });

  const schedule = await client.schedule({  });
  console.log("schedule", schedule);
  const scheduleSeasons = await client.scheduleSeasons({  });
  console.log("scheduleSeasons", scheduleSeasons);
