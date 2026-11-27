// Spotlight @crisxai5: AI & Crypto Expert on X — make.fun entry (Node 22, stdlib only).
//
// The entry is the X post itself: an original spotlight card introducing @crisxai5
// (https://x.com/crisxai5) as a must-follow AI & crypto expert, posted publicly from
// @InstingF13559 with the post text carrying @crisxai5 and this account's make.fun
// play code. The house reads the post's likes + reposts + quotes after the deadline;
// score = likes + reposts + quotes, top 10 share $2.
//
// This program copies POST.json from the repository root to /output/POST.json, where
// the gate reads it. That is all the program has to do. Nothing it writes about the
// post is scored.
//
// POST.json currently holds a placeholder address. Before submit, Iqbal posts the
// spotlight card from @InstingF13559 and the real post URL replaces it here.
// The post text must carry @crisxai5, https://x.com/crisxai5, hashtags and the
// account's make.fun play code (makefun-frost-tulip-wasp).
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR stand in
// for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, 'POST.json'), join(OUTPUT_DIR, 'POST.json'));
} catch (err) {
  console.error(`POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
