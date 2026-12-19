"""Gera os cartões de atividade (estatísticas, mapa de contribuições 2D e 3D).

Roda todo dia pela GitHub Action (.github/workflows/activity.yml) e também à mão:
    python profile/gen_activity.py
Com GH_TOKEN usa a API GraphQL; sem token, lê o calendário público do perfil.
Contribuições em repositórios privados só aparecem se a opção "Private contributions"
estiver ligada no perfil do GitHub.
"""
import datetime as dt
import json
import math
import os
import re
import urllib.request
from pathlib import Path

from theme import (
    BORDER, CYAN, DIM, HEAT, LILAC, LINK, MONO, MUTED, PANEL2, PINK, PURPLE, SANS, SOFT, TEXT,
    card, cell_label, esc, spans, svg, text,
)

OUT = Path(__file__).parent
USER = os.environ.get("GH_USER", "Educcarreiro")
W = 960
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


# ------------------------------ dados ------------------------------
def fetch_graphql(token):
    q = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
           weeks{contributionDays{date contributionCount}}}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-activity"},
    )
    data = json.load(urllib.request.urlopen(req, timeout=30))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def fetch_public():
    req = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "Mozilla/5.0 profile-activity"}
    )
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    ids = dict(re.findall(r'data-date="(\d{4}-\d\d-\d\d)"[^>]*?id="([^"]+)"', html))
    tips = {}
    for for_id, label in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html):
        m = re.match(r"\s*(\d+) contribution", label)
        tips[for_id] = int(m.group(1)) if m else 0
    return {date: tips.get(i, 0) for date, i in ids.items()}


def load():
    token = os.environ.get("GH_TOKEN")
    if token:
        try:
            return fetch_graphql(token)
        except Exception as e:  # cai para o calendário público
            print("GraphQL falhou, usando calendário público:", e)
    return fetch_public()


def summarize(days):
    dates = sorted(days)
    counts = [days[d] for d in dates]
    total = sum(counts)
    active = sum(1 for c in counts if c)
    best_streak = streak = 0
    for c in counts:
        streak = streak + 1 if c else 0
        best_streak = max(best_streak, streak)
    best_day = max(dates, key=lambda d: days[d]) if dates else None
    return {
        "total": total, "active": active, "streak": best_streak,
        "best": (best_day, days[best_day]) if best_day else (None, 0),
        "avg": (total / active) if active else 0,
    }


def levels(days):
    nz = sorted(c for c in days.values() if c)
    if not nz:
        return lambda c: 0
    q = [nz[int(len(nz) * f)] if len(nz) > 1 else nz[0] for f in (0.25, 0.5, 0.75)]

    def lv(c):
        if c == 0:
            return 0
        return 1 + sum(c > t for t in q)

    return lv


def grid(days):
    """Lista de semanas (domingo→sábado) com (data, contagem) ou None."""
    dates = sorted(days)
    first = dt.date.fromisoformat(dates[0])
    first -= dt.timedelta(days=(first.weekday() + 1) % 7)  # volta ao domingo
    last = dt.date.fromisoformat(dates[-1])
    weeks, cur = [], first
    while cur <= last:
        wk = []
        for i in range(7):
            d = cur + dt.timedelta(days=i)
            key = d.isoformat()
            wk.append((d, days[key]) if key in days else None)
        weeks.append(wk)
        cur += dt.timedelta(days=7)
    return weeks


def fmt_day(d):
    x = dt.date.fromisoformat(d)
    return f"{MONTHS[x.month - 1]} {x.day}"


# ------------------------------ cartões ------------------------------
def stats_card(s):
    pad, h = 36, 132
    tiles = [
        (f"{s['total']:,}", "contributions in the last year", PURPLE),
        (str(s["active"]), "active days", PINK),
        (f"{s['streak']} {'day' if s['streak'] == 1 else 'days'}", "longest streak", CYAN),
        (str(s["best"][1]), f"busiest day · {fmt_day(s['best'][0])}" if s["best"][0] else "busiest day", LINK),
    ]
    parts = [cell_label(pad, 40, 7)]
    tw = (W - 2 * pad) / len(tiles)
    for i, (num, label, color) in enumerate(tiles):
        x = pad + i * tw
        parts.append(f'<rect x="{x:.1f}" y="58" width="22" height="3" rx="1.5" fill="{color}"/>')
        parts.append(text(x, 96, num, 30, TEXT, SANS, 800))
        parts.append(text(x, 117, label, 13, MUTED, SANS))
    return svg(W, h, card(W, h, 16, PURPLE) + "".join(parts), "GitHub activity in the last year",
               f"{s['total']} contributions, {s['active']} active days, longest streak {s['streak']} days.")


def heatmap(days, weeks, lv, s):
    pad, cell, gap = 36, 13, 3
    gx, gy = pad + 44, 92
    n = len(weeks)
    cell = min(cell, int((W - gx - pad) / n) - gap)
    step = cell + gap
    parts = [
        text(pad, 44, "CONTRIBUTIONS · LAST 12 MONTHS", 12.5, PURPLE, MONO, 700, extra='letter-spacing="2"'),
        spans(W - pad, 44, [(f"{s['total']:,}", TEXT), (" contributions", MUTED)], 14, MONO, 600, 'text-anchor="end"'),
    ]
    seen = None
    for wi, wk in enumerate(weeks):
        first = next((c for c in wk if c), None)
        if first and first[0].month != seen and first[0].day <= 7:
            seen = first[0].month
            if wi < n - 2:
                parts.append(text(gx + wi * step, gy - 12, MONTHS[seen - 1], 12, MUTED, MONO))
        for di, c in enumerate(wk):
            if c is None:
                continue
            d, cnt = c
            col = HEAT[lv(cnt)]
            parts.append(
                f'<rect x="{gx + wi * step}" y="{gy + di * step}" width="{cell}" height="{cell}" rx="3" fill="{col}">'
                f"<title>{cnt} on {d.isoformat()}</title></rect>"
            )
    for di, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(text(pad, gy + di * step + cell - 2, lab, 11.5, MUTED, MONO))
    ly = gy + 7 * step + 22
    lx = W - pad - 5 * (cell + 4) - 40
    parts.append(text(lx - 10, ly + cell - 2, "less", 11.5, MUTED, MONO, 400, "end"))
    for i, col in enumerate(HEAT):
        parts.append(f'<rect x="{lx + i * (cell + 4)}" y="{ly}" width="{cell}" height="{cell}" rx="3" fill="{col}"/>')
    parts.append(text(lx + 5 * (cell + 4) + 6, ly + cell - 2, "more", 11.5, MUTED, MONO))
    h = ly + cell + 26
    return svg(W, h, card(W, h) + "".join(parts), "Contributions in the last year",
               f"{s['total']} contributions on {s['active']} days.")


def shade(hex_color, f):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    if f >= 1:
        r, g, b = (int(v + (255 - v) * (f - 1)) for v in (r, g, b))
    else:
        r, g, b = (int(v * f) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def heatmap_3d(days, weeks, lv, s):
    n = len(weeks)
    ux, uy = 14.2, 3.9   # eixo das semanas
    vx, vy = -8.4, 7.6   # eixo dos dias
    tile = 0.82
    hmax = 128
    peak = max([c[1] for wk in weeks for c in wk if c] + [1])
    ox = 96 + 7 * -vx
    oy = 118 + hmax
    width = ox + n * ux + 40
    scale = min(1.0, (W - 20) / width)

    def P(w, d):
        return ox + w * ux + d * vx, oy + w * uy + d * vy

    cells = []
    for wi, wk in enumerate(weeks):
        for di, c in enumerate(wk):
            if c:
                cells.append((wi * uy + di * vy, wi, di, c[0], c[1]))
    cells.sort()

    floor = []
    bars = []
    for _, wi, di, d, cnt in cells:
        l = lv(cnt)
        x0, y0 = P(wi, di)
        x1, y1 = P(wi + tile, di)
        x2, y2 = P(wi + tile, di + tile)
        x3, y3 = P(wi, di + tile)
        if cnt == 0:
            floor.append(f'<polygon points="{x0:.1f},{y0:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f} {x3:.1f},{y3:.1f}" fill="{HEAT[0]}"/>')
            continue
        hgt = 5 + hmax * (cnt / peak) ** 0.75
        base = HEAT[l]
        top = shade(base, 1.18)
        front = shade(base, 0.62)
        side = shade(base, 0.82)
        pts = lambda arr: " ".join(f"{a:.1f},{b:.1f}" for a, b in arr)
        delay = 0.25 + wi * 0.018
        bars.append(
            f'<g opacity="0"><title>{cnt} on {d.isoformat()}</title>'
            f'<polygon points="{pts([(x3, y3), (x2, y2), (x2, y2 - hgt), (x3, y3 - hgt)])}" fill="{front}"/>'
            f'<polygon points="{pts([(x1, y1), (x2, y2), (x2, y2 - hgt), (x1, y1 - hgt)])}" fill="{side}"/>'
            f'<polygon points="{pts([(x0, y0 - hgt), (x1, y1 - hgt), (x2, y2 - hgt), (x3, y3 - hgt)])}" fill="{top}"/>'
            f'<animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{delay:.2f}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" dur=".6s" begin="{delay:.2f}s" fill="freeze"/>'
            f"</g>"
        )

    # moldura do piso
    c0, c1, c2, c3 = P(-0.3, -0.3), P(n + 0.1, -0.3), P(n + 0.1, 7.1), P(-0.3, 7.1)
    plate = (
        f'<polygon points="{c0[0]:.1f},{c0[1]:.1f} {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {c3[0]:.1f},{c3[1]:.1f}" '
        f'fill="#08112e" stroke="{BORDER}"/>'
        f'<polygon points="{c3[0]:.1f},{c3[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {c2[0]:.1f},{c2[1] + 7:.1f} {c3[0]:.1f},{c3[1] + 7:.1f}" fill="#060c24"/>'
    )
    labels = []
    seen = None
    for wi, wk in enumerate(weeks):
        first = next((c for c in wk if c), None)
        if first and first[0].month != seen and first[0].day <= 7:
            seen = first[0].month
            if wi < n - 2:
                x, y = P(wi + 0.4, 8.2)
                labels.append(text(x, y + 10, MONTHS[seen - 1], 12, MUTED, MONO))
    for di, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        x, y = P(-1.0, di + 0.5)
        labels.append(text(x - 4, y + 4, lab, 11, DIM, MONO, 400, "end"))

    # encaixa a cena logo abaixo da legenda
    tops = [c0[1], c1[1]] + [P(wi, di)[1] - (5 + hmax * (cnt / peak) ** 0.75)
                             for _, wi, di, d, cnt in cells if cnt]
    shift = 104 / scale - min(tops)
    scene_bottom = P(n, 8.2)[1] + 24 + shift
    h = int(scene_bottom * scale) + 8
    legend = [
        text(36, 44, "CONTRIBUTIONS · 3D", 12.5, PURPLE, MONO, 700, extra='letter-spacing="2"'),
        spans(W - 36, 44, [("height ", MUTED), ("= contributions per day", DIM)], 12.5, MONO, 400, 'text-anchor="end"'),
    ]
    lx = W - 36 - 5 * 16 - 44
    legend.append(text(lx - 8, 76, "less", 11.5, MUTED, MONO, 400, "end"))
    for i, col in enumerate(HEAT):
        hh = 4 + i * 4
        legend.append(f'<rect x="{lx + i * 16}" y="{76 - hh}" width="11" height="{hh}" rx="2" fill="{col}"/>')
    legend.append(text(lx + 5 * 16 + 4, 76, "more", 11.5, MUTED, MONO))
    body = (
        card(W, h, 16, LILAC)
        + "".join(legend)
        + f'<g transform="scale({scale:.3f}) translate(0 {shift:.1f})">{plate}{"".join(floor)}{"".join(bars)}{"".join(labels)}</g>'
    )
    return svg(W, h, body, "Contributions in the last year, in 3D",
               "Isometric view: each bar is one day; its height is the number of contributions.")


def main():
    days = load()
    if not days:
        raise SystemExit("Nenhum dado de contribuição encontrado.")
    s = summarize(days)
    weeks = grid(days)
    lv = levels(days)
    (OUT / "activity-stats.svg").write_text(stats_card(s), encoding="utf-8")
    (OUT / "heatmap.svg").write_text(heatmap(days, weeks, lv, s), encoding="utf-8")
    (OUT / "heatmap-3d.svg").write_text(heatmap_3d(days, weeks, lv, s), encoding="utf-8")
    print(f"{s['total']} contribuições, {s['active']} dias ativos, {len(weeks)} semanas")


if __name__ == "__main__":
    main()
