const katex = require("katex");

let data = "";
process.stdin.on("data", (chunk) => { data += chunk; });
process.stdin.on("end", () => {
  const items = JSON.parse(data);
  const out = items.map((item) =>
    katex.renderToString(item.tex, {
      displayMode: item.display,
      throwOnError: false,
      strict: "ignore",
      output: "html",
    })
  );
  process.stdout.write(JSON.stringify(out));
});
