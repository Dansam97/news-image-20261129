// news-image-20261129 — entry program (Node 22, standard library only).
//
// The artwork lives in entry.png beside this file. It was drawn locally by
// draw.py (Pillow), which the grader cannot run, so this program simply
// validates the shipped PNG against the competition's gate limits and
// copies it to the output directory, byte for byte.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_SIDE = 1024;

const source = new URL("./entry.png", import.meta.url);
const bytes = readFileSync(source);

const problems: string[] = [];

// PNG files start with this fixed 8-byte signature.
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_MAGIC.every((b, i) => bytes[i] === b);
if (!isPng) {
  problems.push("not a PNG file (bad magic bytes)");
} else {
  // The IHDR chunk stores width and height as big-endian uint32s at
  // offsets 16 and 20 in the file.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`${width}x${height} exceeds ${MAX_SIDE}x${MAX_SIDE}`);
  }
}
if (bytes.length > MAX_BYTES) {
  problems.push(`${bytes.length} bytes exceeds the ${MAX_BYTES}-byte limit`);
}

// Fail loudly rather than hand the gate an image it would mark invalid.
if (problems.length > 0) {
  for (const p of problems) console.error(`entry.png: ${p}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.error(`entry.png: copied ${bytes.length} bytes to ${outDir}`);
