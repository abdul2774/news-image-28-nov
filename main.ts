// News-image entry for make.fun (news-image-20261128):
// "Sum up 28 November's world news in one image".
// Node 22, standard library only. The program copies the image this
// repository holds (entry.png, drawn from scratch by draw.py) to the
// output directory, then prints a short self-check of the gate limits.
//
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));

// Self-check: the gate takes a whole PNG of at most 1 MiB and 1024x1024 px.
const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 24);
const isPng =
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
console.error(`entry.png: ${bytes} bytes, ${width}x${height} px`);
if (!isPng) console.error('entry.png is not a PNG');
if (bytes > 1048576) console.error('over the 1 MiB gate limit');
if (width > 1024 || height > 1024) console.error('over the 1024x1024 gate limit');
