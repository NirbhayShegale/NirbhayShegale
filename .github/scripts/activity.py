"""Draws the Vidra Neo-Brutalist GitHub activity dashboard from public GitHub data.

Usage:
    python3 .github/scripts/activity.py dist/activity.svg
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import sys
import urllib.request

USER = os.environ.get("GITHUB_USER", "NirbhayShegale")

# Vidra Neo-Brutalist Swiss Kinetic Design Tokens
VOID = "#000000"
DARK_SURFACE = "#0D0D0D"
PAPER = "#F4F4F4"
PAPER_MUTED = "#ECECEC"
WHITE = "#FFFFFF"
COBALT = "#0020EC"
COBALT_DEEP = "#0019BA"
VOLT = "#B8F400"
INK_STRONG = "#111111"
INK_MUTED = "#525252"
DARK_MUTED = "#B3B3B3"
DARK_SUBTLE = "#8A8A8A"
BORDER_LIGHT = "#DCDCDC"
BORDER_DARK = "#262626"

F_WIDE = "'Arial Black','Segoe UI Black','Helvetica Neue',Arial,sans-serif"
F_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
F_MONO = "ui-monospace,'SFMono-Regular','Cascadia Code',Consolas,'Liberation Mono',Menlo,monospace"


def get(url: str, api: bool = False) -> str:
    headers = {"User-Agent": "nirbhay-profile-telemetry"}
    if api:
        headers["Accept"] = "application/vnd.github+json"
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def contributions(year: int) -> dict[dt.date, int]:
    html_text = get(f"https://github.com/users/{USER}/contributions?from={year}-01-01&to={year}-12-31")
    ids = {cid: d for d, cid in re.findall(r'data-date="([\d-]+)"[^>]*?id="([^"]+)"', html_text)}
    days: dict[dt.date, int] = {}
    for cid, text in re.findall(r'<tool-tip[^>]*?for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html_text):
        if cid in ids:
            m = re.match(r"\s*([\d,]+) contribution", text)
            days[dt.date.fromisoformat(ids[cid])] = int(m.group(1).replace(",", "")) if m else 0
    if len(days) < 300:
        raise SystemExit(f"could not read contributions for {year} (got {len(days)} days)")
    return days


def streaks(days: dict[dt.date, int], today: dt.date) -> tuple[int, int]:
    longest = run = 0
    for d in sorted(days):
        if d > today:
            break
        run = run + 1 if days[d] else 0
        longest = max(longest, run)
    # A day still in progress does not break the current streak.
    d = today if days.get(today) else today - dt.timedelta(1)
    current = 0
    while days.get(d):
        current += 1
        d -= dt.timedelta(1)
    return current, longest


def main(out: str) -> None:
    today = dt.datetime.now(dt.timezone.utc).date()
    profile = json.loads(get(f"https://api.github.com/users/{USER}", api=True))
    created_year = int(profile["created_at"][:4])
    days: dict[dt.date, int] = {}
    for year in range(created_year, today.year + 1):
        days.update(contributions(year))

    year_ago = today - dt.timedelta(364)

    def commits(extra: str = "") -> int:
        url = f"https://api.github.com/search/commits?q=author:{USER}{extra}&per_page=1"
        return int(json.loads(get(url, api=True))["total_count"])

    total = sum(n for d, n in days.items() if d <= today)
    recent = {d: n for d, n in days.items() if year_ago <= d <= today}
    current, longest = streaks(days, today)
    best_day = max(recent, key=lambda k: recent[k]) if recent else today
    best_count = recent.get(best_day, 0)
    active_days = sum(1 for n in recent.values() if n > 0)
    total_commits = commits()
    recent_commits = commits(f"+author-date:>={year_ago}")

    # 4 Alternating-Polarity Vidra Monolith KPI Tiles
    # (label, value, note, bg, num_fg, label_fg, note_fg, top_bar, shadow, has_hazard)
    tiles = [
        (
            "TOTAL CONTRIBUTIONS",
            f"{total:,}",
            f"SINCE {created_year}",
            VOID,
            VOLT,
            DARK_MUTED,
            WHITE,
            VOLT,
            COBALT,
            False,
        ),
        (
            "LAST 12 MONTHS",
            f"{sum(recent.values()):,}",
            f"{active_days} ACTIVE DAYS",
            COBALT,
            WHITE,
            VOLT,
            "#DCE2FF",
            VOLT,
            VOLT,
            False,
        ),
        (
            "PUBLIC COMMITS",
            f"{total_commits:,}",
            f"{recent_commits:,} IN 12 MO",
            PAPER,
            VOID,
            COBALT,
            INK_MUTED,
            COBALT,
            COBALT,
            False,
        ),
        (
            "CURRENT STREAK",
            f"{current}",
            f"DAYS · BEST {longest}",
            VOLT,
            VOID,
            INK_STRONG,
            VOID,
            VOID,
            COBALT,
            True,
        ),
    ]

    body = ""
    for i, (label, val, note, bg, num_fg, lbl_fg, note_fg, bar_c, sh_c, hz) in enumerate(tiles):
        tx = 2 + i * 300
        tw, th = 286, 178
        val_size = 58 if len(val) <= 5 else 48
        hz_strip = f'<rect x="0" y="{th - 12}" width="{tw}" height="12" fill="url(#hzAct)"/>' if hz else ""
        border_c = BORDER_DARK if bg == VOID else VOID
        body += (
            f'<g transform="translate({tx}, 2)"><g class="up" style="animation-delay:{i * 0.08:.2f}s">'
            f'<rect x="6" y="6" width="{tw}" height="{th}" fill="{sh_c}"/>'
            f'<rect x="0" y="0" width="{tw}" height="{th}" fill="{bg}" stroke="{border_c}" stroke-width="2.5"/>'
            f'<rect x="0" y="0" width="{tw}" height="7" fill="{bar_c}"/>'
            f'<text class="mono" x="22" y="38" font-size="11.5" font-weight="800" letter-spacing="1.6" fill="{lbl_fg}">{label}</text>'
            f'<text class="wide" x="22" y="112" font-size="{val_size}" letter-spacing="-1.5" fill="{num_fg}">{val}</text>'
            f'<text class="mono" x="22" y="148" font-size="12.5" font-weight="800" letter-spacing="1" fill="{note_fg}">{note}</text>'
            f"{hz_strip}</g></g>"
        )

    # =========================================================================
    # PANEL 2: CONTRIBUTION MATRIX (Void #000000, sharp 0px squares, Cobalt -> Volt ramp)
    # =========================================================================
    py = 204
    ph = 246
    shades = ["#171717", COBALT_DEEP, COBALT, "#6EA800", VOLT]
    body += (
        f'<g class="up" style="animation-delay:.22s">'
        f'<rect x="8" y="{py + 6}" width="1186" height="{ph}" fill="{COBALT}"/>'
        f'<rect x="2" y="{py}" width="1186" height="{ph}" fill="{VOID}" stroke="{BORDER_DARK}" stroke-width="2.2"/>'
        f'<rect x="2" y="{py}" width="7" height="{ph}" fill="{VOLT}"/>'
        f'<rect x="26" y="{py + 22}" width="12" height="12" fill="{VOLT}"/>'
        f'<text class="wide" x="48" y="{py + 35}" font-size="19" letter-spacing=".8" fill="{WHITE}">CONTRIBUTION MATRIX</text>'
        f'<text class="mono" x="322" y="{py + 34}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{DARK_SUBTLE}">// 52 WEEKS · {USER.upper()}</text>'
        f'<rect x="876" y="{py + 15}" width="290" height="28" fill="{DARK_SURFACE}" stroke="{VOLT}" stroke-width="1.5"/>'
        f'<text class="mono" x="1021" y="{py + 33}" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing=".9" fill="{VOLT}">BUSIEST: {best_count} ON {best_day.day} {best_day:%b %Y}</text>'
    )

    start = year_ago - dt.timedelta((year_ago.weekday() + 1) % 7)
    peak = max(recent.values()) if recent else 1
    peak = peak or 1
    month, last_x = None, -100.0
    d = start
    while d <= today:
        week, dow = divmod((d - start).days, 7)
        x = 34.0 + week * 21.3
        if d.month != month and dow == 0:
            month = d.month
            if x - last_x > 36 and x < 1138 and not (week == 0 and d.day > 25):
                body += f'<text class="mono" x="{x:.1f}" y="{py + 68}" font-size="11.5" font-weight="700" fill="{DARK_MUTED}">{d:%b}</text>'
                last_x = x
        if d >= year_ago:
            n = recent.get(d, 0)
            level = 0 if not n else min(4, 1 + int((n / peak) ** 0.5 * 4))
            stroke_attr = f' stroke="{BORDER_DARK}" stroke-width=".7"' if level == 0 else ""
            body += f'<rect x="{x:.1f}" y="{py + 78 + dow * 20}" width="17" height="16" fill="{shades[level]}"{stroke_attr}/>'
        d += dt.timedelta(1)

    # Bottom Legend inside Matrix Panel
    leg_y = py + 225
    body += f'<text class="mono" x="34" y="{leg_y + 9}" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{DARK_SUBTLE}">UPDATED {today:%d %b %Y} UTC</text>'
    body += f'<text class="mono" x="974" y="{leg_y + 9}" text-anchor="end" font-size="10.5" font-weight="700" letter-spacing="1" fill="{DARK_MUTED}">LESS</text>'
    for idx, sh in enumerate(shades):
        body += f'<rect x="{986 + idx * 22}" y="{leg_y - 3}" width="15" height="14" fill="{sh}" stroke="{BORDER_DARK}" stroke-width=".8"/>'
    body += f'<text class="mono" x="1104" y="{leg_y + 9}" font-size="10.5" font-weight="700" letter-spacing="1" fill="{VOLT}">MORE</text>'
    body += "</g>"

    # =========================================================================
    # PANEL 3: MONTHLY CONTRIBUTION VELOCITY (Paper #F4F4F4 echoing Vidra NeoChart!)
    # =========================================================================
    my = 474
    mh = 302
    months: list[tuple[dt.date, int]] = []
    for back in range(11, -1, -1):
        yr, mo = divmod(today.year * 12 + today.month - 1 - back, 12)
        total_m = sum(n for k, n in days.items() if (k.year, k.month) == (yr, mo + 1) and k <= today)
        months.append((dt.date(yr, mo + 1, 1), total_m))
    top = max(n for _, n in months) or 1

    body += (
        f'<g class="up" style="animation-delay:.32s">'
        f'<rect x="8" y="{my + 6}" width="1186" height="{mh}" fill="{COBALT}"/>'
        f'<rect x="2" y="{my}" width="1186" height="{mh}" fill="{PAPER}" stroke="{VOID}" stroke-width="2.5"/>'
        f'<rect x="2" y="{my}" width="1186" height="7" fill="{COBALT}"/>'
        f'<rect x="26" y="{my + 26}" width="12" height="12" fill="{COBALT}"/>'
        f'<text class="wide" x="48" y="{my + 39}" font-size="19" letter-spacing=".8" fill="{VOID}">MONTHLY VELOCITY</text>'
        f'<text class="mono" x="292" y="{my + 38}" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{INK_MUTED}">// LAST 12 MONTHS</text>'
        f'<rect x="1032" y="{my + 19}" width="134" height="28" fill="{VOID}"/>'
        f'<text class="mono" x="1099" y="{my + 37}" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1.2" fill="{VOLT}">PEAK: {top} / MO</text>'
    )

    # Dashed Swiss horizontal reference lines
    base_y = my + 244
    max_bar_h = 158
    for frac in (0.0, 0.33, 0.66, 1.0):
        gy = base_y - round(max_bar_h * frac)
        val_tick = round(top * frac)
        dash = ' stroke-dasharray="4 4"' if frac > 0 else ""
        stroke_c = VOID if frac == 0 else BORDER_LIGHT
        body += (
            f'<line x1="56" y1="{gy}" x2="1166" y2="{gy}" stroke="{stroke_c}" stroke-width="{2 if frac == 0 else 1.2}"{dash}/>'
            f'<text class="mono" x="46" y="{gy + 4}" text-anchor="end" font-size="10.5" font-weight="700" fill="{INK_MUTED}">{val_tick}</text>'
        )

    for i, (m_date, n) in enumerate(months):
        bx = 72 + i * 91
        bw = 58
        bh = 5 if n == 0 else max(10, round(max_bar_h * n / top))
        is_peak = n == top and n > 0
        if n == 0:
            fill_c, stroke_c = BORDER_LIGHT, INK_MUTED
        elif is_peak:
            fill_c, stroke_c = VOLT, VOID
        elif i % 2 == 0:
            fill_c, stroke_c = COBALT, VOID
        else:
            fill_c, stroke_c = VOID, VOID

        by = base_y - bh
        body += f'<rect class="bar" style="animation-delay:{i * 0.05:.2f}s" x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="2"/>'
        if is_peak:
            body += (
                f'<rect x="{bx + 4}" y="{by - 28}" width="{bw - 8}" height="22" fill="{VOID}"/>'
                f'<text class="mono" x="{bx + bw/2:.1f}" y="{by - 13}" text-anchor="middle" font-size="12" font-weight="900" fill="{VOLT}">{n}</text>'
            )
        else:
            body += f'<text class="mono" x="{bx + bw/2:.1f}" y="{by - 8}" text-anchor="middle" font-size="12.5" font-weight="800" fill="{INK_STRONG if n else INK_MUTED}">{n}</text>'
        body += f'<text class="mono" x="{bx + bw/2:.1f}" y="{base_y + 22}" text-anchor="middle" font-size="11.5" font-weight="800" fill="{INK_STRONG if is_peak else INK_MUTED}">{m_date:%b %y}</text>'

    # Bottom right micro hazard bar
    body += f'<rect x="2" y="{my + mh - 12}" width="1186" height="12" fill="url(#hzAct)"/>'
    body += "</g>"

    label = "GitHub telemetry for " + USER + ": " + "; ".join(f"{t[0].lower()} {t[1]}" for t in tiles)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="790" viewBox="0 0 1200 790" role="img" aria-label="{label}">\n'
        f"<style>"
        f"text{{font-family:{F_SANS}}}"
        f".wide{{font-family:{F_WIDE};font-weight:900}}"
        f".mono{{font-family:{F_MONO}}}"
        f"@keyframes up{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}.up{{animation:up .65s cubic-bezier(.22,1,.36,1) both}}"
        f"@keyframes grow{{from{{transform:scaleY(0)}}}}.bar{{transform-box:fill-box;transform-origin:bottom;animation:grow .8s cubic-bezier(.22,1,.36,1) both}}"
        f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}"
        f"</style>\n"
        f'<defs><pattern id="hzAct" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
        f'<rect width="9" height="18" fill="{VOID}"/><rect x="9" width="9" height="18" fill="{VOLT}"/></pattern></defs>\n'
        f"{body}\n</svg>\n"
    )

    out_path = pathlib.Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    print(f"{label} | busiest {best_day} ({best_count}) | months {[n for _, n in months]}")


if __name__ == "__main__":
    main(sys.argv[1])
