"""
Adaugă termeni noi în Dicționarul AI (paginile RO și EN), cu ilustrații.

Cum se folosește:
  1. Scrie termenul în termeni_noi.py (lista TERMS), în română și engleză.
  2. Desenează-i ilustrația în ilustratii.py (o funcție nouă, adăugată în BUILDERS).
  3. Rulează din folderul site-ului:
       python -I tools/dictionar/adauga_termeni.py .
  4. Verifică paginile local, apoi fă commit.

Scriptul:
  - sare peste termenii care există deja (îl poți rula de oricâte ori);
  - inserează fiecare termen nou după termenul indicat în „after”;
  - renumerotează toți termenii, ilustrațiile (fișierele NN-nume.svg) și cuprinsul;
  - actualizează numărul de termeni din pagini și din assets/js/projects.js.
"""
import os, re, subprocess, sys
from html import escape

try:
    sys.stdout.reconfigure(encoding="utf-8")   # diacriticele în consola Windows
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from termeni_noi import TERMS, LABELS
from ilustratii import BUILDERS

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", ".."))
PAGES = {
    "ro": dict(path="dictionar-ai/index.html", img="/assets/img/dictionar/", L=dict(
        d="Definiție", a="Pe înțelesul tuturor", e="Exemplu", see="Vezi și")),
    "en": dict(path="en/ai-dictionary/index.html", img="/assets/img/dictionar/en/", L=dict(
        d="Definition", a="In plain words", e="Example", see="See also")),
}
ART_RE = re.compile(r'<article class="term" id="([^"]+)".*?</article>', re.S)


def git(*args):
    subprocess.run(["git", "-C", ROOT, *args], check=True)


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def write(p, s):
    os.makedirs(os.path.dirname(os.path.join(ROOT, p)), exist_ok=True)
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


ro_html = read(PAGES["ro"]["path"])
existing = set(m.group(1) for m in ART_RE.finditer(ro_html))
todo = [t for t in TERMS if t["ro_id"] not in existing]
if not todo:
    print("Nimic de adăugat: toți termenii din termeni_noi.py sunt deja în dicționar.")
    sys.exit(0)

ro2en = {m.group(1): re.search(r'data-alt="([^"]+)"', m.group(0)).group(1) for m in ART_RE.finditer(ro_html)}
for t in todo:
    ro2en[t["ro_id"]] = t["en_id"]


def article(t, lang, title_of):
    c, P = t[lang], PAGES[lang]
    my_id = t["ro_id"] if lang == "ro" else t["en_id"]
    alt_id = t["en_id"] if lang == "ro" else t["ro_id"]
    search = escape(f'{c["name"]} {c["sub"]} {c["d"]}'.lower(), quote=True)
    sub = f'<p class="term__en mono">{escape(c["sub"], quote=False)}</p>' if c["sub"] else ""
    see_ids = [s if lang == "ro" else ro2en[s] for s in t["ro"]["see"]]
    links = ", ".join(f'<a href="#{i}">{title_of[i]}</a>' for i in see_ids)
    L = P["L"]
    return (f'<article class="term" id="{my_id}" data-alt="{alt_id}" data-search="{search}">\n'
            f'  <figure class="term__figure"><img src="{P["img"]}00-{my_id}.svg" alt="{escape(c["alt"], quote=True)}" width="480" height="320" loading="lazy"></figure>\n'
            f'  <div class="term__body">\n'
            f'    <header class="term__head"><span class="term__num mono">00</span><div><h3 class="term__title">{escape(c["name"], quote=False)}</h3>{sub}</div></header>\n'
            f'    <p class="term__def"><span class="term__tag">{L["d"]}</span>{escape(c["d"], quote=False)}</p>\n'
            f'    <div class="term__box term__box--analogy"><h4>{L["a"]}</h4><p>{escape(c["a"], quote=False)}</p></div>\n'
            f'    <div class="term__box term__box--example"><h4>{L["e"]}</h4><p>{escape(c["e"], quote=False)}</p></div>\n'
            f'    <p class="term__see">{L["see"]}: {links}</p>\n'
            f'  </div>\n'
            f'</article>')


renames = []      # (cale veche, cale nouă)
new_files = {}    # cale -> conținut SVG
total = 0

for lang, P in PAGES.items():
    html = read(P["path"])
    title_of = {m.group(1): re.search(r'<h3 class="term__title">(.*?)</h3>', m.group(0)).group(1) for m in ART_RE.finditer(html)}
    for t in todo:
        title_of[t["ro_id"] if lang == "ro" else t["en_id"]] = escape(t[lang]["name"], quote=False)

    # 1) inserare după termenul indicat (în ordinea din listă)
    for t in todo:
        after = t["after"] if lang == "ro" else ro2en[t["after"]]
        m = next(m for m in ART_RE.finditer(html) if m.group(1) == after)
        html = html[:m.end()] + article(t, lang, title_of) + html[m.end():]

    # 2) renumerotare termeni + ilustrații
    out, last, n = [], 0, 0
    new_ids = {t["ro_id"] if lang == "ro" else t["en_id"]: t for t in todo}
    for m in ART_RE.finditer(html):
        n += 1
        a = m.group(0)
        a = re.sub(r'(<span class="term__num mono">)\d\d', rf'\g<1>{n:02d}', a, 1)
        im = re.search(re.escape(P["img"]) + r'(\d\d)-([^"/]+\.svg)', a)
        old_rel = f'{P["img"].lstrip("/")}{im.group(1)}-{im.group(2)}'
        new_rel = f'{P["img"].lstrip("/")}{n:02d}-{im.group(2)}'
        a = a.replace(im.group(0), f'{P["img"]}{n:02d}-{im.group(2)}', 1)
        if m.group(1) in new_ids:
            new_files[new_rel] = BUILDERS[new_ids[m.group(1)]["svg"]](LABELS[lang])
        elif old_rel != new_rel:
            renames.append((old_rel, new_rel))
        out.append(html[last:m.start()] + a)
        last = m.end()
    html = "".join(out) + html[last:]
    total = n

    # 3) cuprins reconstruit din capitole și termeni
    parts = []
    for sec in re.finditer(r'<section class="part" id="[^"]+"><header class="part__head"><span class="part__label mono">\S+ (\S+)</span><h2 class="part__title">(.*?)</h2>.*?</section>', html, re.S):
        items = "".join(
            f'<li><a href="#{a.group(1)}"><span class="mono">{a.group(2)}</span> {a.group(3)}</a></li>'
            for a in re.finditer(r'<article class="term" id="([^"]+)".*?<span class="term__num mono">(\d\d)</span><div><h3 class="term__title">(.*?)</h3>', sec.group(0), re.S))
        parts.append(f'<li class="toc__part"><span class="toc__part-name">{sec.group(1)}. {sec.group(2)}</span><ol>{items}</ol></li>')
    html, k = re.subn(r'<li class="toc__part">.*</li>', lambda _: "".join(parts), html, count=1)
    assert k == 1, "Nu am găsit cuprinsul"

    # 4) numărul de termeni din texte
    if lang == "ro":
        html = re.sub(r"\b\d+ de termeni", f"{n} de termeni", html)
        html = re.sub(r"\b\d+ termeni", f"{n} termeni", html)
    else:
        html = re.sub(r"\b\d+ terms", f"{n} terms", html)
        html = re.sub(r"The \d+ most", f"The {n} most", html)
    write(P["path"], html)

# 5) redenumirea ilustrațiilor existente (în două etape, ca numele să nu se suprapună)
for old, new in renames:
    git("mv", old, old + ".tmp")
for old, new in renames:
    git("mv", old + ".tmp", new)
for rel, svg in new_files.items():
    write(rel, svg)

# 6) cardul proiectului de pe pagina principală
js = read("assets/js/projects.js")
js = re.sub(r"importanți \d+ de termeni", f"importanți {total} de termeni", js)
js = re.sub(r"The \d+ most important", f"The {total} most important", js)
write("assets/js/projects.js", js)

print(f"Adăugați: {len(todo)} termeni. Total: {total}. Ilustrații redenumite: {len(renames)}, noi: {len(new_files)}.")
print("Nu uita: timpul de citire („~N min”) se actualizează de mână, iar în index.html și en/index.html")
print("crește numărul din projects.js?v=N, ca vizitatorii să vadă noul text.")
