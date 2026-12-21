import http from "node:http";
import { execFile } from "node:child_process";
import { fileURLToPath } from "node:url";
import { build } from "esbuild";
const cwd = fileURLToPath(new URL(".", import.meta.url));
const port = Number(process.env.PORT || 4173);
const host = "127.0.0.1:" + port;
const bundle = await build({
  absWorkingDir: cwd,
  entryPoints: ["app.jsx"],
  bundle: true,
  write: false,
  minify: true,
  outdir: "dist",
});
const files = new Map(
  bundle.outputFiles.map((f) => ["/" + f.path.split("/").pop(), f.contents]),
);
const page =
  '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Learning Studio</title><link rel="stylesheet" href="/app.css"><div id="root"></div><script src="/app.js"></script></html>';
let queue = Promise.resolve();
http
  .createServer(async (req, res) => {
    res.setHeader("Cache-Control", "no-store");
    res.setHeader(
      "Content-Security-Policy",
      "default-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'none'",
    );
    if (
      req.headers.host !== host ||
      (req.headers.origin && req.headers.origin !== "http://" + host)
    ) {
      res.writeHead(403);
      return res.end();
    }
    if (req.method === "GET" && (req.url === "/" || files.has(req.url))) {
      res.setHeader(
        "Content-Type",
        req.url === "/"
          ? "text/html"
          : req.url.endsWith(".css")
            ? "text/css"
            : "text/javascript",
      );
      return res.end(req.url === "/" ? page : files.get(req.url));
    }
    if (
      req.url !== "/api" ||
      req.method !== "POST" ||
      req.headers["content-type"] !== "application/json" ||
      req.headers.origin !== "http://" + host
    ) {
      res.writeHead(404);
      return res.end();
    }
    res.setHeader("Content-Type", "application/json");
    try {
      let body = "";
      req.setEncoding("utf8");
      for await (const chunk of req) {
        body += chunk;
        if (body.length > 500000) throw Error("Request too large");
      }
      const run = () =>
        new Promise((resolve, reject) => {
          const child = execFile(
            process.env.PYTHON || "python3",
            ["bridge.py"],
            { cwd, maxBuffer: 8e6, timeout: 30000 },
            (err, out) =>
              err
                ? reject(Error("Cannot read records. Check Python and PyYAML."))
                : resolve(out),
          );
          child.stdin.on("error", () => {});
          child.stdin.end(body);
        });
      const result = queue.then(run);
      queue = result.catch(() => {});
      res.end(await result);
    } catch (e) {
      res.end(JSON.stringify({ error: e.message }));
    }
  })
  .listen(port, "127.0.0.1", () =>
    console.log("Learning Studio at http://" + host),
  );
