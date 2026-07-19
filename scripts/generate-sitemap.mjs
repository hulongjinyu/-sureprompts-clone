#!/usr/bin/env node
/**
 * Generate sitemap.xml and robots.txt into ./public/
 *
 * SITE_URL is read from env; if missing it falls back to a placeholder that
 * you'll want to replace after the build.
 *
 * Usage:
 *   SITE_URL=https://sureprompts.com node scripts/generate-sitemap.mjs
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const PUBLIC_DIR = path.join(ROOT, "public");

const SITE_URL = (
  process.env.SITE_URL || "https://YOUR_DOMAIN_PLACEHOLDER.com"
).replace(/\/$/, "");

const prompts = JSON.parse(
  fs.readFileSync(path.join(ROOT, "src/data/prompts.json"), "utf-8")
);
const tools = JSON.parse(
  fs.readFileSync(path.join(ROOT, "src/data/tools.json"), "utf-8")
);

const staticPaths = [
  "/",
  "/prompts/",
  "/tools/",
  "/blog/",
  "/about/",
  "/contact/",
  "/privacy/",
  "/terms/",
];

const promptPaths = prompts.map(
  (p) => `/prompts/${p.category}/${p.slug}/`
);
const toolPaths = tools.map((t) => `/tools/${t.category}/${t.slug}/`);

const allPaths = [...staticPaths, ...promptPaths, ...toolPaths];

const today = new Date().toISOString().slice(0, 10);

const urls = allPaths
  .map(
    (p) => `  <url>
    <loc>${SITE_URL}${p}</loc>
    <lastmod>${today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>${p === "/" ? "1.0" : "0.7"}</priority>
  </url>`
  )
  .join("\n");

const sitemap = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls}
</urlset>
`;

const robots = `# robots.txt for ${SITE_URL}
User-agent: *
Allow: /
Disallow: /_next/

Sitemap: ${SITE_URL}/sitemap.xml
`;

fs.mkdirSync(PUBLIC_DIR, { recursive: true });
fs.writeFileSync(path.join(PUBLIC_DIR, "sitemap.xml"), sitemap);
fs.writeFileSync(path.join(PUBLIC_DIR, "robots.txt"), robots);

console.log(
  `✓ Wrote sitemap.xml (${allPaths.length} urls) and robots.txt to public/`
);
console.log(`  Site base: ${SITE_URL}`);
