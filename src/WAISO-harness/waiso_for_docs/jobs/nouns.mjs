// 和文の文の列を kuromoji で形態素に分け、文ごとに、続く名詞の形態素の数の最大を返す。
// 使い方：標準入力に文の JSON の列を与える。NODE_PATH は、kuromoji を入れた node_modules（waiso_for_docs/runner.py）。
// 品詞の細分類 1 が「数」か「接尾」の名詞は数えない（docs/waiso-auth/documentation/checks.md「文の量」）。
import { createRequire } from "node:module";
import path from "node:path";

const modules = process.env.NODE_PATH;
const require = createRequire(path.join(modules, "index.js"));
const kuromoji = require("kuromoji");

let input = "";
for await (const chunk of process.stdin) input += chunk;
const sentences = JSON.parse(input);

function longestNounRun(tokenizer, sentence) {
  let run = 0;
  let best = 0;
  for (const t of tokenizer.tokenize(sentence)) {
    const noun = t.pos === "名詞" && t.pos_detail_1 !== "数" && t.pos_detail_1 !== "接尾";
    run = noun ? run + 1 : 0;
    best = Math.max(best, run);
  }
  return best;
}

kuromoji.builder({ dicPath: path.join(modules, "kuromoji", "dict") }).build((err, tokenizer) => {
  if (err) {
    console.error(String(err));
    process.exit(1);
  }
  process.stdout.write(JSON.stringify(sentences.map((s) => longestNounRun(tokenizer, s))));
});
