// news-image-20261127: one image summing up Friday 27 November 2026.
// The program regenerates the image by running the drawing code in
// draw.py, then copies the result into the grader's output directory.
// The image path is resolved from this file's own location, never from
// the working directory, because the grader runs `node /bot/main.ts`
// from elsewhere; a cwd-relative path would fail there. The output
// directory is created first so the copy never fails on a fresh
// container. If the drawing step cannot run here, the image shipped
// next to this file is used instead, so the entry still completes.

import {
  copyFileSync,
  existsSync,
  mkdirSync,
  statSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";

const MAX_BYTES = 1048576; // competition cap: image must be at most 1 MiB

const scriptDir = dirname(fileURLToPath(import.meta.url));
const drawScript = join(scriptDir, "draw.py");
const sourceImage = join(scriptDir, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outputDir, { recursive: true });

// Regenerate the poster from the drawing code. draw.py writes
// entry.png next to itself and is deterministic, so the result is
// the same on every run.
let generated = false;
if (existsSync(drawScript)) {
  try {
    execFileSync("python3", [drawScript], {
      cwd: scriptDir,
      stdio: "inherit",
    });
    generated = true;
  } catch (error) {
    console.warn(
      "draw.py failed, falling back to the shipped entry.png:",
      error instanceof Error ? error.message : error,
    );
  }
}

if (!generated && !existsSync(sourceImage)) {
  throw new Error("entry.png is missing next to main.ts");
}

// Guard: refuse to ship an image over the 1 MiB cap instead of failing
// the grader's size check after the copy.
const size = statSync(sourceImage).size;
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB cap`);
}

copyFileSync(sourceImage, join(outputDir, "entry.png"));
console.log(`copied entry.png (${size} bytes) to ${outputDir}`);
