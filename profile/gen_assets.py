"""Gera os cartões fixos do perfil (cabeçalho, seções, projetos...).

Rode localmente depois de mudar algum texto:  python profile/gen_assets.py
Todo o conteúdo fica nas constantes logo abaixo.
"""
from pathlib import Path

from theme import (
    PINK, BG, BORDER, EDGE, DIM, GOLD, GRID, LILAC, MONO, MUTED, PANEL, PANEL2, PURPLE, SANS,
    ORANGE, SILVER, LINK, SOFT, CYAN, TEXT, card, cell_label, chip, chips, esc, measure, spans, svg, text, wrap,
)

OUT = Path(__file__).parent
W = 960  # largura padrão dos cartões

# ============================== CONTEÚDO ==============================
NAME = "Eduarda Carreiro"
ROLE_LINE = "DATA SCIENTIST · AI ENGINEER · RAG & NLP"
LOCATION = "~/educcarreiro · Salvador, BA · Brazil"
PORTFOLIO = "eduardacdev.cloud"
TYPING = [
    "retrieval pipelines that cite their sources",
    "fine-tuning LLMs for legal Portuguese",
    "WhatsApp AI agents running in production",
    "measuring when GraphRAG actually helps",
]
TAGS = "PYTHON · LLMS · RAG · NLP · AI AGENTS · AWS"

ABOUT = (
    "I'm a Data Scientist at SENAI CIMATEC, building Retrieval-Augmented Generation (RAG) and NLP systems. "
    "I fine-tune and evaluate LLMs, design retrieval pipelines that hold up under real questions, and ship "
    "AI agents and web products with Zontek Solutions. A background in Law gives me domain depth in legal AI, "
    "and my M.Sc. research in Computer Science asks when knowledge graphs actually help an LLM."
)
KPIS = [
    ("3+", "years in applied AI & NLP", PURPLE),
    ("6", "products in production", PINK),
    ("2", "published papers", CYAN),
    ("5", "AWS credentials, incl. ML Specialty", LILAC),
]

EXPERIENCE = [
    {
        "role": "Data Scientist", "org": "SENAI CIMATEC", "period": "Jul 2024 — present",
        "where": "Salvador, BA · hybrid", "current": True,
        "bullets": [
            "Retrieval-Augmented Generation (RAG) and Natural Language Processing for applied AI projects.",
            "Retrieval evaluation across lexical, vector, hybrid and graph-based pipelines.",
        ],
    },
    {
        "role": "AI & Front-end Developer", "org": "Zontek Solutions", "period": "",
        "where": "zonteksolutions.com.br", "current": True,
        "bullets": [
            "WhatsApp AI agents that serve customers, quote and sell trips 24/7 (Autur).",
            "AI for scouting, performance and risk management in football (Soccer Mind).",
            "E-commerce, back-office systems and institutional websites in React / Next.js.",
        ],
    },
    {
        "role": "Research Fellow", "org": "SENAI CIMATEC", "period": "Jun 2023 — Apr 2024",
        "where": "AI Competence Center", "current": False,
        "bullets": [
            "Fine-tuned LLaMA 13B to classify cases and draft legal documents for the Bahia State "
            "Attorney General's Office (PGE-BA): the project later won 1st place at Prêmio Por TI Bahia 2026.",
        ],
    },
]

AWARDS = [
    ("trophy", GOLD, "1ST PLACE · 2026", "Prêmio Por TI Bahia",
     "ASSESPRO-BA · Technology & Innovation. Chat PGE: LLM fine-tuned on PGE-BA legal data."),
    ("medal", SILVER, "HONORABLE MENTION · 2026", "III CITE: Int'l Congress on Emerging Technologies",
     "Paper “When does GraphRAG help?”, comparing RAG strategies on 500 drug leaflets."),
    ("aws", ORANGE, "CERTIFICATION · 2026", "AWS Certified Machine Learning – Specialty",
     "Model training, evaluation and deployment on AWS."),
]
ALSO = ["AWS Data Engineering", "AWS Cloud Foundations", "AWS Generative AI Foundations",
        "AWS Prompt Engineering", "NLP (Udemy)", "React (Udemy)"]

PROJECTS = [
    {
        "file": "project-chatpge", "kicker": "LEGAL AI · PGE-BA", "name": "Chat PGE", "color": GOLD,
        "desc": "LLaMA 13B fine-tuned on the Bahia State Attorney General's own data to classify "
                "small-claims cases and draft legal documents in Portuguese.",
        "tags": ["LLaMA 13B", "Fine-tuning", "NLP", "Legal AI"],
        "status": ("1ST PLACE · 2026", GOLD), "link": "award post on LinkedIn",
    },
    {
        "file": "project-autur", "kicker": "AI AGENT · TRAVEL", "name": "Autur", "color": PURPLE,
        "desc": "WhatsApp AI agent that serves customers, quotes and sells trips 24/7 for travel "
                "agencies, with a multi-tenant back office.",
        "tags": ["LLM agent", "WhatsApp", "Multi-tenant"],
        "status": ("IN PRODUCTION", CYAN), "link": "autur.com.br",
    },
    {
        "file": "project-soccermind", "kicker": "AI · SPORTS ANALYTICS", "name": "Soccer Mind", "color": CYAN,
        "desc": "Artificial intelligence for scouting, performance and risk management in football, "
                "from data pipelines to computer vision experiments.",
        "tags": ["Python", "Computer vision", "Analytics"],
        "status": ("IN PRODUCTION", CYAN), "link": "soccermind.com.br",
    },
    {
        "file": "project-ssakimonos", "kicker": "E-COMMERCE · AI SALES", "name": "SSA Kimonos", "color": PINK,
        "desc": "Online store, back-office ERP (sales, stock, reports) and a WhatsApp AI sales agent "
                "for a martial arts brand.",
        "tags": ["Next.js", "NestJS", "PostgreSQL", "AI agent"],
        "status": ("IN PRODUCTION", CYAN), "link": "ssakimonos.com.br",
    },
]

PUBLICATIONS = [
    {
        "year": "2026", "type": "Conference paper",
        "title": "Quando o GraphRAG ajuda? Avaliação controlada de RAG lexical, vetorial, híbrido e baseado "
                 "em grafo em bulas de medicamentos brasileiras",
        "en": "When does GraphRAG help? A controlled evaluation of lexical, vector, hybrid and graph-based RAG",
        "authors": ["A. C. P. M. Gaudencio", "M. E. P. Carreiro", "L. S. Protasio", "L. C. Medeiros", "Q. S. Andrade"],
        "venue": "III International Congress on Emerging Technologies (CITE) · Nov 2026",
        "ref": "doi:10.5281/zenodo.24724537", "award": "Honorable mention",
        "results": [("BM25", 0.531), ("Vector + reranker", 0.533), ("GraphRAG", 0.295)],
    },
    {
        "year": "2024", "type": "Extended abstract",
        "title": "Modelo de linguagem para geração automática de minutas",
        "en": "A language model for automatic generation of legal drafts",
        "authors": ["M. E. P. Carreiro", "R. C. Fonsêca", "A. C. P. Gaudencio", "O. R. Pinheiro"],
        "venue": "IX SAPCT & VIII ICPAD Workshop · SENAI CIMATEC · Jul 2024",
        "ref": "doity.com.br/anais/sapct2024", "award": "Basis of the 1st-place Chat PGE",
        "results": [],
    },
]
ME = "M. E. P. Carreiro"

STACK = [
    ("AI & LLMs", PURPLE, ["LLM fine-tuning", "LLaMA", "RAG", "GraphRAG", "Embeddings", "Rerankers", "BM25",
                        "AI agents", "Prompt engineering", "Amazon Bedrock"]),
    ("NLP & ML", PINK, ["Python", "scikit-learn", "Keras", "Pandas", "Jupyter", "BERT", "GPT-2",
                        "Model evaluation", "Knowledge graphs"]),
    ("Data & cloud", CYAN, ["AWS", "Data pipelines", "PostgreSQL", "Docker", "Linux"]),
    ("Product & web", LILAC, ["TypeScript", "JavaScript", "React", "Next.js", "Node.js", "Angular",
                              "Tailwind", "REST APIs"]),
    ("Tools", LINK, ["Git", "GitHub", "GitLab", "VS Code", "Figma", "Vercel"]),
]

SECTIONS = [
    ("about", "about", "ABOUT"),
    ("experience", "experience", "EXPERIENCE"),
    ("recognition", "recognition", "AWARDS & CREDENTIALS"),
    ("work", "selected_work", "SELECTED WORK"),
    ("research", "publications", "RESEARCH"),
    ("stack", "stack", "TECH STACK"),
    ("activity", "activity", "GITHUB ACTIVITY"),
    ("contact", "contact", "CONTACT"),
]


# ============================== CABEÇALHO ==============================
def header():
    w, h = 1200, 390
    name_size = min(86, int(610 / measure(NAME, 1, bold=True)))
    name_w = measure(NAME, name_size, bold=True)

    # Digitação: cada frase aparece letra a letra, fica, e apaga.
    ty_size, ty_x, ty_y = 17, 122, 280
    per, n = 4.5, len(TYPING)
    dur = per * n
    clips, lines = [], []
    for i, phrase in enumerate(TYPING):
        pw = measure(phrase, ty_size, mono=True) + 2
        t0, t1, t2, t3 = i * per, i * per + 1.4, i * per + per - 0.5, i * per + per - 0.25
        kt = [0, t0, t1, t2, t3, dur]
        vals = [0, 0, pw, pw, 0, 0]
        if t0 == 0:
            kt, vals = kt[1:], vals[1:]
        kts = ";".join(f"{k / dur:.4f}" for k in kt)
        vs = ";".join(f"{v:.1f}" for v in vals)
        clips.append(
            f'<clipPath id="ty{i}"><rect x="{ty_x}" y="{ty_y - 20}" height="28" width="0">'
            f'<animate attributeName="width" dur="{dur}s" repeatCount="indefinite" keyTimes="{kts}" values="{vs}"/>'
            f"</rect></clipPath>"
        )
        cx = ";".join(f"{ty_x + v + 3:.1f}" for v in vals)
        lines.append(
            f'<g clip-path="url(#ty{i})">{text(ty_x, ty_y, phrase, ty_size, TEXT, MONO, 500)}</g>'
            f'<rect y="{ty_y - 15}" width="9" height="19" fill="{PURPLE}" opacity="0" x="{ty_x}">'
            f'<animate attributeName="x" dur="{dur}s" repeatCount="indefinite" keyTimes="{kts}" values="{cx}"/>'
            f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" '
            f'keyTimes="0;{t0 / dur:.4f};{t0 / dur + 0.0001:.4f};{t3 / dur:.4f};{min(1, t3 / dur + 0.0001):.4f};1" '
            f'values="0;0;.85;.85;0;0"/></rect>'
        )

    # Célula de notebook à direita.
    nx, ny, nw, nh = 712, 46, 440, 300
    code = [
        [("from ", PURPLE), ("people ", TEXT), ("import ", PURPLE), ("Eduarda", PINK)],
        [],
        [("duda ", TEXT), ("= ", DIM), ("Eduarda", PINK), ("(", DIM)],
        [("    role", LILAC), ("=", DIM), ('"Data Scientist"', CYAN), (",", DIM)],
        [("    at", LILAC), ("=", DIM), ("[", DIM), ('"SENAI CIMATEC"', CYAN), (", ", DIM), ('"Zontek"', CYAN), ("],", DIM)],
        [("    focus", LILAC), ("=", DIM), ("[", DIM), ('"RAG"', CYAN), (", ", DIM), ('"NLP"', CYAN), (", ", DIM),
         ('"agents"', CYAN), ("],", DIM)],
        [("    research", LILAC), ("=", DIM), ('"When does GraphRAG help?"', CYAN), (",", DIM)],
        [("    award", LILAC), ("=", DIM), ('"1st · Por TI Bahia 2026"', CYAN), (",", DIM)],
        [(")", DIM)],
    ]
    cx0, cy0, step = nx + 94, ny + 74, 22
    code_svg = []
    for i, parts in enumerate(code):
        if not parts:
            continue
        code_svg.append(
            f'<g opacity="0">{spans(cx0, cy0 + i * step, parts, 13.2, MONO)}'
            f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="{0.5 + i * 0.12:.2f}s" fill="freeze"/></g>'
        )
    out_y = cy0 + len(code) * step + 22
    notebook = (
        f'<g>'
        f'<rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" rx="12" fill="#0e1118" stroke="{BORDER}"/>'
        f'<path d="M{nx} {ny + 36} H{nx + nw}" stroke="{BORDER}"/>'
        f'<rect x="{nx + 14}" y="{ny + 33}" width="112" height="3" rx="1.5" fill="{PURPLE}"/>'
        + text(nx + 20, ny + 23, "eduarda.ipynb", 12.5, TEXT, MONO, 600)
        + f'<circle cx="{nx + nw - 86}" cy="{ny + 19}" r="4" fill="{CYAN}"/>'
        + text(nx + nw - 76, ny + 23, "Python 3", 12, MUTED, MONO)
        + cell_label(nx + 16, cy0, 1, "In")
        + f'<rect x="{cx0 - 12}" y="{cy0 - 20}" width="{nx + nw - cx0 - 4}" height="{len(code) * step + 6}" rx="6" '
        f'fill="{PANEL2}" stroke="{BORDER}"/>'
        + f'<rect x="{cx0 - 12}" y="{cy0 - 20}" width="3" height="{len(code) * step + 6}" rx="1.5" fill="{CYAN}"/>'
        + "".join(code_svg)
        + f'<g opacity="0">{cell_label(nx + 16, out_y, 1)}'
        + spans(cx0, out_y, [("Eduarda", PINK), ("(", DIM), ("ships_to_production", LILAC), ("=", DIM),
                             ("True", PURPLE), (")", DIM)], 13.2, MONO)
        + f'<animate attributeName="opacity" from="0" to="1" dur=".4s" begin="1.8s" fill="freeze"/></g>'
        + f'<rect x="{cx0 + measure("Eduarda(ships_to_production=True)", 13.2, mono=True) + 5:.1f}" '
        f'y="{out_y - 12}" width="8" height="15" fill="{PURPLE}" opacity="0"><animate attributeName="opacity" '
        f'values="0;0;1;0;1" keyTimes="0;.6;.6001;.8;.8001" dur="1.1s" begin="1.8s" repeatCount="indefinite"/>'
        f'</rect>'
        + "</g>"
    )

    body = f"""
<defs>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0 H0 V28" fill="none" stroke="{GRID}" stroke-width="1"/>
  </pattern>
  <radialGradient id="g1" cx=".1" cy=".08" r=".6"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".20"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx=".92" cy="1" r=".55"><stop offset="0" stop-color="{CYAN}" stop-opacity=".13"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".42" stop-color="{LINK}"/><stop offset=".75" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset=".55" stop-color="{BG}" stop-opacity=".0"/><stop offset="1" stop-color="{BG}" stop-opacity=".55"/></linearGradient>
  <clipPath id="rv"><rect x="0" y="0" width="0" height="{h}"><animate attributeName="width" from="0" to="{96 + name_w + 30:.0f}" dur="1.2s" begin=".1s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  {''.join(clips)}
</defs>
<rect width="{w}" height="{h}" rx="18" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="18" fill="url(#grid)" opacity=".7"/>
<rect width="{w}" height="{h}" rx="18" fill="url(#g1)"/>
<rect width="{w}" height="{h}" rx="18" fill="url(#g2)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{BORDER}"/>

<circle cx="100" cy="76" r="4.5" fill="{CYAN}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
<circle cx="100" cy="76" r="4.5" fill="none" stroke="{CYAN}"><animate attributeName="r" values="4.5;11" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0" dur="2.4s" repeatCount="indefinite"/></circle>
{text(114, 81, LOCATION, 13.5, MUTED, MONO)}

<g clip-path="url(#rv)">{text(94, 178, NAME, name_size, "url(#name)", SANS, 800, extra='letter-spacing="-1.5"')}</g>
<rect x="98" y="198" width="0" height="5" rx="2.5" fill="{PURPLE}"><animate attributeName="width" from="0" to="150" dur=".8s" begin=".9s" fill="freeze"/></rect>
<rect x="258" y="198" width="0" height="5" rx="2.5" fill="{PINK}"><animate attributeName="width" from="0" to="44" dur=".5s" begin="1.4s" fill="freeze"/></rect>

{text(98, 238, ROLE_LINE, 14, PURPLE, MONO, 700, extra='letter-spacing="2.4"')}
{text(98, ty_y, "❯", 18, CYAN, MONO, 700)}
{''.join(lines)}
{text(98, 326, TAGS, 12.5, DIM, MONO, 600, extra='letter-spacing="2.2"')}

{notebook}
{spans(712 + 440 - 8, 372, [("portfolio ", DIM), ("↗ " + PORTFOLIO, LINK)], 13, MONO, 600, 'text-anchor="end"')}
"""
    return svg(w, h, body, "Eduarda Carreiro: Data Scientist and AI Engineer (RAG, NLP, LLMs)",
               "Animated header with a Jupyter-style notebook cell describing Eduarda.")


# ============================== TÍTULOS DE SEÇÃO ==============================
def section_title(i, method, label):
    h = 58
    body = (
        f'<defs><linearGradient id="acc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PURPLE}"/>'
        f'<stop offset="1" stop-color="{PINK}"/></linearGradient></defs>'
        + card(W, h, 12)
        + f'<rect x="0" y="12" width="4" height="{h - 24}" rx="2" fill="url(#acc)"/>'
        + spans(26, 35, [("In [", DIM), (f"{i:02d}", CYAN), ("]:", DIM)], 14, MONO, 600)
        + spans(104, 36, [("duda", TEXT), (".", DIM), (method, PURPLE), ("()", DIM)], 18, MONO, 700)
        + text(W - 28, 35, label, 12, MUTED, MONO, 600, "end", 'letter-spacing="3"')
    )
    return svg(W, h, body, f"{i:02d} · {label.title()}")


# ============================== SOBRE ==============================
def about():
    pad, size, lh = 36, 16.5, 27
    lines = wrap(ABOUT, W - 2 * pad, size)
    y = 66
    parts = [cell_label(pad, 40, 1)]
    for ln in lines:
        parts.append(text(pad, y, ln, size, SOFT, SANS))
        y += lh
    y += 14
    gap = 14
    tw = (W - 2 * pad - gap * (len(KPIS) - 1)) / len(KPIS)
    th = 110
    for i, (num, label, color) in enumerate(KPIS):
        x = pad + i * (tw + gap)
        parts.append(
            f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{th}" rx="12" fill="{PANEL2}" stroke="{BORDER}"/>'
            f'<rect x="{x + 18:.1f}" y="{y + 18}" width="22" height="3" rx="1.5" fill="{color}"/>'
            + text(x + 18, y + 60, num, 36, TEXT, SANS, 800)
        )
        for j, ln in enumerate(wrap(label, tw - 36, 13)[:2]):
            parts.append(text(x + 18, y + 80 + j * 16, ln, 13, MUTED, SANS))
    h = y + th + 30
    return svg(W, h, card(W, h, 16, PURPLE) + "".join(parts), "About Eduarda", ABOUT)


# ============================== EXPERIÊNCIA ==============================
def experience():
    pad, x_txt = 36, 84
    y = 72
    parts = [cell_label(pad, 40, 2)]
    dots = []
    for e in EXPERIENCE:
        top = y
        dots.append(top - 6)
        parts.append(text(x_txt, y, e["role"], 19, TEXT, SANS, 700))
        rw = measure(e["role"], 19, bold=True)
        parts.append(text(x_txt + rw + 12, y, e["org"], 17, PURPLE, SANS, 600))
        if e["current"]:
            ow = measure(e["org"], 17, bold=True)
            b, _ = chip(x_txt + rw + 12 + ow + 14, y - 16, "CURRENT", CYAN, 10.5, 21)
            parts.append(b)
        if e["period"]:
            parts.append(text(W - pad, y - 1, e["period"], 13, SOFT, MONO, 600, "end"))
        y += 22
        parts.append(text(x_txt, y, e["where"], 13, MUTED, MONO))
        y += 26
        for bl in e["bullets"]:
            for k, ln in enumerate(wrap(bl, W - x_txt - pad - 18, 15)):
                if k == 0:
                    parts.append(text(x_txt, y, "–", 15, DIM, SANS))
                parts.append(text(x_txt + 18, y, ln, 15, SOFT, SANS))
                y += 23
        y += 30
    h = y - 4
    line = f'<path d="M{pad + 12} {dots[0]} V{dots[-1]}" stroke="{BORDER}" stroke-width="2"/>'
    marks = "".join(
        f'<circle cx="{pad + 12}" cy="{d}" r="7" fill="{PANEL}" stroke="{PURPLE if i == 0 else (EDGE if i == 1 else DIM)}" stroke-width="2.5"/>'
        f'<circle cx="{pad + 12}" cy="{d}" r="2.5" fill="{PURPLE if i == 0 else (EDGE if i == 1 else DIM)}"/>'
        for i, d in enumerate(dots)
    )
    return svg(W, h, card(W, h) + line + marks + "".join(parts), "Experience",
               "Data Scientist at SENAI CIMATEC (2024–present); AI & Front-end Developer at Zontek Solutions; "
               "Research Fellow at SENAI CIMATEC (2023–2024).")


# ============================== RECONHECIMENTO ==============================
def icon(kind, cx, cy, color):
    if kind == "trophy":
        return (
            f'<g fill="none" stroke="{color}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M{cx - 14} {cy - 16} H{cx + 14} V{cy - 4} A14 14 0 0 1 {cx - 14} {cy - 4} Z" fill="{color}" fill-opacity=".18"/>'
            f'<path d="M{cx - 14} {cy - 11} H{cx - 21} V{cy - 6} A7 7 0 0 0 {cx - 13} {cy + 1}"/>'
            f'<path d="M{cx + 14} {cy - 11} H{cx + 21} V{cy - 6} A7 7 0 0 1 {cx + 13} {cy + 1}"/>'
            f'<path d="M{cx} {cy + 10} V{cy + 16} M{cx - 10} {cy + 19} H{cx + 10}"/></g>'
            + text(cx, cy - 2, "1", 13, color, SANS, 800, "middle")
        )
    if kind == "medal":
        return (
            f'<path d="M{cx - 11} {cy - 20} L{cx - 4} {cy - 4} M{cx + 11} {cy - 20} L{cx + 4} {cy - 4}" '
            f'stroke="{PURPLE}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy + 6}" r="13" fill="{color}" fill-opacity=".18" stroke="{color}" stroke-width="2.4"/>'
            + text(cx, cy + 11, "★", 13, color, SANS, 700, "middle")
        )
    pts = " ".join(f"{cx + 17 * c:.1f},{cy + 17 * s:.1f}" for c, s in
                   [(0, -1), (0.866, -0.5), (0.866, 0.5), (0, 1), (-0.866, 0.5), (-0.866, -0.5)])
    return (
        f'<polygon points="{pts}" fill="{color}" fill-opacity=".16" stroke="{color}" stroke-width="2.4" stroke-linejoin="round"/>'
        + text(cx, cy + 4.5, "ML", 12, color, MONO, 800, "middle")
    )


def recognition():
    pad, gap = 36, 16
    tw = (W - 2 * pad - 2 * gap) / 3
    ty = 62
    inner = []
    tile_h = 0
    for i, (kind, color, kicker, title, detail) in enumerate(AWARDS):
        x = pad + i * (tw + gap)
        y = ty + 92
        t = [text(x + 22, y, kicker, 11.5, color, MONO, 700, extra='letter-spacing="1.5"')]
        y += 26
        for ln in wrap(title, tw - 44, 17, bold=True):
            t.append(text(x + 22, y, ln, 17, TEXT, SANS, 700))
            y += 22
        y += 4
        for ln in wrap(detail, tw - 44, 13.5):
            t.append(text(x + 22, y, ln, 13.5, MUTED, SANS))
            y += 19
        tile_h = max(tile_h, y - ty + 8)
        inner.append((x, color, kind, "".join(t)))
    parts = [cell_label(pad, 40, 3)]
    for x, color, kind, t in inner:
        parts.append(
            f'<rect x="{x:.1f}" y="{ty}" width="{tw:.1f}" height="{tile_h}" rx="12" fill="{PANEL2}" stroke="{BORDER}"/>'
            f'<rect x="{x:.1f}" y="{ty}" width="{tw:.1f}" height="3" rx="1.5" fill="{color}" opacity=".85"/>'
            f'<circle cx="{x + 46:.1f}" cy="{ty + 44}" r="28" fill="{color}" fill-opacity=".07"/>'
            + icon(kind, x + 46, ty + 44, color) + t
        )
    y = ty + tile_h + 34
    parts.append(text(pad, y + 1, "ALSO", 11.5, DIM, MONO, 700, extra='letter-spacing="2"'))
    c, y_end = chips(pad + 58, y - 16, ALSO, SOFT, 8, 11.5, W - pad)
    parts.append(c)
    h = y_end + 8
    return svg(W, h, card(W, h, 16, PINK) + "".join(parts), "Awards and credentials",
               "1st place at Prêmio Por TI Bahia 2026; honorable mention at III CITE 2026; "
               "AWS Certified Machine Learning – Specialty.")


# ============================== PROJETOS ==============================
def project(p):
    w, h, pad = 470, 262, 26
    parts = [
        f'<circle cx="{pad + 4}" cy="{pad + 14}" r="4" fill="{p["color"]}"/>',
        text(pad + 16, pad + 18, p["kicker"], 11.5, p["color"], MONO, 700, extra='letter-spacing="1.6"'),
        text(pad, pad + 54, p["name"], 25, TEXT, SANS, 800),
    ]
    y = pad + 82
    for ln in wrap(p["desc"], w - 2 * pad, 14.5)[:3]:
        parts.append(text(pad, y, ln, 14.5, SOFT, SANS))
        y += 21
    c, _ = chips(pad, h - 96, p["tags"], p["color"], 7, 11, w - pad)
    parts.append(c)
    parts.append(f'<path d="M0 {h - 48} H{w}" stroke="{BORDER}"/>')
    parts.append(text(pad, h - 19, "↗ " + p["link"], 12.5, LINK, MONO, 500))
    st, sc = p["status"]
    parts.append(text(w - pad, h - 19, "●  " + st, 11, sc, MONO, 700, "end", 'letter-spacing=".6"'))
    return svg(w, h, card(w, h, 14, p["color"]) + "".join(parts), p["name"], p["desc"])


# ============================== PUBLICAÇÕES ==============================
def publications():
    pad = 36
    y = 74
    parts = [cell_label(pad, 40, 5)]
    for k, p in enumerate(PUBLICATIONS):
        has_bars = bool(p["results"])
        tx = pad + 92
        text_w = (W - pad - 290 if has_bars else W - pad) - tx
        top = y
        parts.append(text(pad, y + 2, p["year"], 22, TEXT, MONO, 700))
        parts.append(text(tx, y - 18, p["type"].upper(), 11, PURPLE, MONO, 700, extra='letter-spacing="1.5"'))
        for ln in wrap(p["title"], text_w, 16.5, bold=True):
            parts.append(text(tx, y + 2, ln, 16.5, TEXT, SANS, 700))
            y += 23
        for ln in wrap(p["en"], text_w, 13.5):
            parts.append(text(tx, y + 1, ln, 13.5, MUTED, SANS, 400, extra='font-style="italic"'))
            y += 19
        y += 8
        auth = []
        for i, a in enumerate(p["authors"]):
            auth.append((a, TEXT if a == ME else MUTED))
            if i < len(p["authors"]) - 1:
                auth.append((", ", DIM))
        parts.append(spans(tx, y, auth, 13, SANS, 400))
        y += 20
        for ln in wrap(p["venue"], text_w, 13):
            parts.append(text(tx, y, ln, 13, MUTED, SANS))
            y += 19
        y += 6
        parts.append(text(tx, y + 4, p["ref"], 12.5, LINK, MONO))
        rw = measure(p["ref"], 12.5, mono=True)
        b, _ = chip(tx + rw + 14, y - 11, "★ " + p["award"], GOLD, 11, 22)
        parts.append(b)
        y += 18
        if has_bars:
            bx, bw = W - pad - 250, 250
            by = top - 18
            parts.append(f'<rect x="{bx - 16}" y="{by - 6}" width="{bw + 16}" height="140" rx="12" fill="{PANEL2}" stroke="{BORDER}"/>')
            parts.append(text(bx, by + 18, "TOKEN F1 · 106 QUESTIONS", 10.5, MUTED, MONO, 700, extra='letter-spacing="1.2"'))
            for j, (lab, v) in enumerate(p["results"]):
                yy = by + 44 + j * 34
                col = PURPLE if lab == "GraphRAG" else CYAN
                parts.append(text(bx, yy, lab, 12.5, SOFT, SANS))
                parts.append(text(bx + bw - 16, yy, f"{v:.3f}".lstrip("0"), 12.5, TEXT, MONO, 700, "end"))
                parts.append(f'<rect x="{bx}" y="{yy + 7}" width="{bw - 16}" height="6" rx="3" fill="{GRID}"/>')
                parts.append(
                    f'<rect x="{bx}" y="{yy + 7}" width="0" height="6" rx="3" fill="{col}">'
                    f'<animate attributeName="width" from="0" to="{(bw - 16) * v / 0.6:.1f}" dur="1s" begin="{0.3 + j * 0.15:.2f}s" fill="freeze"/></rect>'
                )
            y = max(y, by + 150)
        if k < len(PUBLICATIONS) - 1:
            y += 20
            parts.append(f'<path d="M{pad} {y} H{W - pad}" stroke="{BORDER}" stroke-dasharray="3 5"/>')
            y += 50
    h = y + 26
    return svg(W, h, card(W, h, 16, CYAN) + "".join(parts), "Publications",
               "“Quando o GraphRAG ajuda?” (CITE 2026, honorable mention) and "
               "“Modelo de linguagem para geração automática de minutas” (SAPCT 2024).")


# ============================== STACK ==============================
def stack():
    pad, lx = 36, 210
    y = 66
    parts = [cell_label(pad, 40, 6)]
    for label, color, items in STACK:
        parts.append(f'<rect x="{pad}" y="{y + 1}" width="3" height="20" rx="1.5" fill="{color}"/>')
        parts.append(text(pad + 14, y + 16, label.upper(), 12, color, MONO, 700, extra='letter-spacing="1.5"'))
        c, y_end = chips(lx, y, items, color, 7, 11.5, W - pad, 32)
        parts.append(c)
        y = y_end + 10
    h = y + 14
    return svg(W, h, card(W, h) + "".join(parts), "Tech stack",
               "; ".join(f"{lab}: {', '.join(items)}" for lab, _, items in STACK))


# ============================== RODAPÉ ==============================
def footer():
    w, h = 1200, 150
    pts = []
    import math
    for i in range(0, 241):
        x = 60 + i * 4.5
        yy = 58 + 14 * math.sin(i / 14) * math.exp(-((i - 120) / 90) ** 2)
        pts.append(f"{x:.1f},{yy:.1f}")
    body = (
        f'<defs><linearGradient id="wv" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity="0"/>'
        f'<stop offset=".25" stop-color="{PURPLE}"/><stop offset=".75" stop-color="{PINK}"/>'
        f'<stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient></defs>'
        + f'<rect width="{w}" height="{h}" rx="18" fill="{BG}"/>'
        + f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{BORDER}"/>'
        + f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#wv)" stroke-width="2.2" stroke-dasharray="1200" stroke-dashoffset="1200">'
        f'<animate attributeName="stroke-dashoffset" from="1200" to="0" dur="2.2s" fill="freeze"/></polyline>'
        + text(w / 2, 104, "Thanks for stopping by. Let's build AI that answers with sources.", 17, SOFT, SANS, 500, "middle")
        + spans(w / 2 - measure("duda.save()  ✓ kernel idle", 12.5, mono=True) / 2, 128,
                [("duda", TEXT), (".save()  ", DIM), ("✓", CYAN), (" kernel idle", DIM)], 12.5, MONO)
    )
    return svg(w, h, body, "Thanks for stopping by")


def main():
    files = {"header": header(), "about": about(), "experience": experience(), "recognition": recognition(),
             "publications": publications(), "stack": stack(), "footer": footer()}
    for i, (slug, method, label) in enumerate(SECTIONS, 1):
        files[f"title-{slug}"] = section_title(i, method, label)
    for p in PROJECTS:
        files[p["file"]] = project(p)
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"{len(files)} SVGs gerados em {OUT}")


if __name__ == "__main__":
    main()
