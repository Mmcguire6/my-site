// Full-page screenshots for Matt's QA of the NPS Essentials site (launch plan SITE-6, 2026-12-22).
//
// Serve the site first (any free port except 3100), then run this with Node from the northern-peak folder, whose
// node_modules has Playwright:
//   python -m http.server 8765 --bind 127.0.0.1 --directory <my-site-essentials>
//   cd northern-peak && node <my-site-essentials>/docs/qa-2026-12-22/shoot.mjs
// QA_BASE overrides the address (default http://127.0.0.1:8765). Writes <name>-<width>.jpg next to this file; pages
// taller than MAX_H are saved in parts (-part1, -part2, ...), because Chromium can't capture one image that tall.
// Google Analytics and Microsoft Clarity requests are blocked so QA visits never reach the site's statistics.
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import path from "node:path";

const require = createRequire("C:/Users/mattm/Documents/side-proj/northern-peak/apps/web/package.json");
const { chromium } = require("@playwright/test");

const BASE = process.env.QA_BASE || "http://127.0.0.1:8765";
const OUT = path.dirname(fileURLToPath(import.meta.url));
const WIDTHS = [390, 1280];
const MAX_H = 14000;
const BLOCK = /googletagmanager\.com|google-analytics\.com|clarity\.ms|doubleclick\.net/;

const yearly = async (page) => {
  await page.click('button.bt-opt[data-interval="annual"]');
  await page.waitForTimeout(400);
};

// The Platform menu, opened (desktop only): shows the five feature cards after Customer Retention left the menu.
const platformMenu = async (page) => {
  await page.hover(".nav-dd-static .nav-dd-toggle");
  await page.waitForTimeout(500);
};
// The Trades and Resources menus, opened (desktop only): the Plumbing card and the How It Works line no longer
// promise repeat business or repeat customers (reminders to past customers are off public pricing).
const menuNth = (n) => async (page) => {
  await page.locator(".nav .nav-dd-toggle").nth(n).hover();
  await page.waitForTimeout(500);
};

// [name, url, before, options]; options.viewportOnly takes the visible window instead of the full page,
// options.widths limits the widths.
const PAGES = [
  ["home", "/index.html"],
  ["menu-platform", "/index.html", platformMenu, { viewportOnly: true, widths: [1280] }],
  ["menu-trades", "/index.html", menuNth(1), { viewportOnly: true, widths: [1280] }],
  ["menu-resources", "/index.html", menuNth(2), { viewportOnly: true, widths: [1280] }],
  ["pricing-monthly", "/pricing.html"],
  ["pricing-yearly", "/pricing.html", yearly],
  ["terms", "/terms.html"],
  ["privacy", "/privacy.html"],
  ["book", "/book.html"],
  ["how-it-works", "/how.html"],
  ["faq", "/faq.html"],
  ["repeat-work-guide", "/features/marketing-campaigns.html"],
  ["estimate-follow-up", "/features/lead-follow-up.html"],
  ["plumbing", "/trades/plumbing.html"],
  ["platform", "/platform.html"],
  ["lead-management", "/features/crm-and-booking.html"],
  // added 2026-12-22 for the business-number, reminders, follow-up and demo changes
  ["about", "/about.html"],
  ["contact", "/contact.html"],
  ["hvac", "/trades/hvac.html"],
  ["electrical", "/trades/electrical.html"],
  ["trades", "/trades/index.html"],
  ["website", "/features/website.html"],
  ["compare", "/compare/answering-service-vs-missed-call-text-back.html"],
  ["locations", "/locations.html"],
  ["edmonton", "/locations/edmonton.html"],
  ["leduc", "/locations/leduc.html"],
  ["sherwood-park", "/locations/sherwood-park.html"],
  ["spruce-grove", "/locations/spruce-grove.html"],
  ["st-albert", "/locations/st-albert.html"],
  ["blog-missed-calls", "/blog/stop-losing-jobs-to-missed-calls.html"],
  ["blog-website-cost", "/blog/small-business-website-cost-alberta.html"],
];
// QA_ONLY=name,name limits the run to those pages.
const ONLY = (process.env.QA_ONLY || "").split(",").filter(Boolean);

async function scrollThrough(page) {
  // Open every FAQ answer (all are <details>) so the answers are in the picture.
  await page.evaluate(() => document.querySelectorAll("details").forEach((d) => { d.open = true; }));
  // Trigger scroll-reveal sections and lazy images, then return to the top.
  const h = await page.evaluate(() => document.documentElement.scrollHeight);
  const step = await page.evaluate(() => Math.max(300, Math.floor(window.innerHeight * 0.7)));
  for (let y = 0; y < h; y += step) {
    await page.evaluate((v) => window.scrollTo(0, v), y);
    await page.waitForTimeout(120);
  }
  await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
  await page.waitForTimeout(500);
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(700);
}

const browser = await chromium.launch();
const made = [];
try {
  for (const width of WIDTHS) {
    const mobile = width < 600;
    const context = await browser.newContext({
      viewport: { width, height: mobile ? 844 : 900 },
      deviceScaleFactor: 1,
      isMobile: mobile,
      hasTouch: mobile,
      reducedMotion: "reduce",
    });
    await context.route(BLOCK, (route) => route.abort());
    for (const [name, url, before, opts = {}] of PAGES) {
      if (ONLY.length && !ONLY.includes(name)) continue;
      if (opts.widths && !opts.widths.includes(width)) continue;
      const page = await context.newPage();
      await page.goto(BASE + url, { waitUntil: "networkidle", timeout: 60000 });
      if (opts.viewportOnly) {
        await page.waitForTimeout(700);
        if (before) await before(page);
        const file = `${name}-${width}.jpg`;
        await page.screenshot({ path: path.join(OUT, file), type: "jpeg", quality: 85 });
        made.push(`${file} (window)`);
        await page.close();
        continue;
      }
      if (before) await before(page);
      await scrollThrough(page);
      const height = await page.evaluate(() => document.documentElement.scrollHeight);
      if (height <= MAX_H) {
        const file = `${name}-${width}.jpg`;
        await page.screenshot({ path: path.join(OUT, file), fullPage: true, type: "jpeg", quality: 80 });
        made.push(`${file} (${height}px)`);
      } else {
        const parts = Math.ceil(height / MAX_H);
        const slice = Math.ceil(height / parts);
        for (let i = 0; i < parts; i++) {
          const file = `${name}-${width}-part${i + 1}.jpg`;
          const y = i * slice;
          await page.screenshot({
            path: path.join(OUT, file), fullPage: true, type: "jpeg", quality: 80,
            clip: { x: 0, y, width, height: Math.min(slice, height - y) },
          });
          made.push(`${file} (${y}-${Math.min(y + slice, height)} of ${height}px)`);
        }
      }
      await page.close();
    }
    await context.close();
  }
} finally {
  await browser.close();
}
console.log(made.join("\n"));
