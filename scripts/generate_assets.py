"""Generates the Kofun24 profile README assets (light + dark variants)."""
import math
import os
import random
import sys
from html import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.makedirs(f"{OUT}/assets", exist_ok=True)

SERIF = "Charter,'Iowan Old Style','Palatino Linotype',Georgia,'DejaVu Serif',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,'Liberation Sans',sans-serif"

THEMES = {
    "light": dict(fg="#1F2328", muted="#59636E", faint="#D1D9E0", accent="#0B7A6B", dot="#1F2328"),
    "dark": dict(fg="#F0F6FC", muted="#9198A1", faint="#3D444D", accent="#3FC1AA", dot="#F0F6FC"),
}

RM = "@media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important;stroke-dashoffset:0!important}}"


def svg(w, h, body, style="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}"><style>{style}{RM}</style>{body}</svg>\n')


# ------------------------------------------------------------------ hero
def hero(t):
    W, H = 900, 300
    # plot area
    px0, px1, py0, py1 = 560, 880, 40, 220  # x range, y top/bottom
    def sx(v): return px0 + v * (px1 - px0)
    def sy(p): return py1 - p * (py1 - py0)
    def sig(v): return 1 / (1 + math.exp(-12 * (v - 0.52)))

    rnd = random.Random(24)
    pts = []
    for _ in range(26):
        v = rnd.random()
        p = sig(v)
        y = 1 if rnd.random() < p else 0
        jitter = rnd.uniform(0.0, 0.08)
        pts.append((v, abs(y - jitter)))
    dots = []
    for i, (v, y) in enumerate(sorted(pts)):
        d = f"animation-delay:{0.15 + i * 0.03:.2f}s"
        if y > 0.5:
            dots.append(f'<circle class="pt" style="{d}" cx="{sx(v):.1f}" cy="{sy(y):.1f}" r="3.6" fill="{t["dot"]}"/>')
        else:
            dots.append(f'<circle class="pt" style="{d}" cx="{sx(v):.1f}" cy="{sy(y):.1f}" r="3.4" fill="none" stroke="{t["dot"]}" stroke-width="1.4"/>')

    curve = "M" + " L".join(f"{sx(i / 100):.1f} {sy(sig(i / 100)):.1f}" for i in range(101))

    style = (
        ".pt{animation:in .4s ease-out backwards}"
        ".curve{stroke-dasharray:520;animation:draw 1.6s cubic-bezier(.2,.7,.2,1) .9s backwards}"
        "@keyframes in{from{opacity:0}}@keyframes draw{from{stroke-dashoffset:520}}"
    )
    body = f"""
  <text x="0" y="118" font-family="{SERIF}" font-size="50" fill="{t['fg']}">Hirusha</text>
  <text x="0" y="172" font-family="{SERIF}" font-size="50" fill="{t['fg']}">Hapuarachchi</text>
  <text x="2" y="214" font-family="{SANS}" font-size="18" fill="{t['muted']}">Data science undergraduate in Sri Lanka</text>

  <path d="M{px0} {py0 - 10} V{py1 + 10} H{px1 + 6}" fill="none" stroke="{t['faint']}" stroke-width="1"/>
  <line x1="{px0}" y1="{sy(0.5):.1f}" x2="{px1}" y2="{sy(0.5):.1f}" stroke="{t['faint']}" stroke-dasharray="2 5"/>
  <text x="{px0 - 10}" y="{sy(1) + 4:.1f}" text-anchor="end" font-family="{SANS}" font-size="12" fill="{t['muted']}">1</text>
  <text x="{px0 - 10}" y="{sy(0) + 4:.1f}" text-anchor="end" font-family="{SANS}" font-size="12" fill="{t['muted']}">0</text>
  {''.join(dots)}
  <path class="curve" d="{curve}" fill="none" stroke="{t['accent']}" stroke-width="2.4" stroke-linecap="round"/>
  <text x="{px0}" y="{py1 + 50}" font-family="{SERIF}" font-size="14" fill="{t['muted']}"><tspan font-style="italic">Fig. 1</tspan>  Logistic regression, written from scratch.</text>
"""
    return svg(W, H, body, style, "Hirusha Hapuarachchi, data science undergraduate in Sri Lanka, beside a plotted logistic regression curve.")


# ------------------------------------------------------------------ projects
PROJECTS = [
    ("shopsense", "ShopSense", "Predicts, live, whether a shopping session will convert. Trained on 12,330 sessions.",
     "Python, scikit-learn, React", "Machine learning", "https://github.com/Kofun24/ShopSense"),
    ("fake-news", "Fake news detection", "Separates real articles from fake ones using TF-IDF and tuned classifiers.",
     "TF-IDF, scikit-learn, Streamlit", "NLP", "https://github.com/Kofun24/fake-news-detection"),
    ("hotel-dwbi", "Hotel booking warehouse", "Star schema, SSIS pipelines and an SSAS cube feeding Power BI dashboards.",
     "SQL Server, SSIS, SSAS, Power BI", "Data warehousing", "https://github.com/Kofun24/hotel-booking-dwbi-project"),
    ("churn", "Customer churn", "Logistic regression built by hand, from sigmoid to gradient descent. 88.89% accuracy.",
     "NumPy, pandas", "ML from scratch", "https://github.com/Kofun24/customer-churn-prediction"),
    ("sentiment", "Movie review sentiment", "Compares Naive Bayes, logistic regression, SVM and random forest on IMDB.",
     "NLTK, scikit-learn, Streamlit", "NLP", "https://github.com/Kofun24/movie-review-sentiment-analysis"),
    ("rain", "Rain prediction", "Forecasts tomorrow's rain from Australian weather data.",
     "pandas, scikit-learn, Streamlit", "Forecasting", "https://github.com/Kofun24/rain-prediction"),
]


def project(t, name, desc, tools, metric, first, last):
    W, H = 900, 92
    top = f'<line x1="0" y1="0.5" x2="{W}" y2="0.5" stroke="{t["faint"]}"/>'
    bottom = f'<line x1="0" y1="{H - 0.5}" x2="{W}" y2="{H - 0.5}" stroke="{t["faint"]}"/>' if last else ""
    body = f"""{top}
  <text x="0" y="40" font-family="{SERIF}" font-size="24" fill="{t['fg']}">{escape(name)}</text>
  <text x="0" y="68" font-family="{SANS}" font-size="15" fill="{t['muted']}">{escape(desc)}</text>
  <text x="{W}" y="38" text-anchor="end" font-family="{SANS}" font-size="15" font-weight="600" fill="{t['accent']}">{escape(metric)}</text>
  <text x="{W}" y="68" text-anchor="end" font-family="{SANS}" font-size="13" fill="{t['muted']}">{escape(tools)}</text>
  {bottom}"""
    return svg(W, H, body, "", f"{name}: {desc}")


# ------------------------------------------------------------------ toolkit
TOOLKIT = [
    ("Languages", ["Python", "T-SQL", "Java", "JavaScript"]),
    ("Data and ML", ["pandas", "NumPy", "scikit-learn", "Matplotlib", "Seaborn"]),
    ("Language data", ["NLTK", "TF-IDF", "WordCloud"]),
    ("Warehousing and BI", ["SQL Server", "SSIS", "SSAS", "Power BI"]),
    ("Apps", ["Streamlit", "React", "Spring Boot", "MongoDB"]),
]


def toolkit(t):
    W, H = 900, 170
    colw = W / len(TOOLKIT)
    parts = []
    for i, (head, items) in enumerate(TOOLKIT):
        x = i * colw
        parts.append(f'<text x="{x:.0f}" y="22" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["fg"]}">{escape(head)}</text>')
        for k, it in enumerate(items):
            parts.append(f'<text x="{x:.0f}" y="{56 + k * 26}" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{escape(it)}</text>')
    label = "Toolkit: " + "; ".join(f"{h}: {', '.join(i)}" for h, i in TOOLKIT)
    return svg(W, H, "".join(parts), "", label)


def write(path, content):
    with open(f"{OUT}/{path}", "w", encoding="utf-8") as f:
        f.write(content)


for mode, t in THEMES.items():
    write(f"assets/hero-{mode}.svg", hero(t))
    write(f"assets/toolkit-{mode}.svg", toolkit(t))
    for i, (slug, name, desc, tools, metric, _url) in enumerate(PROJECTS):
        write(f"assets/project-{slug}-{mode}.svg", project(t, name, desc, tools, metric, i == 0, i == len(PROJECTS) - 1))


def pic(base, alt, href=None):
    img = (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="./assets/{base}-dark.svg" />\n'
           f'  <img src="./assets/{base}-light.svg" alt="{escape(alt)}" width="100%" />\n</picture>')
    return f'<a href="{href}">\n{img}\n</a>' if href else img


rows = "\n".join(pic(f"project-{s}", f"{n}: {d}", u) for s, n, d, _t, _m, u in PROJECTS)

readme = f"""{pic("hero", "Hirusha Hapuarachchi, data science undergraduate in Sri Lanka")}

I study data science and like the part where a messy table turns into a decision someone can act on. Most of what I build sits between machine learning, language data and business intelligence.

Right now I'm working on **[ShopSense](https://github.com/Kofun24/ShopSense)**, which predicts whether an online shopping session will end in a purchase while it's still happening.

<br>

### Selected work

{rows}

<sub>Also: [student pass/fail prediction](https://github.com/Kofun24/student-pass-fail-prediction), [Smart Campus Hub](https://github.com/Kofun24/it3030-paf-2026-smart-campus-group128) (team project, Spring Boot, React and MongoDB) and an [online grocery ordering system](https://github.com/Kofun24/online-grocery-ordering-system).</sub>

<br>

### Toolkit

{pic("toolkit", "Toolkit: Python, T-SQL, Java, JavaScript, pandas, NumPy, scikit-learn, Matplotlib, Seaborn, NLTK, TF-IDF, WordCloud, SQL Server, SSIS, SSAS, Power BI, Streamlit, React, Spring Boot, MongoDB")}

<br>

### Say hello

I'm open to internships and data projects. Reach me on [LinkedIn](https://www.linkedin.com/in/hirusha-hapuarachchi/) or [Instagram](https://www.instagram.com/_hiruxen_/).
"""
write("README.md", readme)
print("ok")
