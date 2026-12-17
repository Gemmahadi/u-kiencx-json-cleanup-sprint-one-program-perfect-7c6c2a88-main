"""JSON Cleanup Sprint entry.

The judged text is a Node.js 22 program. It reads a JSON array from
stdin, keeps the first record for each id, sorts survivors by numeric
id (negatives and large safe integers included), preserves every
field, and writes only the resulting JSON array to stdout.
"""
import os
import pathlib

CODE = """'use strict';
// First record per id wins; later duplicates are dropped untouched.
const chunks = [];
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => chunks.push(chunk));
process.stdin.on('end', () => {
  const records = JSON.parse(chunks.join(''));
  // One pass, one Map lookup per record: O(n) before the sort.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  // Numeric comparison: -10 sorts before -2, and 9 before 10.
  const cleaned = [...firstById.values()]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(cleaned));
});
"""


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CODE, encoding="utf-8")


if __name__ == "__main__":
    main()
