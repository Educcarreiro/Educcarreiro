"""Paleta, fontes e helpers de SVG usados pelos geradores do perfil.

Identidade: "caderno Jupyter" escuro, roxo → rosa com ciano de apoio, nas cores do
portfólio eduardacdev.cloud. Todo cartão tem fundo próprio, então funciona
também no tema claro do GitHub.
"""
from html import escape

# Cores do portfólio (eduardacdev.cloud · src/styles/base.css)
BG = "#050b1f"        # --bg
PANEL = "#0a1432"     # --surface
PANEL2 = "#0e1a40"    # --surface-2
BORDER = "#1d2c66"
GRID = "#0f1d47"
TEXT = "#e8ecff"      # --paper
SOFT = "#c4cff0"      # --ink, um pouco mais suave
MUTED = "#8d97b5"     # --muted
DIM = "#58648f"

PURPLE = "#b14dff"    # --accent
PINK = "#ff4fa3"      # --pink
CYAN = "#22d3ee"      # --cyan
LINK = "#7fa6ff"      # --link
EDGE = "#3b6cff"      # --edge / --line
ORANGE = "#ff9900"    # AWS
LILAC = "#c9a3ff"
GOLD = "#fcd34d"
SILVER = "#d4dcf5"

SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code','JetBrains Mono',Consolas,'SF Mono',Menlo,monospace"

# Escala do mapa de contribuições (0 = sem contribuição).
HEAT = ["#0e1a40", "#2a1f7a", "#5b2bc0", "#b14dff", "#ff4fa3"]


def esc(s) -> str:
    return escape(str(s), quote=True)


def svg(w, h, body, title="", desc=""):
    d = f"<desc>{esc(desc)}</desc>\n" if desc else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n{d}{body}\n</svg>\n'
    )


def text(x, y, s, size=16, fill=TEXT, font=SANS, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x:g}" y="{y:g}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def spans(x, y, parts, size=14, font=MONO, weight=400, extra=""):
    """Uma linha com trechos coloridos: parts = [(texto, cor), ...]."""
    inner = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
    return (
        f'<text x="{x:g}" y="{y:g}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'xml:space="preserve" {extra}>{inner}</text>'
    )


# ---------- medição de texto (Segoe UI/Consolas no Windows; estimativa fora dele) ----------
_FONTS = {}


def _font(mono, bold, size):
    key = (mono, bold, size)
    if key not in _FONTS:
        try:
            from PIL import ImageFont

            name = ("consolab.ttf" if bold else "consola.ttf") if mono else ("segoeuib.ttf" if bold else "segoeui.ttf")
            _FONTS[key] = ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)
        except Exception:
            _FONTS[key] = None
    return _FONTS[key]


def measure(s, size, mono=False, bold=False):
    if mono:  # Cascadia Code, SF Mono, Menlo, JetBrains Mono: todas ~0,6 em por caractere
        return len(str(s)) * size * 0.6
    f = _font(mono, bold, size)
    if f is not None:
        return f.getlength(str(s))
    return len(str(s)) * size * (0.55 if mono else (0.58 if bold else 0.53))


def wrap(s, width, size, bold=False):
    words, lines, cur = str(s).split(), [], ""
    for w in words:
        nxt = f"{cur} {w}".strip()
        if measure(nxt, size, bold=bold) <= width or not cur:
            cur = nxt
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def chip(x, y, label, color=PURPLE, size=12, h=24):
    """Etiqueta arredondada em mono; devolve (svg, largura)."""
    w = measure(label, size, mono=True, bold=True) * 1.08 + 22
    body = (
        f'<rect x="{x:g}" y="{y:g}" width="{w:.1f}" height="{h}" rx="{h/2:g}" fill="{color}" fill-opacity=".10" '
        f'stroke="{color}" stroke-opacity=".40"/>'
        + text(x + w / 2, y + h / 2 + size * 0.36, label, size, color, MONO, 600, "middle")
    )
    return body, w


def chips(x, y, labels, color=PURPLE, gap=8, size=12, max_x=None, line_h=32):
    """Várias etiquetas, quebrando linha em max_x. Devolve (svg, y_final)."""
    out, x0 = [], x
    for lab in labels:
        c = color
        if isinstance(lab, tuple):
            lab, c = lab
        b, w = chip(x, y, lab, c, size)
        if max_x and x + w > max_x and x > x0:
            x, y = x0, y + line_h
            b, w = chip(x, y, lab, c, size)
        out.append(b)
        x += w + gap
    return "".join(out), y + line_h


def card(w, h, rx=16, glow=None):
    """Fundo padrão de cartão, com brilho opcional no canto superior esquerdo."""
    g = ""
    if glow:
        g = (
            f'<defs><radialGradient id="glow" cx=".08" cy="0" r=".7"><stop offset="0" stop-color="{glow}" '
            f'stop-opacity=".13"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#glow)"/>'
        )
    return (
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="{PANEL}"/>{g}'
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{BORDER}"/>'
    )


def cell_label(x, y, n, kind="Out"):
    """Rótulo de célula estilo Jupyter: In [n]: / Out[n]:"""
    color = CYAN if kind == "In" else PURPLE
    return spans(x, y, [(f"{kind} [", DIM), (str(n), color), ("]:", DIM)], 13, MONO, 600)
