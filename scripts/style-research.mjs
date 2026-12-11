import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { withNavigation } from "./navigation.mjs";

const root = new URL("../", import.meta.url);
const stylesheet = '<link rel="stylesheet" href="/reports/assets/report.css">';
const wordmark = '<span class="bv-report-wordmark">Biotech<span>Vision</span></span>';
const nav = '<nav class="bv-report-back" aria-label="BiotechVision"><a class="bv-home" href="/">' + wordmark + '</a><a href="/research/">Research library</a></nav>';

for (const name of readdirSync(root).filter((file) => file.endsWith(".html") && file !== "index.html")) {
  const path = new URL(encodeURIComponent(name), root);
  const original = readFileSync(path, "utf8");
  if (!/<html\b[^>]*>/i.test(original) || !/<\/head>/i.test(original) || !/<body\b[^>]*>/i.test(original)) {
    throw new Error(`Expected a complete HTML research report in ${name}`);
  }
  const layout = /<header\b[^>]*\bclass="hero"/.test(original) && original.includes('<main class="page">')
    ? "monitor" : "research";
  let html = original.replace(/<html\b([^>]*)>/i, (_, attrs) =>
    `<html${attrs.replace(/ data-bv-report="[^"]+"/, "")} data-bv-report="${layout}">`)
    .replaceAll('class="bv-home" href="https://biotechvision.co.uk/"', 'class="bv-home" href="/"')
    .replace(/<img src="\/assets\/brand\/biotechvision-(?:wordmark|logo-dark)\.svg" alt="BiotechVision" height="22">/g, wordmark);
  if (!html.includes(stylesheet)) html = html.replace(/<\/head>/i, `\n  ${stylesheet}\n</head>`);
  if (!html.includes('class="bv-home"')) {
    html = html.replace(layout === "monitor" ? /<main class="page">/ : /<body\b[^>]*>/i, (tag) => `${tag}\n  ${nav}`);
  }
  html = withNavigation(html, "Article", name);
  if (html !== original) writeFileSync(path, html);
}
