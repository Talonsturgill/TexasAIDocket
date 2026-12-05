#!/usr/bin/env python3
"""gridwatch_page.py — the Texas Grid Watch, rendered from the record and nothing else.

THE SPLIT THAT MATTERS. The collector in `scripts/gridwatch/` writes the record. This file
reads it. They are owned by different actors on purpose, so the unattended thing that fetches
from ERCOT has no way to change what the page says except by changing the data, and the data
is append only. A collector that could also write the page could tell any story it liked.

WHAT THIS PAGE IS FOR

Every number here is about one question: how is Texas absorbing large constant load. The
answer is not the peak. Peak megawatts is a summer weather story that Texas has been telling
since air conditioning, and a data center barely moves it. The answer is the SHAPE.

    A data center is flat. It draws at four in the morning what it draws at five in the
    afternoon. Air conditioning is a spike against a low night.

So a grid taking on large constant load has its TROUGH rise faster than its peak, and the load
factor, the mean over the peak, climbs. That is a fingerprint no announcement can spin, no
single day can show, and no other Texas page is keeping. It is the reason this series starts
now rather than when somebody gets around to it.

WHAT IT REFUSES TO SAY

No reliability verdict. Not a shortfall, not an all clear. The gauge is a BAR and never a dial,
at one hue and one intensity at every value, because a dial implies a red zone and a red zone
is a verdict this page does not get to publish. The length is the whole message.

WHAT IT SAYS INSTEAD

The size of what is not public. Per site large load metering is confidential in Texas, so
nobody outside ERCOT can say what any one data center drew. That gap is published as a fact
rather than filled with an estimate.

DEGRADING HONESTLY. A series that starts today has one record in it, and a page that needs
thirty to say anything is a page that lies for a month. Everything here is written to be true
at n=1 and to get richer, never to pretend. The trend blocks appear when there is a trend.
"""
from __future__ import annotations

import datetime as _dt
import html as _html
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numeral_lint
import beyond_panel                                              # noqa: E402
import queue_panel                                                # noqa: E402

READINGS = REPO_ROOT / "ledger" / "gridwatch" / "readings.jsonl"

# Rounding is a computation with a stated rule. Gigawatts to one decimal is a tenth of a
# gigawatt on a system whose peak is in the eighties, which is finer than any decision a reader
# makes from this page and coarser than the noise in a five minute telemetry feed.
GW_DP = 1
PCT_DP = 1


def load(path: Path = READINGS) -> list[dict]:
    """Every day the record holds, one per date, latest line wins.

    Append only is not write once: an incomplete day may be superseded by a complete one, and
    both lines stay on disk. The page shows what currently stands.
    """
    if not path.exists():
        return []
    by_date: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("date"):
            by_date[rec["date"]] = rec
    return [by_date[d] for d in sorted(by_date)]


# --------------------------------------------------------------------------- formatting
# THE RENDERER AND THE LINT DRAW FROM THESE SAME FUNCTIONS. That is what makes the numeral
# gate meaningful: there is no path by which a displayed figure and an authorised figure can
# disagree, because they are the same call.
def gw(mw) -> str | None:
    return None if mw is None else f"{round(float(mw) / 1000.0, GW_DP):,.1f}"


def pct(x) -> str | None:
    return None if x is None else f"{round(float(x), PCT_DP):,.1f}"


def share(x) -> str | None:
    """Shares carry two decimals, and the reason is Hydro.

    ERCOT's hydro fleet ran 745 MWh against a system total near 1.7 million on the first day
    collected. At one decimal that prints as 0.0, which reads as "none" and is wrong: the
    plants ran.

    THE RULE: two decimals, extended until a quantity that is not zero is not published as
    zero. Stated that way it is a computation with a reason rather than a taste, and it holds
    for a fuel a hundred times smaller than hydro without anybody revisiting it.
    """
    if x is None:
        return None
    v = float(x)
    dp = 2
    while dp < 6 and v != 0 and round(v, dp) == 0:
        dp += 1
    return f"{round(v, dp):,.{dp}f}"


def plural(n, one: str, many: str) -> str:
    """The word after the number, never the number. Keeps 'day(s)' off a published page."""
    try:
        return one if abs(float(str(n).replace(",", ""))) == 1 else many
    except (TypeError, ValueError):
        return many


def _residual_ceiling(load: list, fc: list) -> float | None:
    """The residual strip's symmetric ceiling, or None when there is no strip to draw.

    Factored out of the chart because the GUTTER has to know how wide "-2,500" is before the
    strip is drawn, and the alternative is this arithmetic written twice, which is one place
    for it to drift and produce a gutter sized for a label the chart does not print.
    """
    if not fc or len(fc) != len(load):
        return None
    errs = [fc[i] - load[i] for i in range(len(load))
            if isinstance(fc[i], (int, float)) and isinstance(load[i], (int, float))]
    if not errs:
        return None
    span = max(abs(v) for v in errs) or 1.0
    # A round ceiling so the label is a number a reader can hold, and never zero.
    return max(500.0, (int(span / 500) + 1) * 500.0)


def n0(x) -> str | None:
    return None if x is None else f"{round(float(x)):,}"


def ordinal_date(iso: str) -> str:
    """House style: month first, with the ordinal. August 10th, never 2026-08-10."""
    import datetime as _dt
    d = _dt.date.fromisoformat(iso)
    suf = "th" if 11 <= d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    return f"{d:%B} {d.day}{suf}, {d.year}"


def hour(he) -> str | None:
    """Hour ending 17 is the hour that ends at 5 pm, so it is the 4 to 5 pm hour."""
    if he is None:
        return None
    end = int(he) % 24
    start = (end - 1) % 24

    def clock(h):
        ap = "am" if h < 12 else "pm"
        return f"{(h % 12) or 12}{ap}"
    return f"{clock(start)} to {clock(end)}"


# --------------------------------------------------------------------------- computation
def figures(records: list[dict], queue_data: dict | None = None) -> dict:
    """Every number this page publishes, computed here, from the record.

    Nothing downstream computes. The renderer formats what this returns and the lint authorises
    what this returns, so a figure that is not in here cannot reach a reader.
    """
    live = [r for r in records if r.get("verified") and r.get("peak_load_mw") is not None]
    # THE QUEUE FIGURES TRAVEL IN `f`, NEVER READ FROM DISK BY authorised().
    #
    # They used to be loaded inside authorised(), which made that function impure and, worse,
    # made this module's self-test non-hermetic: it plants "8.9" and requires the gate to catch
    # it, while the live queue ledger holds a month at 8,926 MW that renders as exactly "8.9".
    # The planted numeral was therefore authorised by real data and the check passed while the
    # gate was doing nothing. That is the collision failure numeral_lint's own comment warns
    # about, reached from a different direction. Passing the data in lets the self-test hand
    # over an empty queue and get a real answer.
    f: dict = {
        "queue": queue_panel.figures(
            queue_data if queue_data is not None else queue_panel.load()),
        "days_held": len(records),
        "days_verified": len(live),
        "days_unverified": len(records) - len(live),
        "latest": None,
        "series": [],
        "trend": None,
        "accuracy": None,
    }
    if not live:
        return f

    last = live[-1]
    f["latest"] = {
        "date": last["date"],
        "peak_mw": last["peak_load_mw"],
        "peak_hour_ending": last.get("peak_hour_ending"),
        "min_mw": last["min_load_mw"],
        "min_hour_ending": last.get("min_hour_ending"),
        "mean_mw": last["mean_load_mw"],
        "energy_mwh": last.get("energy_mwh"),
        "load_factor": last.get("load_factor"),
        "capacity_at_peak_mw": last.get("capacity_at_peak_mw"),
        "reserve_at_peak_mw": last.get("reserve_at_peak_mw"),
        "forecast_peak_mw": last.get("forecast_peak_mw"),
        "peak_forecast_error_mw": last.get("peak_forecast_error_mw"),
        "reconciliation_pct": last.get("generation_load_gap_pct"),
        "load_mw": last.get("load_mw") or [],
        "day_ahead_forecast_mw": last.get("day_ahead_forecast_mw") or [],
        "hour_ending": last.get("hour_ending") or [],
        "fuel_energy_mwh": last.get("fuel_energy_mwh") or {},
        # ERCOT's own lastUpdated stamp on the document the reading came from. The page shows
        # how old it is, counted in the reader's browser from this value and nothing else.
        "ercot_stamp": last.get("ercot_stamp"),
    }

    # The reserve bar. Load as a share of the capacity ERCOT had committed at that hour. It is
    # a length and nothing else: no threshold, no band, no colour that changes.
    cap = last.get("capacity_at_peak_mw")
    if cap:
        f["latest"]["load_share_of_capacity_pct"] = round(
            last["peak_load_mw"] / cap * 100.0, PCT_DP)

    f["series"] = [{"date": r["date"], "peak_mw": r["peak_load_mw"],
                    "min_mw": r["min_load_mw"], "load_factor": r.get("load_factor")}
                   for r in live]

    # THE TREND BLOCK ONLY EXISTS WHEN THERE IS A TREND. Two points is a line through noise,
    # not a finding. Fourteen days is the shortest window in which a weekday and weekend
    # pattern has repeated twice, which is the least that can be called a shape.
    if len(live) >= 14:
        half = len(live) // 2
        early, late = live[:half], live[len(live) - half:]

        def mean(rows, key):
            vals = [r[key] for r in rows if isinstance(r.get(key), (int, float))]
            return sum(vals) / len(vals) if vals else None
        lf0, lf1 = mean(early, "load_factor"), mean(late, "load_factor")
        tr0, tr1 = mean(early, "min_load_mw"), mean(late, "min_load_mw")
        pk0, pk1 = mean(early, "peak_load_mw"), mean(late, "peak_load_mw")
        f["trend"] = {
            "window_days": len(live),
            "half_days": half,
            "load_factor_early": round(lf0, 4) if lf0 else None,
            "load_factor_late": round(lf1, 4) if lf1 else None,
            "trough_change_mw": round(tr1 - tr0, 1) if tr0 and tr1 else None,
            "peak_change_mw": round(pk1 - pk0, 1) if pk0 and pk1 else None,
        }

    # ERCOT's model against ERCOT's telemetry, across every day held. Ours to compute, never
    # ours to grade: the number is what it is and it is published whichever way it falls.
    errs = [abs(r["peak_forecast_error_mw"]) for r in live
            if isinstance(r.get("peak_forecast_error_mw"), (int, float))]
    if errs:
        pk = [r["peak_load_mw"] for r in live
              if isinstance(r.get("peak_forecast_error_mw"), (int, float))]
        f["accuracy"] = {
            "days": len(errs),
            "mean_abs_peak_error_mw": round(sum(errs) / len(errs), 1),
            "mean_abs_peak_error_pct": round(
                sum(e / p for e, p in zip(errs, pk)) / len(errs) * 100.0, 2),
            "worst_mw": round(max(errs), 1),
        }
    return f


# --------------------------------------------------------------------------- the chart
def load_shape_svg(latest: dict) -> str:
    """The day, drawn, with the two things a reader came for marked on it.

    THE Y AXIS STARTS AT ZERO AND STAYS THERE. A truncated axis makes an ordinary Tuesday
    look like a crisis, and the true finding here is the opposite one: ERCOT's load never
    falls much below three quarters of its peak. Exaggerating that with a drawing would be
    arguing against our own measurement.

    WHAT WAS WRONG WITH IT ANYWAY, measured rather than felt. On a real day the load runs
    60,462 to 88,143 MW against a 100,000 ceiling, so **the entire story occupied 27.7% of
    the canvas and 60.5% of it was a featureless block below the trough.** Worse, the day
    ahead forecast missed the peak by 432 MW, which is half a percent, which at true scale
    is about one pixel. The dashed forecast line was drawn exactly on top of the measured
    one and carried no information at all while looking like it did. Honest and unreadable
    is still unreadable.

    Three changes, none of which touch the scale.

    THE PEAK AND THE TROUGH ARE MARKED AND LABELLED where they happen. A reader gets the two
    magnitudes and the two hours without decoding an axis, and they sit in the empty upper
    field rather than in a table somewhere else on the page.

    THE MISS GETS ITS OWN PANEL, at its own scale, said so in words. A residual strip under
    the main chart is the standard way to show a small difference without distorting the
    thing it is a difference from. The main chart keeps the truthful shape; the strip
    answers "by how much, and when". Its scale is stated on it, so nobody reads the two as
    the same axis.

    THE FILL FADES DOWNWARD. That is not a severity ramp and carries no value meaning. The
    grid watch's no-ramp rule is about the capacity gauge, where colour would imply a red
    zone this page does not get to publish. Here the fade separates a filled area from the
    ground under it, and the line on top carries the reading.
    """
    load = [v for v in latest["load_mw"]]
    if not any(isinstance(v, (int, float)) for v in load):
        return ""
    fc = latest["day_ahead_forecast_mw"] or []
    # THE LEFT GUTTER HOLDS THE WIDEST LABEL AT THE LARGEST PHONE TYPE SIZE, and that is the
    # whole reason it is 108 rather than the 52 it used to be.
    #
    # WHAT 52 SHIPPED. The axis labels are right anchored eight units inside this gutter, and
    # the type steps up to 27 user units on a phone so the glyphs clear ten CSS pixels once the
    # drawing is scaled down. Six characters of mono at 27 units is about 97, which did not fit
    # in 44, so the residual axis was cut on every phone. It did not read as a cut. It read as
    # "500", because the part that fell off the left edge was "2,". A published figure showing a
    # different number from the one computed is the one failure this project cannot have, so
    # this is a correctness fix wearing a layout fix's clothes.
    #
    # The geometry is Python and the type size is a CSS breakpoint, so neither can see the
    # other. The gutter is therefore sized for the worst case the stylesheet can produce, and
    # `tests/responsive.mjs` measures the rendered glyph boxes against the drawing rather than
    # trusting this arithmetic.
    # `pad_t` holds the unit caption ABOVE the top gridline label rather than on top of it.
    # At 16 the caption's baseline sat five units above the plot and the topmost axis number
    # sat four below it, which is fine at eleven point type and prints "GW" through "100" at
    # twenty seven.
    w, pad_t = 720.0, 44.0
    # The largest `.loadshape .ax` step in theme.py, in user units. If that step changes, this
    # changes with it, and the test catches the pair going out of step.
    ax_max_px = 27.0
    # A MONO ADVANCE, ROUNDED UP RATHER THAN AVERAGED. This was 0.62, which is about right for
    # the face this site serves and is not a bound: a fallback mono, or a face that has not
    # swapped in yet, sets wider. 0.66 covers the common Linux fallbacks with room, and the
    # cost of being generous is a few units of gutter nobody will notice.
    est = lambda s: 0.66 * ax_max_px * len(s)
    # `gap` and `res_h` are sized on the same principle as the gutter. The residual strip
    # stacks three captions down the gutter, one at each end and the unit in the middle, so
    # the strip's HALF HEIGHT is the space between them. At 62 that was 31 units for a caption
    # 27 units tall, which stopped being enough the moment the type stepped up for phones.
    main_h, gap, res_h, pad_b = 210.0, 48.0, 86.0, 24.0
    h = pad_t + main_h + gap + res_h + pad_b
    vals = [v for v in load if isinstance(v, (int, float))]
    top = max(vals + [v for v in fc if isinstance(v, (int, float))])
    ceil = (int(top / 20000) + 1) * 20000.0
    n = len(load)

    # THE GUTTER IS SIZED FROM THE LABELS IT HAS TO HOLD.
    #
    # It was 108, a constant, and 108 was right for the labels that existed when it was
    # measured. The residual strip's ceiling moves with the data, and the day it reached 2,500
    # the negative label became six characters, which needs 100.4 units of the 100 the gutter
    # leaves. It rendered correctly here and was CUT ON THE CI RUNNER, because the margin was
    # under half a unit and the two machines do not have the same fonts. The runner was right.
    # A reader whose web font has not swapped in yet is looking at the runner's render.
    #
    # This is the same fault as the one in GATE_LESSONS 24, one level up. That one was type
    # size in CSS and geometry in Python with nothing able to see the pair. This is the pair
    # being visible and the gutter still being a number typed once, against labels that change
    # daily. So it is computed from every string that gets drawn into it.
    rceil = _residual_ceiling(load, fc)
    gutter = [str(int(ceil * k / 4 / 1000)) for k in range(5)] + ["GW", "MW"]
    if rceil is not None:
        gutter += [n0(rceil), "-" + n0(rceil)]
    # 8 is the gap the labels are anchored back from the plot; 6 more so a face wider than the
    # estimate still lands inside the drawing rather than one unit outside it.
    pad_l = round(max(est(s) for s in gutter) + 8 + 6, 1)

    plot_w = w - pad_l - 12

    def x(i):
        return round(pad_l + (i / max(n - 1, 1)) * plot_w, 2)

    def y(v):
        return round(pad_t + main_h - (v / ceil) * main_h, 2)

    pts = [(x(i), y(v)) for i, v in enumerate(load) if isinstance(v, (int, float))]
    area = (f'M{pts[0][0]},{y(0)} ' + " ".join(f"L{a},{b}" for a, b in pts) +
            f' L{pts[-1][0]},{y(0)} Z')
    line = "M" + " L".join(f"{a},{b}" for a, b in pts)
    fpts = [(x(i), y(v)) for i, v in enumerate(fc) if isinstance(v, (int, float))]
    fline = ("M" + " L".join(f"{a},{b}" for a, b in fpts)) if fpts else ""

    grid = "".join(
        f'<line class="g" x1="{pad_l}" x2="{w - 12}" y1="{y(v)}" y2="{y(v)}"/>'
        f'<text class="ax" x="{pad_l - 8}" y="{y(v) + 4}" text-anchor="end">'
        f'{int(v / 1000)}</text>'
        for v in [ceil * k / 4 for k in range(5)])
    # ANCHORED TO THE ENDS, NOT CENTRED ON THEM. A centered label at x=0 puts half its width
    # outside the drawing, and at the right edge the same thing clipped "midnight" to "midni".
    ticks = "".join(
        f'<text class="ax" x="{x(i)}" y="{pad_t + main_h + 15}" text-anchor="{anchor}">{lab}</text>'
        for i, lab, anchor in [(0, "midnight", "start"), (n // 2, "noon", "middle"),
                               (n - 1, "midnight", "end")]
        if n > 2)

    # THE PEAK AND THE TROUGH, found in the same series the line is drawn from rather than
    # read off a field somewhere else, so the dot cannot land away from the bend it names.
    marks = ""
    idx = [i for i, v in enumerate(load) if isinstance(v, (int, float))]
    if idx:
        hi = max(idx, key=lambda i: load[i])
        lo = min(idx, key=lambda i: load[i])
        for i, tag, dy, anchor in ((hi, "peak", -14.0, "middle"), (lo, "trough", 22.0, "middle")):
            px, py = x(i), y(load[i])
            # CLAMPED BY THE LABEL'S OWN WIDTH, not by a fixed inset. These callouts are long
            # sentences, about 340 units at the phone type size, and a middle anchored label
            # that wide needs half of itself either side of the point it names. The old clamp
            # allowed the center anywhere from 86 to 674, so on a phone the trough callout ran
            # off the left edge and sat across the axis numbers.
            label = f"{gw(load[i])} GW at {hour(i + 1)}"
            # The left bound is the GUTTER, not the canvas edge. Clamping to zero kept the
            # callout on the drawing and laid it straight across the axis numbers, which is
            # legible in neither direction.
            half = est(label) / 2.0
            lo_x, hi_x = pad_l + half, w - half
            lx = (pad_l + (w - pad_l) / 2.0 if lo_x > hi_x else min(max(px, lo_x), hi_x))
            marks += (f'<circle class="mk" cx="{px}" cy="{py}" r="3.5"/>'
                      f'<text class="ax mklab" x="{lx}" y="{round(py + dy, 2)}" '
                      f'text-anchor="{anchor}">{label}</text>')

    # THE RESIDUAL STRIP. Forecast minus measured, hour by hour, on a scale of its own.
    res = ""
    if rceil is not None:
        errs = [(i, fc[i] - load[i]) for i in range(n)
                if isinstance(fc[i], (int, float)) and isinstance(load[i], (int, float))]
        if errs:
            mid = pad_t + main_h + gap + res_h / 2

            def ry(v):
                return round(mid - (v / rceil) * (res_h / 2), 2)

            bars = "".join(
                f'<line class="res" x1="{x(i)}" x2="{x(i)}" y1="{mid}" y2="{ry(v)}"/>'
                for i, v in errs)
            res = (f'<line class="zero" x1="{pad_l}" x2="{w - 12}" y1="{mid}" y2="{mid}"/>'
                   f'{bars}'
                   f'<text class="ax" x="{pad_l - 8}" y="{ry(rceil) + 4}" '
                   f'text-anchor="end">{n0(rceil)}</text>'
                   f'<text class="ax" x="{pad_l - 8}" y="{ry(-rceil) + 4}" '
                   f'text-anchor="end">-{n0(rceil)}</text>'
                   f'<text class="ax unit" x="{pad_l - 8}" y="{round(mid + 4, 2)}" '
                   f'text-anchor="end">MW</text>')

    fseg = (f'<path class="fc" d="{fline}"/>' if fline else "")

    # THE READOUT. Every string a reader can scrub to is built here, by the same formatters the
    # rest of the page uses, and shipped as data. The browser only chooses which one to show,
    # so the hour by hour readout can never print a figure this module did not compute.
    texts = []
    for i in range(n):
        v = load[i]
        if not isinstance(v, (int, float)):
            texts.append(f"{hour(i + 1)}, no reading")
            continue
        t = f"{hour(i + 1)}, measured {gw(v)} GW"
        fv = fc[i] if i < len(fc) else None
        if isinstance(fv, (int, float)):
            miss = n0(abs(fv - v))
            t += (f", ERCOT forecast {gw(fv)} GW, "
                  + ("on the mark" if miss == "0" else
                     f"{'high' if fv > v else 'low'} by {miss} MW"))
        texts.append(t)
    hi_i = max(idx, key=lambda i: load[i]) if idx else 0
    scrub = _scrub_attr({
        "x0": x(0), "dx": round(plot_w / max(n - 1, 1), 4),
        "y": [y(v) if isinstance(v, (int, float)) else None for v in load],
        "t": texts, "i0": hi_i})
    # The crosshair runs through BOTH panels, so the hour a reader lands on shows its miss in
    # the strip below as well as its reading above. It is invisible until a reader asks for it.
    xh_bottom = pad_t + main_h + gap + res_h if rceil is not None else pad_t + main_h
    cross = (f'<line class="xh" x1="{x(0)}" x2="{x(0)}" y1="{pad_t}" y2="{xh_bottom}"/>'
             f'<circle class="xd" cx="{x(0)}" cy="{pad_t}" r="4"/>')
    # The replay. One pass of a playhead from midnight to midnight as the trace is drawn, so the
    # chart arrives as a day being read rather than a picture being shown. It plays once.
    sweep = (f'<line class="sweep" x1="{pad_l}" x2="{pad_l}" y1="{pad_t}" '
             f'y2="{pad_t + main_h}" style="--sweep:{round(plot_w, 2)}px"/>')
    return f"""<figure class="shape" data-scrub="{scrub}"
     data-scrub-label="Hour by hour readout of the day. Arrow keys step through the hours.">
<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img" class="loadshape"
     aria-label="Measured ERCOT demand hour by hour against ERCOT's day ahead forecast, with
     the forecast error shown separately below.">
  <defs><linearGradient id="lsfill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="var(--accent-deep)" stop-opacity=".42"/>
    <stop offset="1" stop-color="var(--accent-deep)" stop-opacity=".06"/>
  </linearGradient></defs>
  {grid}
  <g class="trace">
  <path class="area" fill="url(#lsfill)" d="{area}"/>
  {fseg}
  <path class="line" d="{line}"/>
  </g>
  {sweep}
  {marks}
  {ticks}
  <text class="ax unit" x="4" y="{pad_t - 8}" text-anchor="start">GW</text>
  <g class="rtrace">{res}</g>
  {cross}
</svg>
<p class="scrubout" aria-live="off"></p>
<figcaption>Measured demand, peak and trough marked. The dashed line is ERCOT's forecast.
It sits close enough to overlap. The scale starts at zero, so the flatness is real. The strip
below is forecast minus measured, scaled separately because a miss is one pixel up here.
</figcaption></figure>"""


def reserve_bar(latest: dict) -> str:
    """A BAR AND NEVER A DIAL. One hue, one intensity, at every value.

    A dial has a red zone. A red zone is a verdict, and a verdict is the one thing this page has
    promised never to publish, because a unit trip can produce an emergency on a day the numbers
    looked comfortable. So the fill is the same color at ninety percent as at forty, and the
    length carries the entire message.
    """
    share = latest.get("load_share_of_capacity_pct")
    if share is None:
        return ""
    return f"""<div class="bar" role="img"
     aria-label="Demand at the daily peak reached {pct(share)} percent of the capacity ERCOT
     had committed for that hour.">
  <div class="fill" style="width:{min(float(share), 100.0):.1f}%"></div>
</div>
<p class="barnote">Demand at the peak hour reached <strong class="num">{pct(share)}%</strong>
of the capacity ERCOT had committed for it. One color at every value on purpose. This is a
measurement and not a judgement about whether the grid was comfortable.</p>"""


def _esc(t) -> str:
    """Fuel names come from ERCOT and are printed, so they are escaped like any other
    external string. None of today's names need it, which is exactly when this stops
    being done and starts being assumed."""
    return _html.escape(str(t), quote=True)


def _scrub_attr(obj) -> str:
    """A readout's data, as an attribute. Escaped like any string that reaches markup."""
    return _html.escape(json.dumps(obj, separators=(",", ":")), quote=True)


def _stamp(raw) -> tuple[str, str] | None:
    """ERCOT's lastUpdated stamp as (ISO 8601 instant, ISO date), or None if it will not parse.

    ERCOT writes it as `2026-12-04 04:07:01-0600`. A browser parses the ISO form and not that
    one, and a stamp that does not parse is left off the page rather than guessed at.
    """
    if not raw:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S%z", "%Y-%m-%dT%H:%M:%S%z"):
        try:
            t = _dt.datetime.strptime(str(raw).strip(), fmt)
        except ValueError:
            continue
        return t.isoformat(), t.date().isoformat()
    return None


def _next_reading(L: dict) -> str:
    """The date the next settled day is due, which the live strip prints and the gate
    authorises. One function so the two can never compute it differently."""
    return (_dt.date.fromisoformat(L["date"]) + _dt.timedelta(days=2)).isoformat()


def _stale_after(L: dict) -> str:
    """The instant after which the reading on this page is overdue: the end of the day the
    next one is due, in Texas time. Past it, the page stops animating its live marks. The
    page has no way to fetch a newer reading, so the honest thing a pulse can do is stop."""
    nxt = _dt.date.fromisoformat(_next_reading(L))
    try:
        from zoneinfo import ZoneInfo                                # noqa: PLC0415
        tz = ZoneInfo("America/Chicago")
    except Exception:                                                # noqa: BLE001
        tz = _dt.timezone(_dt.timedelta(hours=-6))
    return _dt.datetime(nxt.year, nxt.month, nxt.day, 23, 59, 59, tzinfo=tz).isoformat()


# THE RECORD STRIP'S WINDOW. A year of days is the longest span that still draws each day as a
# distinct mark at phone width, and the strip names the first date it draws, so the window is
# stated on the page rather than implied.
STRIP_DAYS = 365
# The same floor the trend uses, for the same reason: fewer days than this is a row of marks,
# not a record a reader can see the shape of.
STRIP_MIN_DAYS = 14


def strip_frame(f: dict) -> dict | None:
    """Everything the record strip draws and prints, computed once, for the renderer and the
    numeral gate alike. None when the record is too short to earn the strip."""
    series = f.get("series") or []
    if len(series) < STRIP_MIN_DAYS:
        return None
    last = _dt.date.fromisoformat(series[-1]["date"])
    first = max(_dt.date.fromisoformat(series[0]["date"]),
                last - _dt.timedelta(days=STRIP_DAYS - 1))
    by_date = {r["date"]: r for r in series}
    days = [first + _dt.timedelta(days=k) for k in range((last - first).days + 1)]
    held = [by_date.get(d.isoformat()) for d in days]
    top = max(r["peak_mw"] for r in held if r)
    # The same rounding rule as the day's chart: a ceiling a reader can hold, from zero.
    ceil = (int(top / 20000) + 1) * 20000.0
    return {"first": first.isoformat(), "last": last.isoformat(), "held": held,
            "ceil": ceil, "ceil_gw": str(int(ceil / 1000)),
            "missing": sum(1 for r in held if not r)}


def record_strip(f: dict) -> str:
    """EVERY SETTLED DAY HELD, AS ONE ROW OF MARKS, the newest lit at the right hand end.

    The page published one day and held a hundred, and nothing on it showed the hundred. A
    status page earns its sense of a living system from exactly this: a row of days, the latest
    still warm, and a visible slot where a day is missing. So each settled day is one mark from
    its trough to its peak, on a scale from ZERO, the same rule as the day's chart, because a
    strip that started at the lowest trough would make an ordinary week look like a swing.

    One hue for every day held, at one intensity. The newest is drawn brighter because it is
    the newest, not because of its value. A day with no settled reading is an empty slot at
    the baseline, placed by DATE rather than by count, so a missed day reads as missed instead
    of the row quietly closing up around it.
    """
    fr = strip_frame(f)
    if not fr:
        return ""
    held = fr["held"]
    ndays = len(held)
    w, pad_t, plot_h, pad_b = 720.0, 14.0, 84.0, 4.0
    h = pad_t + plot_h + pad_b
    slot = w / ndays
    bw = round(max(min(slot * 0.62, 9.0), 1.0), 2)

    # A TENTH OF A UNIT. The strip carries a mark per day for up to a year, so its bytes grow
    # with the record, and a tenth of a unit is under a pixel at every width this renders at.
    def x(k):
        return round((k + 0.5) * slot, 1)

    def y(v):
        return round(pad_t + plot_h - (v / fr["ceil"]) * plot_h, 1)

    base = y(0)
    bars = "".join(f"M{x(k)},{y(r['peak_mw'])}V{y(r['min_mw'])}"
                   for k, r in enumerate(held[:-1]) if r)
    miss = "".join(f"M{x(k)},{base}V{round(base - 7, 2)}"
                   for k, r in enumerate(held) if not r)
    now = held[-1]
    kx, py, ty = x(ndays - 1), y(now["peak_mw"]), y(now["min_mw"])
    scrub = _scrub_attr({
        "x0": x(0), "dx": round(slot, 4), "d0": fr["first"], "i0": ndays - 1,
        "y": [y(r["peak_mw"]) if r else base for r in held],
        # One string rather than a list of pairs. Every quote in an attribute ships as six
        # bytes, and a pair of quoted figures per day was most of this strip's weight.
        "v": "|".join(f'{gw(r["min_mw"])} {gw(r["peak_mw"])}' if r else "" for r in held)})
    missnote = (" An empty slot at the baseline is a day with no settled reading."
                if fr["missing"] else "")
    return f"""<figure class="hstrip" data-scrub="{scrub}"
     data-scrub-label="Every settled day held. Arrow keys step through the days.">
<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img"
     aria-label="Every settled day held, each drawn from its trough to its peak on a scale from
     zero, newest at the right.">
  <line class="hg hc" x1="0" x2="{w:.0f}" y1="{pad_t}" y2="{pad_t}"/>
  <line class="hg" x1="0" x2="{w:.0f}" y1="{base}" y2="{base}"/>
  <g class="hdraw">
  <path class="hb" stroke-width="{bw}" d="{bars}"/>
  {f'<path class="hmiss" d="{miss}"/>' if miss else ''}
  </g>
  <g class="hnowg">
  <line class="hnow" stroke-width="{bw}" x1="{kx}" x2="{kx}" y1="{py}" y2="{ty}"/>
  <circle class="hhalo" cx="{kx}" cy="{py}" r="4"/>
  <circle class="hdot" cx="{kx}" cy="{py}" r="3"/>
  </g>
  <line class="xh" x1="{x(0)}" x2="{x(0)}" y1="{pad_t}" y2="{base}"/>
  <circle class="xd" cx="{x(0)}" cy="{base}" r="3.5"/>
</svg>
<div class="hsx" data-prose="data"><time datetime="{fr['first']}">{ordinal_date(fr['first'])}</time>
<time datetime="{fr['last']}">{ordinal_date(fr['last'])}</time></div>
<p class="scrubout" aria-live="off"></p>
<figcaption>Each mark is one settled day, trough to peak, on a scale from zero to
{fr['ceil_gw']} GW. The newest is lit.{missnote}</figcaption></figure>"""


# ------------------------------------------------------------------ the instrument furniture
def live_strip(f: dict, L: dict) -> str:
    """THE THING THAT SAYS THIS IS AN INSTRUMENT AND NOT AN ARTICLE.

    The page held a settled reading every day and read like an essay about one, because the
    only sign of a series was a date in a subtitle. A reader could not tell whether this was
    written once or is written every morning. So the state of the machine goes at the top, in
    the machine's own voice: what was read, when, how many readings are held, and when the
    next one lands.

    The dot is decoration with a job. It carries no value and no verdict, it only says the
    collector ran, and it stops moving for anyone who asked their system not to animate.
    """
    nxt = _next_reading(L)
    # HOW OLD THE READING IS, said honestly. The stamp is ERCOT's own, it ships in the page, and
    # the reader's browser counts the hours since it. Nothing here claims an update the page
    # does not get: the age grows until the next build replaces the reading, and once the next
    # one is overdue the pulse stops rather than going on suggesting a feed that has gone quiet.
    st = _stamp(L.get("ercot_stamp"))
    stamp = (f'<span class="livesep" aria-hidden="true"></span>\n'
             f'  <span>stamped by ERCOT <time class="liveage" datetime="{st[0]}" data-age>'
             f'{ordinal_date(st[1])}</time></span>\n  ' if st else "")
    return f"""<div class="livebar" data-prose="data" data-stale-after="{_stale_after(L)}">
  <span class="livedot" aria-hidden="true"></span>
  <span class="livenow"><strong>Settled</strong> {ordinal_date(L['date'])}</span>
  {stamp}<span class="livesep" aria-hidden="true"></span>
  <span><strong class="num">{n0(f['days_verified'])}</strong>
    {plural(f['days_verified'], 'day', 'days')} held</span>
  <span class="livesep" aria-hidden="true"></span>
  <span>next reading {ordinal_date(nxt)}</span>
</div>"""


def stat_strip(L: dict, lfpct: str | None, err_dir: str) -> str:
    """Six figures as a row of tiles, where a seven row table used to be.

    A TABLE IS THE LEAST DESIGNED WAY TO SHOW SIX NUMBERS. It gives every figure the same
    weight, spends a column on prose that explains each one, and reads as a spreadsheet
    pasted into a page. These are the day's vital signs and they should read like a panel.

    The unit sits under the figure rather than beside it, so the numbers align on a single
    optical line and a reader compares magnitudes without reading a word.
    """
    tiles = [
        ("Peak", gw(L["peak_mw"]), "GW", hour(L["peak_hour_ending"])),
        ("Trough", gw(L["min_mw"]), "GW", hour(L["min_hour_ending"])),
        ("Mean", gw(L["mean_mw"]), "GW", "across the day"),
    ]
    if lfpct:
        tiles.append(("Load factor", lfpct, "%", "mean over peak"))
    # WHICH WAY IT MISSED IS HALF THE FIGURE. A miss with no direction is a magnitude
    # a reader cannot use, and the page said so in a table column before this row existed.
    tiles.append(("Forecast miss", n0(L["peak_forecast_error_mw"]), "MW", err_dir))
    cells = "".join(
        f'<div class="stile"><span class="sk">{k}</span>'
        f'<span class="sv num">{v}<span class="su">{u}</span></span>'
        f'<span class="sn">{note}</span></div>'
        for k, v, u, note in tiles)
    return f'<div class="stiles" data-prose="data">{cells}</div>'


def fuel_bar(L: dict) -> str:
    """What served the load, as one bar rather than eight table rows.

    THE SHARES ARE THE STORY AND A TABLE HIDES THEM. Eight rows of MWh ask a reader to divide
    in their head to learn that gas served about half the day. One stacked bar says it before
    a word is read, and the figures stay on the page underneath rather than being replaced by
    the picture.

    STORAGE IS SIGNED AND IS NOT DRAWN. A negative value means batteries absorbed more than
    they returned, which is not a share of anything served, and giving it a segment would be
    drawing a quantity that did not exist. It keeps its figure in the list below.
    """
    fuel = L.get("fuel_energy_mwh") or {}
    served = sum(v for v in fuel.values() if isinstance(v, (int, float)) and v > 0)
    if not served:
        return ""
    rows = sorted(((k, v) for k, v in fuel.items() if isinstance(v, (int, float))),
                  key=lambda kv: -kv[1])
    segs, keys = [], []
    for i, (k, v) in enumerate([r for r in rows if r[1] > 0]):
        pcts = v / served * 100.0
        segs.append(f'<span class="fseg f{i}" style="width:{pcts:.2f}%" '
                    f'title="{_esc(k)}, {share(pcts)} percent"></span>')
        keys.append(f'<li><span class="fkey f{i}" aria-hidden="true"></span>'
                    f'<span class="fn">{_esc(k)}</span>'
                    f'<span class="fp num">{share(pcts)}%</span>'
                    f'<span class="fm num">{n0(v)}</span></li>')
    for k, v in rows:
        if v <= 0:
            keys.append(f'<li class="fneg"><span class="fkey fnone" aria-hidden="true"></span>'
                        f'<span class="fn">{_esc(k)}</span>'
                        f'<span class="fp">charging</span>'
                        f'<span class="fm num">{n0(v)}</span></li>')
    return f"""<div class="fuelbar" role="img"
     aria-label="What served the load, by share of energy generated.">{''.join(segs)}</div>
<ul class="fuelkey" data-prose="data">{''.join(keys)}</ul>
<p class="funit" data-prose="data">Share of generation, then megawatt hours.</p>"""


# --------------------------------------------------------------------------- the live layer
#
# WHAT MAKES AN INSTRUMENT FEEL ALIVE, AND WHAT THIS PAGE IS ALLOWED TO BORROW OF IT.
#
# The status pages and operator consoles that read as live systems share a short list: a row of
# recent intervals with the newest still warm, a freshness stamp that visibly ages, a cursor
# that reads any point back to you, and drawings that arrive as if being written rather than
# printed. Every one of those can be done honestly from data already on this page, so all of
# them are here.
#
# THE TWO THAT ARE NOT, and why.
#
#   COUNT-UP NUMBERS. A figure that rolls from zero to 56.8 shows a reader fifty numbers this
#   module never computed, on the one page whose promise is that every numeral was. The tiles
#   arrive by fading in, and the figure is the figure from its first frame.
#
#   SPARKLINES IN THE TILES. A sparkline in a tile that size only shows anything when its axis
#   is cut to the data's own range, and a cut axis is exactly what the load shape's docstring
#   refuses: it turns an ordinary week into a swing. The record strip carries the series instead,
#   from zero, at a width where zero still leaves the days legible.
#
# THE MOTION RULE IS THE STAGE'S RULE (see waterwatch_page). Every animation runs FROM a hidden
# state TO the resting one, with `backwards` fill, keyed on the `.in` class the shell's observer
# adds. Script off, observer dead or animation unsupported, and nothing is hidden. All of it,
# the ambient pulses included, sits inside `prefers-reduced-motion: no-preference`, so a reader
# who asked for stillness gets none of it rather than a faster version. The `scale` property is
# used rather than `transform` wherever an element already carries a transform of its own.
#
# NO SEVERITY RAMP ANYWHERE IN IT. The capacity bar grows to its length at its one colour and
# stops. Nothing changes hue or intensity with a value.
LIVE_CSS = """
.livebar{position:relative}
.livebar::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;opacity:0;
  pointer-events:none;background:linear-gradient(90deg,transparent,
  color-mix(in srgb,var(--accent) 70%,transparent),transparent) no-repeat;
  background-size:20% 100%;background-position:-30% 0}
.liveage{font-variant-numeric:tabular-nums}
.daily.stale .livedot{animation:none;background:transparent;box-shadow:inset 0 0 0 1.5px var(--ink-mute)}
.hstrip{margin:0 0 1.4rem}
.hstrip svg,.shape svg{touch-action:pan-y}
.hstrip svg{width:100%;height:auto;display:block;overflow:visible;cursor:crosshair}
.hstrip .hb{fill:none;stroke:var(--accent-deep);stroke-linecap:butt}
.hstrip .hmiss{fill:none;stroke:var(--rule-strong);stroke-width:1;vector-effect:non-scaling-stroke}
.hstrip .hg{stroke:var(--rule);stroke-width:1;vector-effect:non-scaling-stroke}
.hstrip .hg.hc{stroke-dasharray:2 4}
.hstrip .hnow{stroke:var(--accent);stroke-linecap:butt}
.hstrip .hdot{fill:var(--accent);stroke:var(--bg);stroke-width:1.5;vector-effect:non-scaling-stroke}
.hstrip .hhalo{fill:none;stroke:var(--accent);stroke-width:1.5;vector-effect:non-scaling-stroke;
  opacity:0;transform-box:fill-box;transform-origin:center}
.hsx{display:flex;justify-content:space-between;gap:1rem;margin:.45rem 0 0;font-family:var(--mono);
  font-size:var(--s-2);letter-spacing:.06em;color:var(--ink-mute);font-variant-numeric:tabular-nums}
.loadshape{cursor:crosshair}
.loadshape .sweep{stroke:var(--ink-bright);stroke-width:1;vector-effect:non-scaling-stroke;opacity:0}
[data-scrub]{border-radius:var(--radius)}
[data-scrub]:focus{outline:none}
[data-scrub]:focus-visible{outline:2px solid var(--accent);outline-offset:6px}
[data-scrub] .xh{stroke:var(--ink-bright);stroke-width:1;stroke-dasharray:2 3;
  vector-effect:non-scaling-stroke;opacity:0;pointer-events:none}
[data-scrub] .xd{fill:var(--ink-bright);stroke:var(--bg);stroke-width:1.5;
  vector-effect:non-scaling-stroke;opacity:0;pointer-events:none}
[data-scrub].scrubbing .xh{opacity:.6}
[data-scrub].scrubbing .xd{opacity:1}
.scrubout{margin:.5rem 0 0;font-family:var(--mono);font-size:var(--s-1);line-height:1.5;
  color:var(--ink-mute);font-variant-numeric:tabular-nums;max-width:none}
html.js .scrubout{min-height:3em}
@media (min-width:48rem){html.js .scrubout{min-height:1.5em}}
.scrubout:empty{margin:0}
[data-scrub].scrubbing .scrubout{color:var(--ink-bright)}
.scrubout:not(:empty)::before{content:"";display:inline-block;width:.42rem;height:.42rem;
  border-radius:50%;background:var(--accent);margin-right:.6rem;vertical-align:.08em;opacity:.45}
[data-scrub].scrubbing .scrubout::before{opacity:1}
.bar .fill,.fseg{transform-origin:0 50%}
@media (prefers-reduced-motion:no-preference){
  .daily.in .loadshape .trace,.daily.in .loadshape .rtrace,.daily.in .hstrip .hdraw{
    animation:gwwipe 1.6s cubic-bezier(.45,.05,.2,1) .15s backwards}
  .daily.in .hstrip .hdraw{animation-duration:1.15s}
  .daily.in .loadshape .rtrace{animation-delay:.4s}
  .daily.in .loadshape .sweep{animation:gwsweep 1.6s cubic-bezier(.45,.05,.2,1) .15s backwards}
  .daily.in .loadshape .mk,.daily.in .loadshape .mklab{animation:gwfade .5s ease-out 1.45s backwards}
  .daily.in .hstrip .hnowg{animation:gwfade .45s ease-out 1.1s backwards}
  .daily.in .hstrip .hhalo{animation:gwhalo 2.6s ease-out 1.6s 6}
  .daily.in .livebar::after{animation:gwscan 7s linear 1s 3}
  .daily.stale .hhalo,.daily.stale .livebar::after{animation:none}
  .daily.in .stile{animation:gwrise .6s cubic-bezier(.2,.7,.2,1) .2s backwards}
  .daily.in .stile:nth-child(2){animation-delay:.28s}
  .daily.in .stile:nth-child(3){animation-delay:.36s}
  .daily.in .stile:nth-child(4){animation-delay:.44s}
  .daily.in .stile:nth-child(5){animation-delay:.52s}
  .daily.in .stile:nth-child(6){animation-delay:.6s}
  .daily.in .bar .fill{animation:gwgrow 1.1s cubic-bezier(.16,1,.3,1) .25s backwards}
  .daily.in .fseg{animation:gwgrow .7s cubic-bezier(.16,1,.3,1) .3s backwards}
  .daily.in .fseg:nth-child(2){animation-delay:.38s}
  .daily.in .fseg:nth-child(3){animation-delay:.46s}
  .daily.in .fseg:nth-child(4){animation-delay:.54s}
  .daily.in .fseg:nth-child(5){animation-delay:.62s}
  .daily.in .fseg:nth-child(n+6){animation-delay:.7s}
}
@keyframes gwwipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes gwsweep{0%{opacity:.75;transform:translateX(0)}88%{opacity:.75}
  100%{opacity:0;transform:translateX(var(--sweep))}}
@keyframes gwfade{from{opacity:0}}
@keyframes gwhalo{0%{opacity:.85;transform:scale(1)}100%{opacity:0;transform:scale(3.4)}}
@keyframes gwscan{0%{opacity:1;background-position:-30% 0}100%{opacity:1;background-position:130% 0}}
@keyframes gwrise{from{opacity:0;transform:translateY(8px)}}
@keyframes gwgrow{from{scale:0 1}}
"""

# THE SCRIPT IS PRESENTATION ONLY. It reads what the page already carries, a stamp in a
# `datetime` and the readout strings in `data-scrub`, and it fetches nothing. It does three
# things: ages the ERCOT stamp once a minute, stops the live marks once the next reading is
# overdue, and moves a cursor across the two drawings by pointer or arrow key. Every figure it
# prints was formatted by this module, except the stamp's age, which is counted from the stamp.
# The one string it composes is the strip's date, from the strip's first date plus the day's
# position, in the same house form `ordinal_date` writes.
LIVE_JS = r"""(function(){
var MO=['January','February','March','April','May','June','July','August','September','October','November','December'];
function ord(n){var t=n%100;return n+((t>10&&t<14)?'th':({1:'st',2:'nd',3:'rd'})[n%10]||'th');}
function day(iso,k){var p=iso.split('-'),d=new Date(Date.UTC(+p[0],+p[1]-1,+p[2]+k));
  return MO[d.getUTCMonth()]+' '+ord(d.getUTCDate())+', '+d.getUTCFullYear();}
function many(n,a,b){return n+' '+(n===1?a:b)+' ago';}
var bar=document.querySelector('.livebar[data-stale-after]');
if(bar){
  var sec=bar.closest('section'),tm=bar.querySelector('time[data-age]'),
      due=Date.parse(bar.getAttribute('data-stale-after'));
  if(tm)tm.title=tm.textContent;
  var tick=function(){
    var now=Date.now();
    if(sec&&!isNaN(due))sec.classList.toggle('stale',now>due);
    if(!tm)return;
    var at=Date.parse(tm.getAttribute('datetime'));if(isNaN(at))return;
    var m=Math.max(0,Math.floor((now-at)/60000));
    tm.textContent=m<1?'moments ago':m<60?many(m,'minute','minutes'):
      m<2880?many(Math.floor(m/60),'hour','hours'):many(Math.floor(m/1440),'day','days');
  };
  tick();setInterval(tick,60000);
}
Array.prototype.forEach.call(document.querySelectorAll('[data-scrub]'),function(fig){
  var P;try{P=JSON.parse(fig.getAttribute('data-scrub'));}catch(e){return;}
  var svg=fig.querySelector('svg'),out=fig.querySelector('.scrubout'),
      xh=svg&&svg.querySelector('.xh'),xd=svg&&svg.querySelector('.xd');
  if(!svg||!out||!xh||!xd||!P.y||!P.y.length)return;
  var n=P.y.length,W=svg.viewBox.baseVal.width,cur=-1;
  var V=P.t?null:String(P.v||'').split('|');
  function text(i){if(P.t)return P.t[i];var v=V[i]?V[i].split(' '):null;
    return day(P.d0,i)+(v?', trough '+v[0]+' GW, peak '+v[1]+' GW':', no settled reading');}
  function show(i,spoken){i=Math.max(0,Math.min(n-1,i));if(i===cur&&!spoken)return;cur=i;
    var x=P.x0+i*P.dx;xh.setAttribute('x1',x);xh.setAttribute('x2',x);xd.setAttribute('cx',x);
    if(P.y[i]==null){xd.style.visibility='hidden';}else{xd.style.visibility='';xd.setAttribute('cy',P.y[i]);}
    fig.classList.add('scrubbing');out.setAttribute('aria-live',spoken?'polite':'off');out.textContent=text(i);}
  function rest(){fig.classList.remove('scrubbing');cur=-1;out.setAttribute('aria-live','off');out.textContent=text(P.i0);}
  function at(e){var r=svg.getBoundingClientRect();return Math.round(((e.clientX-r.left)/r.width*W-P.x0)/P.dx);}
  svg.addEventListener('pointermove',function(e){show(at(e),false);});
  svg.addEventListener('pointerdown',function(e){show(at(e),false);});
  svg.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'&&document.activeElement!==fig)rest();});
  fig.tabIndex=0;fig.setAttribute('role','group');
  fig.setAttribute('aria-label',fig.getAttribute('data-scrub-label')||'');
  fig.addEventListener('keydown',function(e){var i=cur<0?P.i0:cur,k=e.key;
    if(k==='ArrowLeft')i--;else if(k==='ArrowRight')i++;else if(k==='Home')i=0;else if(k==='End')i=n-1;else return;
    e.preventDefault();show(i,true);});
  fig.addEventListener('focus',function(){show(cur<0?P.i0:cur,false);});
  fig.addEventListener('blur',rest);
  rest();
});
})();"""


# --------------------------------------------------------------------------- the page body
def body(records: list[dict], today: str, queue_data: dict | None = None) -> str:
    f = figures(records, queue_data)
    if not f["latest"]:
        return """
<h1>Texas Grid Watch</h1>
<div class="prose">
  <p>A daily numeric record of how the ERCOT grid is absorbing large constant load. The
  collector runs on its own schedule and appends one settled day at a time.</p>
  <div class="gap"><strong>The record is empty.</strong> No day has been collected yet.
  Nothing is estimated to fill the space.</div>
</div>
"""
    L = f["latest"]
    d = ordinal_date(L["date"])
    lf = L.get("load_factor")
    lfpct = pct(lf * 100.0) if lf else None
    fuel = L.get("fuel_energy_mwh") or {}
    served = sum(v for v in fuel.values() if isinstance(v, (int, float)) and v > 0)
    fuel_rows = "".join(
        f'<tr><td>{k}</td><td class="n num">{n0(v)}</td>'
        f'<td class="n num">{share(v / served * 100.0) if served and v > 0 else "charging"}'
        f'</td></tr>'
        for k, v in sorted(fuel.items(), key=lambda kv: -kv[1]) if isinstance(v, (int, float)))
    # THE ARITHMETIC A READER WOULD DO, SHOWN. Gross generation and the net after storage are
    # different numbers. Printing only the gross would leave a reader subtracting our figures
    # and landing somewhere we did not.
    net = sum(v for v in fuel.values() if isinstance(v, (int, float)))
    fuel_rows += (f'<tr><td><strong>Gross generation</strong></td>'
                  f'<td class="n num"><strong>{n0(served)}</strong></td>'
                  f'<td class="n num">{share(100.0)}</td></tr>'
                  f'<tr><td>Net after storage</td>'
                  f'<td class="n num">{n0(net)}</td><td></td></tr>'
                  f'<tr><td>Measured load</td>'
                  f'<td class="n num">{n0(L["energy_mwh"])}</td><td></td></tr>' if served
                  else "")

    err = L.get("peak_forecast_error_mw")
    err_dir = ("ERCOT forecast high" if isinstance(err, (int, float)) and err > 0 else
               "ERCOT forecast low" if isinstance(err, (int, float)) and err < 0 else
               "forecast minus measured")

    # THE QUEUE GAP LEADS. It is the question every other one on this beat resolves to, and
    # the daily reading below is the measured answer to "and what is actually happening".
    # Ordered that way rather than by cadence: the reader's question comes first.
    queue = queue_panel.panel(
        queue_data if queue_data is not None else queue_panel.load())

    return f"""
<style>{LIVE_CSS}</style>
<h1>Texas Grid Watch</h1>
<div class="prose">
  <p class="lede">What large load has asked the Texas grid for, and what it is actually
  drawing. Most of that queue is data centers. The
  <a href="../datacenters/">data centers page</a> names the ones the state has registered.
  Measured, never predicted.</p>
</div>

{queue}

<section class="daily" data-reveal>
  <h2>Yesterday on the grid</h2>
  {live_strip(f, L)}
  {record_strip(f)}
  {load_shape_svg(L)}
  {stat_strip(L, lfpct, err_dir)}

  <h4>Demand against committed capacity</h4>
  {reserve_bar(L)}

  <h3>What served it</h3>
  {fuel_bar(L)}

</section>
<script>{LIVE_JS}</script>
"""


# --------------------------------------------------------------------------- numeral gate
def authorised(f: dict) -> set[str]:
    """Every numeral string this page is allowed to show, built from the same calls that render.

    A figure reaches a reader only by passing through here first. That is the whole mechanism:
    not a promise that nobody types a number, a check that fails the build if anybody does.
    """
    acc = numeral_lint.Authorised()
    add = acc.add

    # THE ALLOWLIST NARROWED WITH THE PAGE, 2026-08-26. `days_held`, `days_verified`,
    # `days_unverified`, the 14 day trend floor, the trend deltas and the forecast error all
    # left this page when their prose did. An allowlist is a promise that every numeral a reader
    # sees was computed, and one carrying figures nothing prints is a hole rather than a
    # courtesy: it would authorise those exact numbers anywhere else on the page, typed.
    # The figures themselves are unchanged and still published in `gridwatch.json`.
    #
    # `days_verified` STAYS, and finding out why is the point of narrowing an allowlist rather
    # than leaving it wide. `live_strip` prints it too, as the "N days held" beside the reading,
    # and that survived the cut. Removing it turned the build red on the numeral it authorises,
    # which is the gate telling the truth about which figures the page still shows.
    add(n0(f["days_verified"]))
    L = f.get("latest")
    if L:
        # The next reading's date is computed the same way live_strip computes it, from the
        # newest settled day. A figure the page prints has to be authorised where it is
        # derived, and this one is derived twice or it is not authorised at all.
        add(ordinal_date(_next_reading(L)))
        st = _stamp(L.get("ercot_stamp"))
        if st:
            add(ordinal_date(st[1]))
        add(ordinal_date(L["date"]), gw(L["peak_mw"]), gw(L["min_mw"]), gw(L["mean_mw"]),
            gw(L["forecast_peak_mw"]), n0(L["energy_mwh"]), n0(L["peak_forecast_error_mw"]),
            hour(L["peak_hour_ending"]), hour(L["min_hour_ending"]),
            pct(L.get("load_share_of_capacity_pct")))
        if L.get("load_factor"):
            add(pct(L["load_factor"] * 100.0))
        served = sum(v for v in (L.get("fuel_energy_mwh") or {}).values()
                     if isinstance(v, (int, float)) and v > 0)
        if served:
            add(n0(served), share(100.0),
                n0(sum(v for v in (L.get("fuel_energy_mwh") or {}).values()
                       if isinstance(v, (int, float)))))
        for v in (L.get("fuel_energy_mwh") or {}).values():
            if isinstance(v, (int, float)):
                add(n0(v))
                if served and v > 0:
                    add(share(v / served * 100.0))
    # The record strip prints its two end dates and its ceiling, all from strip_frame().
    fr = strip_frame(f)
    if fr:
        add(ordinal_date(fr["first"]), ordinal_date(fr["last"]), fr["ceil_gw"])
    # THE QUEUE PANEL AUTHORISES ITS OWN FIGURES, and the union is taken HERE rather than in
    # lint(), because site_build reads this function directly through `_watch_numerals` to
    # build the page's scoped set. A union that lived only in lint() would pass the page's own
    # check and fail the build's, which is precisely the drift that puts a renderer and its
    # allow-list in one module in the first place.
    # Each panel authorises its own figures where they are computed, and the union is taken
    # here because site_build reads this function through `_watch_numerals` to build the
    # page's scoped set. A union that lived only in lint() would pass the page's own check
    # and fail the build's, which is the drift this project has now paid for twice.
    bd = beyond_panel.load()
    beyond = beyond_panel.authorised(beyond_panel.figures(bd))
    for x in beyond_panel.freshness(bd, _dt.date.today().isoformat()):
        if x.get("read"):
            beyond.add(beyond_panel.ordinal_date(x["read"]))
        if x.get("age_days") is not None:
            beyond |= {beyond_panel.n0(x["age_days"]), beyond_panel.n0(x.get("limit"))}
    return acc.set | queue_panel.authorised(f.get("queue") or {}) | beyond


def lint(html_body: str, f: dict) -> list[str]:
    """Every numeral in this page's copy, traced to a computed value or named as a violation."""
    return numeral_lint.scan(html_body, authorised(f))


# --------------------------------------------------------------------------- self-test
# The fixtures below are the ONLY source of authorised numerals in the self-test. Handing the
# real queue ledger to a hermetic test is what let a planted "8.9" pass while the live ledger
# happened to hold a month at 8,926 MW.
NO_QUEUE: dict = {"records": [], "requested": {}}


def self_test() -> int:
    failures = 0

    def check(label, cond, extra=""):
        nonlocal failures
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}{'' if cond else '  ' + extra}")
        if not cond:
            failures += 1

    def rec(date, peak, trough, *, verified=True, cap=100000.0, fcerr=500.0):
        n = 24
        load = [trough + (peak - trough) * (1 - abs(i - 16) / 16.0) for i in range(n)]
        load[16] = peak
        load[4] = trough
        return {"_spec": 1, "date": date, "verified": verified,
                "hour_ending": list(range(1, n + 1)),
                "load_mw": load, "day_ahead_forecast_mw": [v + fcerr for v in load],
                "capacity_mw": [cap] * n,
                "hours_measured": n, "hours_in_day": n,
                "peak_load_mw": peak, "peak_hour_ending": 17,
                "min_load_mw": trough, "min_hour_ending": 5,
                "mean_load_mw": round(sum(load) / n, 1), "energy_mwh": round(sum(load), 1),
                "load_factor": round((sum(load) / n) / peak, 4),
                "capacity_at_peak_mw": cap, "reserve_at_peak_mw": cap - peak,
                "forecast_peak_mw": peak + fcerr, "peak_forecast_error_mw": fcerr,
                "generation_load_gap_pct": 0.1,
                "ercot_stamp": f"{(_dt.date.fromisoformat(date) + _dt.timedelta(days=1)).isoformat()} 04:07:01-0600",
                "fuel_energy_mwh": {"Natural Gas": 700000.0, "Wind": 380000.0,
                                    "Solar": 290000.0, "Power Storage": -15000.0}}

    one = [rec("2026-08-10", 83118.16, 58093.11)]
    f = figures(one, NO_QUEUE)
    check("one day is enough to publish a day", f["latest"] is not None)
    check("...and not enough to publish a trend", f["trend"] is None)
    b = body(one, "2026-08-11", NO_QUEUE)
    check("the page renders from a single record", "<h1>Texas Grid Watch</h1>" in b)

    # THE NUMERAL GATE. This is the hard rule for this page, so it is tested hardest.
    viol = lint(b, f)
    check("every numeral on the page traces to a computed value", not viol, str(viol[:8]))
    tampered = b.replace("<h1>Texas Grid Watch</h1>",
                         "<h1>Texas Grid Watch</h1><p>about 8.9 gigawatts</p>")
    check("a numeral typed into the copy fails the gate", "8.9" in lint(tampered, f))
    check("...and the gate names the offending numeral, not just a count",
          lint(tampered, f) == ["8.9"], str(lint(tampered, f)))
    check("a numeral inside SVG geometry is not treated as reader copy",
          not lint('<svg><path d="M12.5,300 L44,9"/></svg>', f))

    # A BAR AND NEVER A DIAL.
    # A WHOLE WORD, NOT A SUBSTRING. The rule is that this gauge is never a dial, and it still
    # is. But `"dial" in b` also matches the word DIALOG, so the day the page gained a
    # <dialog> element the check reported a correct bar as a dial. Narrowing the match keeps
    # the rule exactly as strict and stops it firing on an unrelated element.
    check("the gauge is a bar",
          'class="bar"' in b and not re.search(r"\bdial\b", b, re.I))
    check("the bar carries no severity class that a stylesheet could ramp",
          not re.search(r'class="fill [a-z]', b))
    verdicts = ("shortfall", "blackout", "all clear", "emergency", "at risk", "safe",
                "conservation appeal", "warning")
    hit = [w for w in verdicts if w in b.lower()]
    check("no reliability verdict in the reader copy", not hit, str(hit))

    empty = body([], "2026-08-11", NO_QUEUE)
    check("an empty record says it is empty rather than rendering zeros",
          "The record is empty." in empty and "0.0 GW" not in empty)
    check("...and the empty page has no numerals to authorise",
          not lint(empty, figures([], NO_QUEUE)), str(lint(empty, figures([], NO_QUEUE))))

    unver = [{"_spec": 1, "date": "2026-08-09", "verified": False, "note": "fetch failed"}]
    fu = figures(unver, NO_QUEUE)
    check("an unverified day counts, and publishes no number",
          fu["days_held"] == 1 and fu["days_verified"] == 0 and fu["latest"] is None)

    many = [rec(f"2026-07-{i:02d}", 80000.0 + i * 10, 55000.0 + i * 60) for i in range(1, 29)]
    fm = figures(many, NO_QUEUE)
    check("fourteen settled days or more earns a trend block", fm["trend"] is not None)
    check("...comparing halves, not endpoints", fm["trend"]["half_days"] == 14)
    check("a trough rising faster than the peak is visible in the trend",
          fm["trend"]["trough_change_mw"] > fm["trend"]["peak_change_mw"],
          f"{fm['trend']['trough_change_mw']} vs {fm['trend']['peak_change_mw']}")
    bm = body(many, "2026-08-11", NO_QUEUE)
    # THE TREND AND THE ACCURACY CHECK ARE STILL COMPUTED AND STILL PUBLISHED, in
    # `gridwatch.json`, which is the open data this page's claims rest on. What was removed on
    # 2026-08-26, on the owner's instruction, is the PROSE that narrated them on the page. So
    # the assertions below moved with it: the figures are still asserted above, and what is
    # asserted here is that the long record renders and lints, not that it explains itself.
    check("a long record still renders", "<h1>Texas Grid Watch</h1>" in bm)
    check("...and still says nothing the numeral gate did not compute", not lint(bm, fm),
          str(lint(bm, fm)[:8]))

    check("the accuracy check is computed across every day held",
          fm["accuracy"]["days"] == 28 and fm["accuracy"]["mean_abs_peak_error_mw"] == 500.0)

    # ---- the house rules, on every shape the record can take ------------------
    # THE RICHER BRANCHES USED TO SHIP UNLINTED UNTIL DATA HAPPENED TO ARRIVE. This page is
    # written to be true at one record and to say more as the series grows, which is the right
    # design and it means whole paragraphs exist only at two days, or at fourteen. The sibling
    # water page proved the cost on 2026-08-12: its comparison paragraph rendered for the FIRST
    # time the day a second reading landed, carrying a colon and pushing the page over its comma
    # ceiling, and it reached the deploy gate because nothing had ever linted that branch. The
    # fixtures above already build every shape. Now the copy in each is read as copy.
    import house_style_check as _hs                                 # noqa: PLC0415
    for label, records in (("one settled day", one), ("an empty record", []),
                           ("an unverified day", unver), ("a full trend", many)):
        rendered = body(records, records[-1]["date"] if records else "2026-08-11", NO_QUEUE)
        problems = _hs.caption_check.check(_hs.our_prose(rendered))
        rate = _hs.caption_check.rate_problem(_hs.our_sentences(rendered),
                                              _hs.caption_check.SITE_COMMA_CEILING)
        if rate:
            problems = problems + [rate]
        check(f"the copy at {label} keeps the house rules", not problems,
              "; ".join(problems)[:150])

    # ---- the live layer --------------------------------------------------------
    check("one day earns no record strip, which needs a record to draw",
          'class="hstrip"' not in b and strip_frame(f) is None)
    check("a long record earns the record strip", 'class="hstrip"' in bm)
    holed = [r for r in many if r["date"] != "2026-07-15"]
    bh = body(holed, "2026-08-11", NO_QUEUE)
    fh = figures(holed, NO_QUEUE)
    fr = strip_frame(fh)
    check("a missing day keeps its slot in the strip, placed by date",
          fr is not None and len(fr["held"]) == 28 and fr["held"][14] is None
          and 'class="hmiss"' in bh and "no settled reading" in bh)
    check("...and the holed record still passes the numeral gate", not lint(bh, fh),
          str(lint(bh, fh)[:6]))
    rendered = body(holed, holed[-1]["date"], NO_QUEUE)
    probs = _hs.caption_check.check(_hs.our_prose(rendered))
    check("...and its copy keeps the house rules", not probs, "; ".join(probs)[:150])
    check("the strip scale starts at zero, the same rule as the day's chart",
          fr["ceil"] > max(r["peak_mw"] for r in fr["held"] if r) and fr["ceil"] % 20000 == 0)

    m = re.search(r'<figure class="shape" data-scrub="([^"]*)"', b)
    sc = json.loads(_html.unescape(m.group(1))) if m else {}
    check("the hour readout ships one computed string per hour",
          len(sc.get("t") or []) == 24 and len(sc.get("y") or []) == 24, str(len(sc.get("t") or [])))
    check("...each in house style, with no colon, semicolon or dash for punctuation",
          all(not re.search(r"[:;\u2013\u2014]| - ", t) for t in sc.get("t") or []),
          str((sc.get("t") or [""])[0]))
    check("...and the readout opens on the peak hour",
          sc.get("i0") == 16 and "measured 83.1 GW" in (sc.get("t") or [""] * 17)[16],
          str(sc.get("i0")))
    check("the ERCOT stamp ships as an ISO instant the browser can age",
          'datetime="2026-08-11T04:07:01-06:00" data-age>August 11th, 2026<' in b)
    check("...and a stamp that will not parse is left off rather than guessed",
          _stamp("yesterday-ish") is None and _stamp(None) is None)
    check("the live marks go quiet at the end of the day the next reading is due",
          _stale_after(one[0]).startswith("2026-08-12T23:59:59"), _stale_after(one[0]))
    css_still, css_moving = LIVE_CSS.split("@media (prefers-reduced-motion:no-preference){", 1)
    check("every animation sits behind prefers-reduced-motion, and none loops forever",
          not re.search(r"animation:(?!none)|transition", css_still)
          and "animation:" in css_moving and "infinite" not in css_moving, str(re.findall(r"animation:(?!none)[^;}]*|transition[^;}]*", css_still)))
    check("no live mark claims a real time feed",
          not re.search(r"\b(real[ -]?time|streaming|live feed|updated every)\b", b, re.I))
    check("the live script fetches nothing",
          not re.search(r"fetch\(|XMLHttpRequest|https?://", LIVE_JS))
    check("the capacity bar still carries one colour with no ramp in the live layer",
          not re.search(r"\.fill[^{]*\{[^}]*(background|filter|opacity)", LIVE_CSS))

    dup = [rec("2026-08-10", 1.0, 1.0, verified=False), rec("2026-08-10", 83118.16, 58093.11)]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "r.jsonl"
        p.write_text("\n".join(json.dumps(r) for r in dup) + "\n")
        got = load(p)
        check("a superseded day appears once, as the later record",
              len(got) == 1 and got[0]["verified"] is True)
        p.write_text('{"date":"2026-08-10"}\nnot json\n\n{"date":"2026-08-11"}\n')
        check("a corrupt line is skipped rather than taking the page down",
              [r["date"] for r in load(p)] == ["2026-08-10", "2026-08-11"])

    # HOUSE STYLE AND HONEST ROUNDING, both checked on the real rendered page.
    check("no page prints day(s), which is a machine talking", "day(s)" not in b + bm)
    # THE VISIBLE TEXT, NOT THE BYTES. The rule is that a READER never sees an ISO date; a
    # `datetime` attribute is machine metadata and is the correct place for one, which is the
    # whole point of a <time> element and is what the rest of the site already relies on. This
    # used to test the raw bytes, so the roster table publishing 149 dates as
    # <time datetime="2026-08-10">August 10th, 2026</time> failed a rule it actually obeys.
    # It still goes red on an ISO date printed as copy, which is the thing being forbidden.
    visible = re.sub(r'\sdatetime="[^"]*"', "", b)
    check("the date reads in house style, not ISO",
          "August 10th, 2026" in visible and "2026-08-10" not in visible)
    check("...and the check still catches an ISO date printed as copy",
          "2026-08-10" in re.sub(r'\sdatetime="[^"]*"', "",
                                 visible.replace("August 10th, 2026", "2026-08-10")))
    check("a share that is not zero is never published as zero",
          share(0.0437) == "0.04" and share(0.0004) == "0.0004" and share(0.0) == "0.00",
          f"{share(0.0437)} {share(0.0004)} {share(0.0)}")
    tiny = [rec("2026-08-10", 83118.16, 58093.11)]
    tiny[0]["fuel_energy_mwh"] = dict(tiny[0]["fuel_energy_mwh"], Hydro=745.0)
    bt = body(tiny, "2026-08-11", NO_QUEUE)
    check("a tiny real contribution shows a real number on the page",
          ">0.05<" in bt or "0.05" in bt, "hydro share missing")
    check("...and it still passes the numeral gate", not lint(bt, figures(tiny, NO_QUEUE)),
          str(lint(bt, figures(tiny, NO_QUEUE))[:6]))
    check("a charging battery is labelled, not left as an empty cell",
          "charging" in b and "<td class=\"n num\"></td>" not in b)
    check("the forecast miss says which way it missed",
          "ERCOT forecast high" in b, "direction missing")

    check("hour ending 17 reads as the hour it actually covers", hour(17) == "4pm to 5pm",
          str(hour(17)))
    check("hour ending 24 wraps to midnight", hour(24) == "11pm to 12am", str(hour(24)))
    check("hour ending 1 reads from midnight", hour(1) == "12am to 1am", str(hour(1)))

    if failures:
        print(f"\ngridwatch_page self-test: {failures} FAILED")
        return 1
    print("\ngridwatch_page self-test: all passed")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(self_test())
