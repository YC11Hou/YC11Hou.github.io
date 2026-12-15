// Render the Tenth Legion poster (16:9 project thumbnail) with the site's own fonts and dark tokens.
// Usage: node tools/figures/make_tenth_legion_poster.mjs   -> assets/img/tenth-legion/poster.jpg
import { createRequire } from "module";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const { chromium } = createRequire(path.join(root, "tools/qa/package.json"))("playwright");
const font = (file) => `data:font/woff2;base64,${fs.readFileSync(path.join(root, "assets/fonts", file)).toString("base64")}`;

// Rows of 1, 2, 3 and 4 points, the commander in front
const [step, r] = [46, 13];
const dots = [0, 1, 2, 3].flatMap((row) =>
  Array.from({ length: row + 1 }, (_, i) => {
    const [cx, cy] = [80 + (i - row / 2) * step, 18 + row * step * 0.866];
    return `<circle cx="${cx}" cy="${cy}" r="${row ? r : r * 1.22}" fill="${row ? "#ebe8e0" : "#e8794a"}"/>`;
  })
);

const html = `<!doctype html><style>
@font-face{font-family:Display;font-weight:400 600;src:url(${font("SourceSerif4-normal-400600-latin.woff2")})}
@font-face{font-family:UI;font-weight:500;src:url(${font("Inter-normal-500-latin.woff2")})}
body{margin:0;width:1280px;height:720px;background:#1c1c21;display:flex;flex-direction:column;align-items:center;justify-content:center}
svg{width:212px}
p{margin:34px 0 26px;font:500 50px/1 UI;color:#ebe8e0}
h1{margin:0;font:600 100px/1.16 Display;letter-spacing:-1.5px;color:#ebe8e0;text-align:center}
</style><svg viewBox="-5 0 170 152">${dots.join("")}</svg><p>Tenth Legion</p><h1>You give the order.<br>The legion gets it done.</h1>`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
await page.setContent(html);
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: path.join(root, "assets/img/tenth-legion/poster.jpg"), type: "jpeg", quality: 92 });
await browser.close();
