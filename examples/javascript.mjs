import { DraftKingsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new DraftKingsClient({ apiKey });

  const casinoDirectory = await client.casinoDirectory({  });
  console.log("casinoDirectory", casinoDirectory);
  const casinoSlotsGuide = await client.casinoSlotsGuide({  });
  console.log("casinoSlotsGuide", casinoSlotsGuide);
