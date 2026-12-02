/* responsive.mjs — the site fits the screen it is on, at every width, on every page.
 *
 * WHY THIS EXISTS
 *
 * The front page hid its Lone Star below 56rem, and the CSS explained why: "the nav wraps to
 * two rows at this width and the hero starts right under it". That was true of the width it was
 * written at and false across most of the range it was applied to. Measured, the bar holds ONE
 * row down to 520px, so the mark was being deleted through 600, 700, 800 and 896 pixels of
 * clear sky, which is where most laptops open a window.
 *
 * Nobody could have caught that by reading the rule. The rule reads perfectly. It needed
 * somebody to open the page at 700px and notice something missing, and that is exactly the
 * class of check a build-time lint cannot do, so it is done here in a real browser instead.
 *
 * WHAT IT ASSERTS
 *
 *   NOTHING OVERFLOWS SIDEWAYS. A page wider than its viewport is the defect a reader
 *   describes as "it does not fit to screen". Checked as the document's own scrollWidth AND
 *   per element, because a single wide child inside an overflow container does not move the
 *   document and still cuts content off.
 *
 *   THE MARK IS PRESENT WHERE THERE IS ROOM FOR IT. Tied to the MEASURED nav wrap width
 *   rather than to a number somebody chose, so if the nav changes the assertion moves with it.
 *
 *   THE NAV NEVER OVERLAPS THE CONTENT. A sticky bar that lands on the copy is the other half
 *   of "does not fit".
 *
 *     python3 scripts/site/site_build.py --out /tmp/site --today 2026-08-13
 *     SITE=/tmp/site node tests/responsive.mjs
 */
import { chromium } from "playwright";
import { fileURLToPath } from "node:url";
import fs from "node:fs";
import path from "node:path";
import { videoFit } from "./video_fit.mjs";

const SITE = path.resolve(process.env.SITE || path.join(
  path.dirname(fileURLToPath(import.meta.url)), "..", "docs"));

let failures = 0;
const check = (label, cond, extra = "") => {
  console.log(`  ${cond ? "ok  " : "FAIL"}  ${label}${cond ? "" : "  " + extra}`);
  if (!cond) failures++;
};

// Every width a real reader arrives at, from the narrowest phone still shipping to a wide desktop.
const WIDTHS = [320, 360, 390, 414, 480, 540, 600, 680, 768, 834, 896, 1024, 1180, 1440, 1920];
// A ONE PIXEL SWEEP THROUGH THE BAND WHERE THE NAV ACTUALLY BREAKS. The coarse list
// above steps 460 to 500 in one jump and the nav takes a second row at 461 and 462, so
// the assertion that it is one row "at every width" was green and false. A checker that
// samples cannot find a fault narrower than its own step.
const NAV_SWEEP = Array.from({length: 121}, (_, i) => 440 + i);

const PREINSTALLED = process.env.PLAYWRIGHT_CHROMIUM || "/opt/pw-browsers/chromium";
const browser = await chromium.launch(
  fs.existsSync(PREINSTALLED) ? { executablePath: PREINSTALLED } : {});

const reservoirRoot = path.join(SITE, "water", "reservoir");
const reservoirPages = fs.existsSync(reservoirRoot)
  ? fs.readdirSync(reservoirRoot).filter((name) =>
      fs.existsSync(path.join(reservoirRoot, name, "index.html"))).sort()
  : [];
// Canyon's 100.0% range is the widest metric in this data family. Use that page when it is
// present so the representative sweep exercises the hard layout, not merely the first slug.
const representativeReservoir = reservoirPages.includes("canyon")
  ? "canyon" : reservoirPages[0] || null;
if (!representativeReservoir) console.log("  ..    NOT BUILT, skipped: reservoir detail page");

// ONE PAGE PER LAYOUT, not all fifty-five. The item pages are the same shape as each other
// and so are the place pages, so sweeping every one of them multiplies the runtime by forty
// and finds nothing the representative does not. A layout that stops being represented here
// is the thing to watch for, which is why the list names shapes rather than URLs.
// NAMED PAGES MUST EXIST. The `.filter(existsSync)` below is here so a site built without
// the videos feed still runs, and it silently swallowed `counties/index.html` for weeks
// after that page was merged into the docket. A list that quietly shrinks is a coverage
// report that lies, so the drop is now printed.
const pages = [
  "index.html",             // hero, map, ask box, stat row
  "record/index.html",      // the long list
  "grid/index.html",        // chart and figures
  "water/index.html",       // the widest table on the site
  "construction/index.html", // dense year axis and filing tables
  "about/index.html",       // plain prose
  "services/index.html",    // marketing layout
  "services/document-demo/index.html", // source index and review controls
  "data/index.html",        // link list
].filter((f) => { const ok = fs.existsSync(path.join(SITE, f));
                 if (!ok) console.log(`  ..    NOT BUILT, skipped: ${f}`);
                 return ok; })
 .concat(fs.readdirSync(path.join(SITE, "item")).slice(0, 1).map((d) => `item/${d}/index.html`))
 .concat(fs.readdirSync(path.join(SITE, "place")).slice(0, 1).map((d) => `place/${d}/index.html`))
 .concat(representativeReservoir
   ? [`water/reservoir/${representativeReservoir}/index.html`] : []);

const overflow = [];
const overlap = [];
let pairs = 0;

for (const w of WIDTHS) {
  const pg = await browser.newPage({ viewport: { width: w, height: 900 } });
  for (const rel of pages) {
    await pg.goto("file://" + path.join(SITE, rel));
    const r = await pg.evaluate((vw) => {
      const bad = [];
      for (const el of document.querySelectorAll("body *")) {
        const b = el.getBoundingClientRect();
        if (b.width === 0 || b.height === 0) continue;
        // A skip link and a visually-hidden label are parked offscreen ON PURPOSE, which is
        // the standard technique for both. Excluded by computed position rather than by class
        // name, so the exclusion cannot be inherited by something that merely looks similar.
        if (b.right < 0 || b.left > vw) continue;
        // AND AN ELEMENT A PARENT CLIPS IS NOT AN OVERFLOW. The first version of this check
        // failed four pages at 320px on the sky's drifting veils and on the water table's
        // header row. Both are wider than the viewport on purpose and neither can be seen or
        // scrolled to: `.sky` is `overflow:hidden`, and a table narrower than its columns is
        // given its own scroll box at this width by a rule that says so in a comment. A check
        // that reports those is a check somebody switches off, and it would have buried the
        // real thing. Walk up and ask whether anything clips this element first.
        let clipped = false;
        for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
          const ov = getComputedStyle(a);
          if (ov.overflowX !== "visible" || ov.overflow !== "visible") { clipped = true; break; }
        }
        if (clipped) continue;
        if (b.right > vw + 1.5) {
          bad.push(`${el.tagName.toLowerCase()}.${(el.className || "").toString().trim()
            .split(/\s+/)[0] || "-"} r=${Math.round(b.right)}`);
        }
      }
      const nav = document.querySelector(".masthead");
      const main = document.querySelector("main, #main");
      let hit = null;
      if (nav && main && getComputedStyle(nav).position === "sticky") {
        const n = nav.getBoundingClientRect(), m = main.getBoundingClientRect();
        if (m.top < n.bottom - 1) hit = `main top ${Math.round(m.top)} < nav bottom ${Math.round(n.bottom)}`;
      }
      return { scrollW: document.documentElement.scrollWidth, bad: bad.slice(0, 3),
               n: bad.length, hit };
    }, w);
    pairs++;
    if (r.scrollW > w + 1 || r.n > 0) {
      overflow.push(`${w}px ${rel}: scrollW=${r.scrollW} ${r.bad.join(", ")}`);
    }
    if (r.hit) overlap.push(`${w}px ${rel}: ${r.hit}`);
  }
  await pg.close();
}

check(`nothing overflows its viewport (${pairs} page/width pairs)`, overflow.length === 0,
      overflow.slice(0, 4).join(" | "));
check("the sticky masthead never lands on the content", overlap.length === 0,
      overlap.slice(0, 3).join(" | "));

const pg = await browser.newPage({ viewport: { width: 1200, height: 900 } });
/* A 90-STEP SEARCH FOR THE WRAP WIDTH USED TO RUN HERE, and it was already dead before it was
   deleted: it stepped the viewport from 1200 to 300 loading the front page at each stop, and
   assigned the answer to a variable nothing read after the note that printed it was replaced
   by the assertion below. Its companion `starAt` had no caller at all. Both are gone. The wrap
   width is not searched for any more because the nav does not wrap at any width. */
/* THE NAV IS ONE ROW AT EVERY WIDTH, and that is now an assertion rather than a note.
   It used to wrap below 460, which put a single ABOUT alone on a second line under seven
   siblings. That does not read as a navigation, it reads as a rendering fault, and it was
   reported as one: tabs missing on a phone. Below 28.75rem the row scrolls sideways instead.
   ASSERTED TOGETHER WITH REACHABILITY, because a row that never wraps is trivially achievable
   by clipping the overflow, and that would lose four sections with no visible symptom. So the
   last link has to be scrollable INTO view, not merely present in the DOM. */
const navRow = [];
for (const w of [...new Set([1440, 1024, 768, 600, 500, 460, 440, 412, 390, 360, 320, 300,
                            ...NAV_SWEEP])].sort((a, b) => b - a)) {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, "index.html"));
  const r = await pg.evaluate(async () => {
    const nav = document.querySelector("nav.main");
    const as = [...nav.querySelectorAll("a")];
    // Chromium restores an element's scroll position when the same local URL is reloaded. This
    // sweep moves the row to its end on every pass, so without an explicit reset the next width
    // measures the END state and calls the untouched start state undiscoverable.
    nav.scrollLeft = 0;
    await new Promise((r) => requestAnimationFrame(r));
    const rows = new Set(as.map((a) => Math.round(a.getBoundingClientRect().top))).size;
    const initialBox = nav.getBoundingClientRect();
    // Scroll width includes the trailing gutter, which can remain scrollable after every link
    // is already visible. The unfinished thing that needs an affordance is a LINK beyond the
    // edge, not empty padding beyond it.
    const overflows = as.some((a) => a.getBoundingClientRect().right > initialBox.right + 1);
    const showsNext = as.some((a) => {
      const b = a.getBoundingClientRect();
      return b.left < initialBox.right && b.right > initialBox.right + 1;
    });
    const cue = document.querySelector('.navcue');
    const signalsNext = showsNext || (cue && !cue.hidden);
    nav.scrollLeft = nav.scrollWidth;
    await new Promise((r) => requestAnimationFrame(r));
    const last = as[as.length - 1].getBoundingClientRect();
    const box = nav.getBoundingClientRect();
    return {
      rows,
      n: as.length,
      reached: last.right <= box.right + 1 && last.left >= box.left - 1,
      overflows,
      showsNext: signalsNext,
    };
  });
  if (r.rows > 1) navRow.push(`${w}px wraps to ${r.rows} rows`);
  if (!r.reached) navRow.push(`${w}px cannot scroll to the last of ${r.n} links`);
  if (w <= 520 && r.overflows && !r.showsNext) {
    navRow.push(`${w}px hides every unfinished link beyond the phone edge`);
  }
}
check("the nav is one row, exposes its overflow, and every section can be reached",
      navRow.length === 0, navRow.slice(0, 4).join(" | "));

// ASK IS THE FLAGSHIP. The deadline panel follows the county map, on the owner's product-priority
// call. Structure and order are checked at every layout so CSS cannot quietly pull the panel back
// into the hero while the document still looks correct in source.
const actionRail = [];
for (const w of [320, 390, 768, 1024, 1440]) {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, "index.html"));
  const r = await pg.evaluate(() => {
    const hero = document.querySelector(".hero");
    const ask = document.querySelector(".asksection");
    const map = document.querySelector(".txmap")?.closest("section");
    const deadlineSection = document.querySelector(".deadline-section");
    const panel = document.querySelector("#open-now");
    const rows = panel ? [...panel.querySelectorAll("a.open-now-item")] : [];
    const more = panel?.querySelector("a.open-now-more");
    const moreLabel = more?.querySelector(":scope > span");
    const door = [...document.querySelectorAll(".stat")]
      .find((el) => el.textContent.includes("Doors open to you"));
    const box = panel?.getBoundingClientRect();
    const moreBox = more?.getBoundingClientRect();
    const labelBox = moreLabel?.getBoundingClientRect();
    return {
      outsideHero: !!(hero && panel && !hero.contains(panel)),
      ordered: !!(ask && map && deadlineSection &&
        (ask.compareDocumentPosition(map) & Node.DOCUMENT_POSITION_FOLLOWING) &&
        map.nextElementSibling === deadlineSection && deadlineSection.contains(panel)),
      rows: rows.length,
      datedLinks: rows.every((a) => !!a.getAttribute("href") &&
        !!a.querySelector('time[datetime^="20"]')),
      countLinks: rows.length === 0 ||
        !!(door && door.matches('a[href="#open-now"]')),
      moreFits: !!(moreBox && labelBox && box &&
        labelBox.top >= moreBox.top - .5 && labelBox.bottom <= moreBox.bottom + .5 &&
        labelBox.left >= moreBox.left - .5 && labelBox.right <= moreBox.right + .5 &&
        labelBox.bottom <= box.bottom + .5 && more.scrollHeight <= more.clientHeight + 1),
      duplicated: document.body.textContent.includes("Closing next"),
    };
  });
  if (!r.outsideHero) actionRail.push(`${w}px panel is still inside the hero`);
  if (!r.ordered) actionRail.push(`${w}px Ask, map and deadlines are out of order`);
  if (!r.datedLinks) actionRail.push(`${w}px a deadline is not a dated link`);
  if (!r.countLinks) actionRail.push(`${w}px the open-door count does not reach the panel`);
  if (!r.moreFits) actionRail.push(`${w}px the participation link label is clipped`);
  if (r.duplicated) actionRail.push(`${w}px repeats the deadline block below the hero`);
}
check("the deadline panel follows Ask and the map at every layout",
      actionRail.length === 0, actionRail.slice(0, 5).join(" | "));

// THE MARK IS ASSERTED BY COLLISION, NOT BY A CHOSEN NUMBER. Forced on, its box is compared
// against the hero headline and the telemetry strip at every width. It may be hidden only
// where it would land on one of them, which is the rule the CSS claims to follow and did not.
const collideAt = async (w) => {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, "index.html"));
  return pg.evaluate(() => {
    const s = document.querySelector(".sky .lonestar");
    if (!s) return { shown: false, hits: [] };
    const shown = getComputedStyle(s).display !== "none";
    s.style.setProperty("display", "block", "important");
    const sb = s.getBoundingClientRect();
    const hit = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return false;
      const c = el.getBoundingClientRect();
      return !(sb.right < c.left || sb.left > c.right || sb.bottom < c.top || sb.top > c.bottom);
    };
    // THE NAV LINKS, NOT THE NAV BOX. The bar is full width, so comparing against its
    // container calls every mark a collision. What a reader actually sees is the glow
    // behind LINK TEXT, and that is what the mark used to be deleted to avoid.
    const links = [...document.querySelectorAll("nav.main a")].filter((a) => {
      const c = a.getBoundingClientRect();
      return !(sb.right < c.left || sb.left > c.right || sb.bottom < c.top || sb.top > c.bottom);
    }).map((a) => `nav:${a.textContent.trim()}`);
    return { shown, hits: [".hero h1", ".hero .tele"].filter(hit).concat(links) };
  });
};
const wrong = [];
// THE MARK IS NEVER HIDDEN NOW, AT ANY WIDTH. It used to be deleted below 30rem because its
// glow sat in the wrapped navigation, which is a position problem answered with a position.
// The old rule here encoded the old compromise: it permitted hiding wherever a collision
// existed, so a stylesheet that hid the mark on every phone passed. Both halves are asserted
// instead: shown everywhere, and touching nothing anywhere.
for (const w of [1440, 1180, 1024, 896, 834, 768, 700, 680, 640, 600, 560, 540, 500, 480,
                 460, 440, 414, 400, 390, 375, 360, 340, 320, 300, 280]) {
  const r = await collideAt(w);
  if (!r.shown) wrong.push(`${w}px the mark is hidden`);
  if (r.hits.length) wrong.push(`${w}px overlaps ${r.hits.join(",")}`);
}
check("the mark is shown at every width and lands on nothing",
      wrong.length === 0, wrong.slice(0, 4).join(" | "));
// CHART TEXT IS MEASURED ON SCREEN, NOT IN THE FILE.
//
// The load chart is a fixed viewBox scaled to whatever the column gives it, so its labels are
// the size the stylesheet says at exactly one viewport and something else everywhere. At 390px
// they rendered at 5.5 pixels, which is legible on a laptop and unreadable on the phone this
// site is mostly read on. Nothing in the markup differs between those two widths, so no
// build-time check could see it. This multiplies the computed font size by the sheet's actual
// scale and requires the result to stay readable.
// EVERY CHART ON THE SITE, NOT ONLY THE GRID'S. This swept `svg.loadshape` alone, which was
// the whole population when it was written and stopped being it the day the water page grew
// five drawings of its own. Those shipped with axis type under six pixels on a phone, which is
// the identical defect this check exists for, and it went green because the selector named one
// chart rather than the class of thing a chart is.
const CHARTS = [["grid/index.html", "svg.loadshape"],
                ["water/index.html", "svg.waterviz.trend"],
                ["water/index.html", "svg.waterviz.dist"],
                ["water/index.html", "svg.waterviz.resmap"],
                ["construction/index.html", "svg.cysvg"],
                ...(representativeReservoir
                  ? [[`water/reservoir/${representativeReservoir}/index.html`,
                      "svg.reservoir-trend"]] : [])];

const tiny = [];
for (const w of [320, 360, 390, 414, 480, 540, 600, 680, 768, 900, 1180, 1440])
for (const [pageRel, sel] of CHARTS) {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, pageRel));
  const worst = await pg.evaluate((sel) => {
    const svg = document.querySelector(sel);
    if (!svg) return null;
    const k = svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
    // TWO FLOORS, because the labels do two jobs. An axis number and a peak callout are
    // DATA and have to be read; the "GW" and "MW" unit marks are furniture that a reader
    // takes in once. Holding both to the same floor forced the unit marks up to the size of
    // the figures, which is not a legibility fix, it is a different design. Measured
    // separately so a failure names which of the two actually shrank.
    let data = Infinity, unit = Infinity;
    for (const t of svg.querySelectorAll("text")) {
      if (!t.textContent.trim()) continue;
      const style = getComputedStyle(t);
      if (style.display === "none" || style.visibility === "hidden") continue;
      const px = parseFloat(style.fontSize) * k;
      if (t.classList.contains("unit")) unit = Math.min(unit, px);
      else data = Math.min(data, px);
    }
    return { data: data === Infinity ? null : +data.toFixed(1),
             unit: unit === Infinity ? null : +unit.toFixed(1) };
  }, sel);
  if (!worst) continue;
  if (worst.data !== null && worst.data < 10) tiny.push(`${sel} ${w}px data ${worst.data}px`);
  if (worst.unit !== null && worst.unit < 8) tiny.push(`${sel} ${w}px unit ${worst.unit}px`);
}
check("every label on every chart stays readable at every width",
      tiny.length === 0, tiny.slice(0, 4).join(" | "));

// AND READABLE IS NOT ENOUGH: IT HAS TO BE THERE.
//
// The check above multiplies font size by scale and asks whether the glyphs are big enough.
// It never asked whether they were inside the drawing, so the fix that stepped the type up
// for phones pushed the residual axis off the left edge and stayed green. "-2,500" rendered
// as "500", because the part that fell off was "2,". A published figure showing a different
// number from the one computed is the failure this project exists to prevent, and it shipped
// behind a passing legibility test.
// A HAIR OF CLEARANCE IS NOT CLEARANCE, and this check learned that the expensive way.
//
// It passed here and failed on the CI runner, on the same commit and the same bytes, with
// "320px cut -2,500". Neither machine was wrong. The gutter was a constant of 108 measured
// when the longest label was shorter, and the day the residual ceiling reached 2,500 the
// negative label wanted 100.4 units of the 100 the gutter left. Under half a unit of overlap
// decided by which fonts a machine happens to have, and the runner's are what a reader with a
// web font still loading is looking at.
//
// So the tolerance runs the other way now. A label has to clear the drawing by MARGIN units,
// not merely fail to be outside it, and the gutter is computed from the labels rather than
// typed. A pass this close to the edge is a failure waiting for a different machine.
const MARGIN = 2;
const cut = [];
for (const w of [280, 300, 320, 360, 375, 390, 414, 440, 480, 540, 600, 680, 768, 900, 1180])
for (const [pageRel, sel] of CHARTS) {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, pageRel));
  const r = await pg.evaluate(({margin, sel}) => {
    const svg = document.querySelector(sel);
    if (!svg) return null;
    const vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll("text")].filter((t) => {
      const style = getComputedStyle(t);
      return t.textContent.trim() && style.display !== "none" && style.visibility !== "hidden";
    });
    const out = [];
    for (const t of T) {
      const b = t.getBBox();
      if (b.x < margin || b.x + b.width > vb.width - margin ||
          b.y < 0 || b.y + b.height > vb.height)
        out.push(`cut ${t.textContent} (x ${b.x.toFixed(1)} to ` +
                 `${(b.x + b.width).toFixed(1)} of ${vb.width})`);
    }
    for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
      const a = T[i].getBBox(), c = T[j].getBBox();
      if (!(a.x + a.width <= c.x || c.x + c.width <= a.x ||
            a.y + a.height <= c.y || c.y + c.height <= a.y))
        out.push(`${T[i].textContent} on ${T[j].textContent}`);
    }
    return out;
  }, {margin: MARGIN, sel});
  if (r && r.length) cut.push(`${sel} ${w}px ${r[0]}`);
}
check(`every chart label clears the drawing by ${MARGIN} units and lands on no other`,
      cut.length === 0, cut.slice(0, 4).join(" | "));

// THE MONTHLY QUEUE CHART KEEPS ITS PARTS INSIDE ITSELF.
//
// This one shipped. The value labels were positioned by a percentage height resolved against a
// flex item that was itself sized by `flex:1`, which has no definite containing block, and the
// whole column landed 22.4px off its own row. The labels for the six tall bars rendered ABOVE
// the chart's box, at every width from 560px up. Nothing clipped them, so the page looked
// right, and every check that existed passed: they were not on a bar and not touching each
// other, which is what was being measured. Containment was not.
//
// So the invariant here is containment, and it is measured in a real browser because the defect
// was a used layout value and no build-time lint can see one. A label or a bar outside the
// figure's own box is a defect whether or not it happens to land in whitespace today.
const QOUT = [];
for (const w of [320, 380, 430, 480, 560, 680, 768, 900, 1100, 1280, 1440, 1800]) {
  await pg.setViewportSize({ width: w, height: 900 });
  await pg.goto("file://" + path.join(SITE, "grid", "index.html"));
  const r = await pg.evaluate(() => {
    const g = document.querySelector(".qgroups");
    if (!g) return [];
    const box = g.getBoundingClientRect(), out = [];
    const bases = new Set();
    for (const qb of document.querySelectorAll(".qb")) {
      const v = qb.querySelector(".qbv"), f = qb.querySelector(".qbf");
      if (!v || !f) continue;
      const vr = v.getBoundingClientRect(), fr = f.getBoundingClientRect();
      if (vr.top < box.top - 0.5 || vr.bottom > box.bottom + 0.5)
        out.push(`label ${v.textContent} outside the chart`);
      if (fr.top < box.top - 0.5 || fr.bottom > box.bottom + 0.5)
        out.push(`bar beside ${v.textContent} outside the chart`);
      // The label names the bar it sits on, so it has to sit ON it: a short bar whose number
      // floats in a band far above has stopped labelling anything.
      if (fr.top - vr.bottom > 12)
        out.push(`label ${v.textContent} is ${Math.round(fr.top - vr.bottom)}px off its bar`);
      bases.add(Math.round(fr.bottom * 2) / 2);
    }
    // ONE BASELINE. Bars on two baselines are not comparable by eye, which is the only thing a
    // bar chart is for. This shipped: the dark bars stood 22.4px above the light ones.
    if (bases.size > 1) out.push(`bars on ${bases.size} baselines: ${[...bases].join(", ")}`);
    return out;
  });
  if (r && r.length) QOUT.push(`${w}px ${r[0]}`);
}
check("the monthly queue chart keeps every label and bar inside its own box",
      QOUT.length === 0, QOUT.slice(0, 4).join(" | "));

// THE MAP UNDER A THUMB, ON A DEVICE THAT HAS ONE.
//
// A phone has no hover, so before this the only way to ask the map what a county was, was to
// commit to it, load its page and come back. Dragging now names each county as the thumb
// crosses it. Three things have to hold together and any two without the third is a defect:
// the readout has to fill, the drag must NOT navigate on release, and a plain tap must still
// open the county. Take away the third and the map has lost its only job on a phone; take away
// the second and looking around throws the reader onto a county page.
const touch = await browser.newContext({
  viewport: { width: 412, height: 839 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2,
});
const tp = await touch.newPage();
await tp.goto("file://" + path.join(SITE, "index.html"));
await tp.waitForTimeout(400);
// `behavior:'instant'`, because the stylesheet sets `scroll-behavior:smooth` and a measurement
// taken during the glide reads the old position. That cost a debugging round.
await tp.evaluate(() => {
  const m = document.querySelector("svg.txmap");
  scrollTo({ top: m.getBoundingClientRect().top + scrollY - 110, behavior: "instant" });
});
await tp.waitForTimeout(400);
const bb = await (await tp.$("svg.txmap")).boundingBox();
const cdp = await touch.newCDPSession(tp);
const named = new Set();
const y = bb.y + bb.height * 0.5;
await cdp.send("Input.dispatchTouchEvent",
               { type: "touchStart", touchPoints: [{ x: bb.x + bb.width * 0.25, y }] });
for (let f = 0.25; f <= 0.85; f += 0.025) {
  await cdp.send("Input.dispatchTouchEvent",
                 { type: "touchMove", touchPoints: [{ x: bb.x + bb.width * f, y }] });
  await tp.waitForTimeout(30);
  const t = await tp.evaluate(() => document.getElementById("mapread").textContent.trim());
  if (t) named.add(t);
}
const urlBeforeRelease = tp.url();
await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
// PAST THE CLICK KILLER, NOT INSIDE IT. A drag's touchend arms a capture-phase click killer
// and removes it after 400ms, which is what stops the county under the lifted thumb opening.
// This waited 350ms and then tapped, so the tap landed inside the window the product
// deliberately suppresses, and passed only when the drag's own touchend had already consumed
// the `once:true` killer. That is a coin toss: locally it navigated on 1 run in 3.
//
// The assertion is "a plain tap still opens the county", so the tap has to be a plain one.
// Waiting past the window is what makes it plain. Raising this number is NOT the fix if it
// starts failing again: that would mean the killer is outliving its 400ms, which is a defect
// in the map rather than in the clock here.
await tp.waitForTimeout(700);
check("a thumb dragged across the map names the counties it crosses",
      named.size >= 6, `${named.size} named`);
// WHAT A COUNTY HOLDS IS DATA, so the line this drag crosses can't be required to hold an empty
// county. It did until Dec 2nd, 2026, when every county the line crossed held a record and this
// went red on main with the map code unchanged. Every county it names must carry
// one of the two readouts, at least one must count its decisions, and the empty readout is
// proved on an empty county found on the map rather than on whichever ones the line happens to cross.
const READOUT = /^.+ County\. (?:\d+ decisions? on the record\. Lift to open\.|Nothing on the record yet\.)$/;
const empty = await tp.evaluate(() => {
  for (const p of document.querySelectorAll("svg.txmap path.c:not([data-n])")) {
    const r = p.getBoundingClientRect();
    for (const [fx, fy] of [[0.5, 0.5], [0.4, 0.5], [0.6, 0.5], [0.5, 0.4], [0.5, 0.6]]) {
      const x = r.left + r.width * fx, y = r.top + r.height * fy;
      const el = document.elementFromPoint(x, y);
      if (el && el.closest && el.closest("path.c") === p) return { x, y };
    }
  }
  return null;
});
let emptyRead = "no empty county on the map";
if (empty) {
  await cdp.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [empty] });
  await tp.waitForTimeout(60);
  emptyRead = await tp.evaluate(() => document.getElementById("mapread").textContent.trim());
  // Ended as a drag, never a tap, so this read opens no page and the release check below
  // still measures the drag above.
  await cdp.send("Input.dispatchTouchEvent",
                 { type: "touchMove", touchPoints: [{ x: empty.x + 20, y: empty.y }] });
  await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
  await tp.waitForTimeout(700);
}
check("...and says what each one holds",
      [...named].every((t) => READOUT.test(t)) &&
      [...named].some((t) => /\d+ decisions? on the record/.test(t)) &&
      (!empty || /Nothing on the record yet\.$/.test(emptyRead)),
      [...named].slice(0, 2).join(" | ") + " | " + emptyRead);
check("...and releasing the drag does not navigate", tp.url() === urlBeforeRelease, tp.url());

const lit = await tp.$("svg.txmap a.cl");
const lb = await lit.boundingBox();
await cdp.send("Input.dispatchTouchEvent",
               { type: "touchStart", touchPoints: [{ x: lb.x + lb.width / 2, y: lb.y + lb.height / 2 }] });
await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
await tp.waitForTimeout(700);
check("...while a plain tap still opens the county",
      tp.url().includes("/place/county-"), tp.url());
await touch.close();

await videoFit(browser, SITE, check);
await browser.close();

// THE WATER MAP IS A CONTROL NOW, not a screenshot with tooltips. Keep its complete pointer,
// keyboard, click, touch and reduced-motion suite behind this already-required browser entry
// point so it cannot silently fall out of CI when the interaction grows another route.
if (representativeReservoir) {
  try {
    await import("./water_reservoirs.mjs");
    check("every reservoir opens its own daily water record", true);
  } catch (error) {
    check("every reservoir opens its own daily water record", false, error.message);
  }
}

if (failures) { console.error(`\nresponsive: ${failures} FAILED`); process.exit(1); }
console.log("\nresponsive: all passed");
