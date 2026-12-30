// Balanced brackets checker for the make.fun bounty.
//
// Each input line gets one verdict: lowercase `true` when every bracket
// opened on that line is closed later on the same line in reverse order,
// otherwise `false`. Only `()[]{}` count; every other character is
// ignored, so the empty line is balanced.
//
// I/O modes (the brief names a text file of lines, not a channel):
//   * `node main.js input.txt [output.txt]` -- file argument(s)
//   * files in `/input` -> matching files in `/output` (`.in` -> `.out`)
//   * otherwise standard input -> standard output
//
// Lines are split on LF only. A trailing LF ends the last line instead of
// starting a new one, and empty input produces no output. Brackets are
// ASCII and never occur inside a multi-byte UTF-8 sequence, so scanning
// raw bytes is exact for UTF-8 text.

const fs = require("node:fs");
const path = require("node:path");

function solve(data) {
  if (data.length === 0) return Buffer.alloc(0);
  const verdicts = [];
  const stack = new Uint8Array(data.length);
  let top = 0;
  let ok = true;
  for (let i = 0; i < data.length; i++) {
    const byte = data[i];
    if (byte === 10) {
      // LF: verdict for the line that just ended
      verdicts.push(ok && top === 0 ? "true" : "false");
      top = 0;
      ok = true;
    } else if (!ok) {
      continue; // line already failed; skip to its LF
    } else if (byte === 40 || byte === 91 || byte === 123) {
      stack[top++] = byte; // ( [ {
    } else if (byte === 41 || byte === 93 || byte === 125) {
      // ) ] } must match the opener on top: ( [ { are 2 less than ) ] }
      // for [] and {}, and 1 less for ().
      const opener = byte === 41 ? 40 : byte - 2;
      if (top > 0 && stack[top - 1] === opener) top--;
      else ok = false;
    }
    // every other byte is ignored
  }
  if (data[data.length - 1] !== 10) {
    // final line without a trailing LF
    verdicts.push(ok && top === 0 ? "true" : "false");
  }
  return Buffer.from(verdicts.join("\n") + "\n");
}

function inputFiles() {
  try {
    return fs
      .readdirSync("/input")
      .sort()
      .filter((name) => fs.statSync(path.join("/input", name)).isFile());
  } catch {
    return [];
  }
}

function readStdin() {
  const chunks = [];
  const buf = Buffer.alloc(65536);
  let n;
  while ((n = fs.readSync(0, buf, 0, buf.length, null)) > 0) {
    chunks.push(Buffer.from(buf.subarray(0, n)));
  }
  return Buffer.concat(chunks);
}

function main() {
  const args = process.argv.slice(2).filter((a) => a !== "--");
  if (args.length > 0 && args[0] !== "-") {
    const result = solve(fs.readFileSync(args[0]));
    if (args.length > 1) fs.writeFileSync(args[1], result);
    else process.stdout.write(result);
    return;
  }
  const names = inputFiles();
  if (names.length > 0) {
    fs.mkdirSync("/output", { recursive: true });
    for (const name of names) {
      const result = solve(fs.readFileSync(path.join("/input", name)));
      const outName = name.endsWith(".in") ? name.slice(0, -3) + ".out" : name + ".out";
      fs.writeFileSync(path.join("/output", outName), result);
    }
    return;
  }
  process.stdout.write(solve(readStdin()));
}

main();
