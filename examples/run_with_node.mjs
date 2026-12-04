// npm install apify-client
// APIFY_TOKEN=... node run_with_node.mjs
import { ApifyClient } from 'apify-client';
import { readFile } from 'node:fs/promises';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = JSON.parse(await readFile(new URL('./input-ai-companies-jobs.json', import.meta.url), 'utf8'));

const run = await client.actor('webdoc/company-hiring-signals').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

const jobs = items.filter((i) => i.type === 'job');
console.log(`${jobs.length} jobs`);
for (const j of jobs.slice(0, 20)) console.log(`${j.company} | ${j.title} | ${j.location ?? ''}`);
