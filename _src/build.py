#!/usr/bin/env python3
"""Assemble les pages du site : en-tete et pied de page communs + corps de page.
Usage : python3 _src/build.py  (depuis la racine du site)
Modifier les textes dans _src/pages/*.html, puis relancer ce script."""
import pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src" / "pages"
SITE_URL = "https://www.agritechprovence.com"
LINKEDIN = "https://www.linkedin.com/company/agritech-provence/"
INSTAGRAM = "https://www.instagram.com/agritech_provence"

PAGES = [
    # fichier, titre, description, entree de menu
    ("index.html", "Agritech Provence | Drone et IA pour les vignes bio de Provence",
     "Agritech Provence survole les vignes bio de Provence avec un drone multispectral et une intelligence artificielle, et dit aux vignerons où aller voir.", "accueil"),
    ("solution.html", "Notre solution | Agritech Provence",
     "Mildiou, oïdium, flavescence dorée, manquants : notre méthode de détection par drone multispectral, de la carte au terrain.", "solution"),
    ("ia.html", "Notre IA | Agritech Provence",
     "Comment l'intelligence artificielle d'Agritech Provence apprend vol après vol, ce qu'elle fait, ce qu'elle ne fait pas, et à qui appartiennent les images.", "ia"),
    ("resultats.html", "Résultats 2026 | Agritech Provence",
     "Ce que le drone a vu dans les vignes : premiers résultats de la campagne 2026, présentés par cépage.", "resultats"),
    ("equipe.html", "À propos | Agritech Provence",
     "Une jeune entreprise d'Apt, deux télépilotes, des partenaires de recherche et des vignerons engagés.", "equipe"),
    ("prix.html", "Prix et soutiens | Agritech Provence",
     "Lauréate Coup de cœur Crédit Agricole Alpes Provence (IA), 101 Femmes Entrepreneures, Be a Boss Women Tour, Bpifrance, Initiative Terres de Vaucluse, Force Femmes.", "prix"),
    ("presse.html", "Presse | Agritech Provence",
     "Articles, communiqués et kit presse d'Agritech Provence.", "presse"),
    ("contact.html", "Contact | Agritech Provence",
     "Vigneron, journaliste, institution ou partenaire : parlons de vos vignes.", "contact"),
    ("actualites.html", "Actualités et veille | Agritech Provence",
     "Articles d'Agritech Provence et revue de veille hebdomadaire sur la vigne et le drone, classée par catégorie, mots clés et date, avec résumé, analyse et lien vers la source.", "actualites"),
    ("mentions-legales.html", "Mentions légales | Agritech Provence",
     "Mentions légales et données personnelles du site Agritech Provence.", None),
    ("404.html", "Page introuvable | Agritech Provence", "Cette page n'existe pas.", None),
]

MENU = [("solution", "solution.html", "Notre solution"), ("ia", "ia.html", "Notre IA"), ("resultats", "resultats.html", "Résultats 2026"),
        ("equipe", "equipe.html", "À propos"), ("prix", "prix.html", "Prix et soutiens"),
        ("actualites", "actualites.html", "Actualités"), ("presse", "presse.html", "Presse")]

# Version anglaise : corps de page dans _src/pages/en/, pages generees dans en/
EN_SRC = SRC / "en"
EN_PAGES = [
    ("index.html", "Agritech Provence | Drones and AI for organic vineyards in Provence",
     "Agritech Provence flies a multispectral drone over organic vineyards in Provence and uses artificial intelligence to tell winegrowers where to look.", "accueil"),
    ("solution.html", "Our solution | Agritech Provence",
     "Downy mildew, powdery mildew, flavescence dorée, missing vines: how we detect disease hotspots with a multispectral drone, from the map to the field.", "solution"),
    ("ia.html", "Our AI | Agritech Provence",
     "How Agritech Provence's artificial intelligence learns flight after flight, what it does, what it does not, and who owns the images.", "ia"),
    ("resultats.html", "2026 results | Agritech Provence",
     "What the drone saw in the vineyards: first results of the 2026 season, presented by grape variety.", "resultats"),
    ("equipe.html", "About | Agritech Provence",
     "A young company from Apt, in the Luberon, founded by a drone pilot and backed by committed winegrowers.", "equipe"),
    ("prix.html", "Awards and support | Agritech Provence",
     "Crédit Agricole Alpes Provence AI award (Jury's Favourite), 101 Femmes Entrepreneures, Be a Boss Women Tour, Bpifrance, Initiative Terres de Vaucluse, Force Femmes.", "prix"),
    ("presse.html", "Press | Agritech Provence",
     "Press coverage, press releases and press kit of Agritech Provence.", "presse"),
    ("contact.html", "Contact | Agritech Provence",
     "Winegrower, journalist, institution or partner: let's talk about your vineyards.", "contact"),
]
EN_FILES = {f for f, *_ in EN_PAGES}
MENU_EN = [("solution", "solution.html", "Our solution"), ("ia", "ia.html", "Our AI"), ("resultats", "resultats.html", "2026 results"),
           ("equipe", "equipe.html", "About"), ("prix", "prix.html", "Awards"),
           ("presse", "presse.html", "Press")]
PRESS_LABELS_EN = {"Lire l'article": "Read (in French)", "Lire le post": "Read the post (in French)",
                   "Voir le reel": "Watch the reel", "Voir le magazine": "See the magazine",
                   "Lire et regarder": "Read and watch (in French)", "Regarder le reportage": "Watch the report (in French)",
                   "Écouter": "Listen (in French)", "Regarder": "Watch (in French)"}
DATES_EN = [("janv.", "Jan"), ("févr.", "Feb"), ("mars", "Mar"), ("avr.", "Apr"), ("mai", "May"), ("juin", "Jun"),
            ("juil.", "Jul"), ("août", "Aug"), ("sept.", "Sep"), ("oct.", "Oct"), ("nov.", "Nov"), ("déc.", "Dec"),
            ("n° 132, automne 2026", "No. 132, autumn 2026")]

# Anciennes adresses (site Google Sites) -> nouvelles pages
REDIRECTS = {"home": "", "a-propos": "equipe.html"}

ICON_LI = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="#CFE07A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg>'
ICON_IG = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="#CFE07A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.5"/></svg>'


def page(fname, title, desc, key, body, lang="fr"):
    en = lang == "en"
    P = "../" if en else ""
    cur = ' aria-current="page"'
    items = "\n".join(
        f'<li><a href="{href}"{cur if k == key else ""}>{label}</a></li>'
        for k, href, label in (MENU_EN if en else MENU))
    if en:
        items += f'\n<li><a href="../{fname}" hreflang="fr" lang="fr" aria-label="Version française">FR</a></li>'
        body = body.replace('src="assets/', 'src="../assets/')
    else:
        target = fname if fname in EN_FILES else "index.html"
        items += f'\n<li><a href="en/{target}" hreflang="en" lang="en" aria-label="English version">EN</a></li>'
    alt = ""
    if fname in EN_FILES:
        path = "" if fname == "index.html" else fname
        alt = (f'<link rel="alternate" hreflang="fr" href="{SITE_URL}/{path}">\n'
               f'<link rel="alternate" hreflang="en" href="{SITE_URL}/en/{path}">\n')
    contact_cur = ' aria-current="page"' if key == "contact" else ""
    extra_js = f'\n<script src="{P}assets/js/form.js"></script>' if key == "contact" else ""
    if fname == "actualites.html":
        extra_js = '\n<script src="assets/js/veille.js"></script>'
    canonical = SITE_URL + "/" + ("en/" if en else "") + ("" if fname == "index.html" else fname)
    T = {"skip": "Skip to content" if en else "Aller au contenu",
         "tag": "Drone · multispectral · AI" if en else "Drone · multispectral · IA",
         "foot": ("Agritech Provence · Drones and artificial intelligence for organic vineyards in Provence · Apt, France" if en
                  else "Agritech Provence · Drone et intelligence artificielle pour les vignes bio de Provence · Apt, Vaucluse"),
         "sec": "Secondary links" if en else "Liens secondaires",
         "press": "Press" if en else "Presse",
         "legal": '<a href="../mentions-legales.html" hreflang="fr">Legal notice (FR)</a>' if en else '<a href="mentions-legales.html">Mentions légales</a>',
         "logo": "Agritech Provence logo" if en else "Logo Agritech Provence"}
    body = body.replace("{{LINKEDIN}}", LINKEDIN).replace("{{INSTAGRAM}}", INSTAGRAM) \
               .replace("{{ICON_LI}}", ICON_LI).replace("{{ICON_IG}}", ICON_IG)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
{alt}
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE_URL}/assets/img/mildiou-foyers.jpg">
<meta property="og:locale" content="{"en_GB" if en else "fr_FR"}">
<link rel="icon" type="image/svg+xml" href="{P}assets/img/logo-symbole.svg">
<link rel="icon" type="image/png" href="{P}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{P}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Source+Sans+3:wght@400;600&family=JetBrains+Mono:wght@400&display=swap">
<link rel="stylesheet" href="{P}assets/css/style.css">
</head>
<body>
<a class="skip" href="#contenu">{T["skip"]}</a>
<header class="site-header">
<div class="wrap nav">
<a class="brand" href="index.html"><img src="{P}assets/img/logo-horizontal.svg" alt="{T["logo"]}" width="158" height="60"></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<ul class="menu" id="menu">
{items}
<li><a class="btn btn--nuit" href="contact.html"{contact_cur}>Contact</a></li>
</ul>
</div>
</header>
<main id="contenu">
{body.strip()}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="brand-mini"><img src="{P}assets/img/logo-horizontal.svg" alt="" width="126" height="48"><span>{T["foot"]}</span></div>
<nav aria-label="{T["sec"]}"><a href="{LINKEDIN}">LinkedIn</a><a href="{INSTAGRAM}">Instagram</a><a href="presse.html">{T["press"]}</a>{T["legal"]}</nav>
</div>
</footer>
<script src="{P}assets/js/nav.js"></script>{extra_js}
</body>
</html>
'''


# Revue de presse, du plus recent au plus ancien. url = None tant que le lien n'est pas connu.
PRESS = [
    # (media, date, titre, url, libelle du lien, affiche en page d'accueil)
    ("Terre&amp;Toi média · YouTube", "31 déc. 2026", "Julie la pro de l'agritech",
     "https://www.youtube.com/watch?v=Z_eCaNvSqfg", "Regarder", False),
    ("L'Écho du Mardi", "31 déc. 2026", "L'IA au service du territoire : l'entreprise vauclusienne Agritech Provence récompensée",
     "https://www.echodumardi.com/economie/lia-au-service-du-territoire-lentreprise-vauclusienne-agritech-provence-recompensee/", "Lire l'article", False),
    ("Le Boukin Luberon · Instagram", "29 déc. 2026", "De la tech à la terre, partie 1 : interview de Julie Demarigny",
     "https://www.instagram.com/p/DhihhIns_ge/", "Regarder", False),
    ("Made in Marseille", "18 déc. 2026", "Quatre start-ups régionales primées pour leurs innovations en intelligence artificielle",
     "https://madeinmarseille.net/actualite/216791-intelligence-artificielle-start-ups-caap/", "Lire l'article", False),
    ("Gomet'", "17 déc. 2026", "IA et territoire : le Crédit Agricole Alpes Provence prime quatre start-up",
     "https://gomet.net/ia-et-territoire-le-credit-agricole-alpes-provence/", "Lire l'article", False),
    ("Bloom Agritech", "9 déc. 2026", "Comment mieux détecter les maladies de la vigne ? « En mutualisant les images recueillies par drone », répond Julie Demarigny",
     "https://www.bloom-agritech.com/fr/article/comment-mieux-detecter-les-maladies-de-la-vigne-en-mutualisant-les-images-recueillies-par-drone-repond-julie-demarigny-56830", "Lire l'article", False),
    ("Terre&amp;Toi média · YouTube", "14 nov. 2026", "Apt. Julie Demarigny : lauréate grâce à sa technique drone + IA, pour l'agriculture",
     "https://www.youtube.com/watch?v=hDHnaTlQX40", "Regarder", False),
    ("Vaucluse Agricole", "12 nov. 2026", "Dans les vignes, des drones pour mieux détecter les maladies",
     "https://www.vaucluse-agricole.com/article/dans-les-vignes-des-drones-pour-mieux-detecter-les-maladies_1482016", "Lire l'article", False),
    ("Force Femmes · LinkedIn", "3 nov. 2026", "Interview de Julie Demarigny : « ne jamais rien lâcher »",
     "https://lnkd.in/p/dpwk-u8C", "Lire le post", False),
    ("Vaucluse Agricole · Instagram", "30 oct. 2026", "Et si les drones devenaient les prochains alliés des viticulteurs ?",
     "https://www.instagram.com/reel/DfHO6WAo7I0/", "Voir le reel", False),
    ("Vaucluse le Mag", "n° 132, automne 2026", "Agritech Provence, des drones pour veiller sur les vignes",
     "https://www.vaucluse.fr/information-transversale/publications-131", "Voir le magazine", False),
    ("L'Écho du Mardi", "26 oct. 2026", "Agritech Provence : un drone et de l'intelligence artificielle au service de la viticulture",
     "https://www.echodumardi.com/economie/video-agritech-provence-un-drone-et-de-lintelligence-artificielle-au-service-de-la-viticulture/", "Lire et regarder", True),
    ("France 3 Provence-Alpes-Côte d'Azur", "24 oct. 2026", "Un drone et l'IA pour surveiller les vignes du Vaucluse",
     "https://www.youtube.com/watch?v=4n-f7c0yZIA", "Regarder le reportage", True),
    ("La Provence", "6 oct. 2026", "Avec son drone, Agritech Provence décèle les maladies de la vigne vauclusienne",
     "https://www.laprovence.com/article/ecoplanete/51222930973722/avec-son-drone-agritech-provence-decele-les-maladies-de-la-vigne-vauclusienne", "Lire l'article", True),
    ("Les Rebondisseurs Français", "28 sept. 2026", "Be a Boss Women Tour 2026 : le rebond au cœur de l'entrepreneuriat féminin",
     "https://www.lesrebondisseursfrancais.fr/be-a-boss-women-tour-2026-le-rebond-au-coeur-de-lentrepreneuriat-feminin/", "Lire l'article", False),
    ("Be a Boss", "25 sept. 2026", "Be a boss Awards 2026 : les trois lauréates de la 12e édition",
     "https://www.beaboss.fr/actualites-1056/be-a-boss-awards-2026-les-trois-laureates-de-la-12e-edition-55929", "Lire l'article", False),
    ("Vaucluse Hebdo", "22 sept. 2026", "Apt : Julie Demarigny révolutionne l'agriculture avec Agritech Provence",
     "https://mesinfos.fr/84400-apt/apt-julie-demarigny-revolutionne-l-agriculture-avec-agritech-provence-339279.html", "Lire l'article", False),
    ("Presse Agence", "8 sept. 2026", "Le concours « 101 femmes » dévoile ses lauréates 2026",
     "https://presseagence.fr/paris-entrepreneuriat-feminin-le-concours-101-femmes-devoile-ses-laureates-2026/", "Lire l'article", False),
    ("Immo Project", "22 juil. 2026", "Rencontre les finalistes du Be a Boss Women Tour Sud",
     "https://www.immoproject.fr/rencontre-les-finalistes-du-be-a-boss-women-tour-sud-qui-dominera/", "Lire l'article", False),
    ("Be a Boss", "6 juil. 2026", "Be a Boss Women Tour Sud : les finalistes !",
     "https://www.beaboss.fr/creation-dentreprise-1024/be-a-boss-women-tour-sud-deux-entrepreneures-selectionnees-55443", "Lire l'article", False),
    ("ICI Vaucluse", "2026", "Des drones expérimentés pour surveiller les vignes de Vaucluse",
     "https://www.ici.fr/emissions/l-info-d-ici-ici-vaucluse/des-drones-experimentes-pour-surveiller-les-vignes-de-vaucluse-9517578", "Écouter", False),
    # A garder en dernier (demande de Julie)
    ("La Marseillaise", "23 oct. 2026", "Des drones et l'IA pour traquer les maladies de la vigne",
     "https://www.lamarseillaise.fr/economie/des-drones-et-l-ia-pour-traquer-les-maladies-de-la-vigne-CJ20834116", "Lire l'article", False),
]


def press_card(m, d, t, url, label, home=False):
    inner = f'<span class="eyebrow">{m} · {d}</span><span class="card-title">{html.escape(t)}</span>'
    if url:
        return f'<a class="card" href="{url}">{inner}<span class="lien">{label}</span></a>'
    return f'<div class="card">{inner}</div>'


def press_card_en(m, d, t, url, label, home=False):
    for a, b in DATES_EN:
        d = d.replace(a, b)
    return press_card(m, d, t, url, PRESS_LABELS_EN.get(label, label), home)


POSTS_DIR = ROOT / "_src" / "posts"
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def load_posts():
    """Chaque article : _src/posts/<slug>.html, commencant par un commentaire JSON
    <!--{"title":..., "date":"AAAA-MM-JJ", "category":..., "summary":..., "image":...}-->"""
    import json, re
    posts = []
    for f in POSTS_DIR.glob("*.html"):
        txt = f.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(.*?)-->", txt, re.S)
        meta = json.loads(m.group(1))
        meta["slug"] = f.stem
        meta["body"] = txt[m.end():]
        y, mo, d = meta["date"].split("-")
        meta["date_fr"] = f"{int(d)} {MOIS[int(mo) - 1]} {y}"
        posts.append(meta)
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def card(p):
    img = f'<img src="{p["image"]}" alt="" loading="lazy" style="aspect-ratio:16/9;object-fit:cover;border-radius:6px;background:#000">' if p.get("image") else ""
    return (f'<a class="card" href="article-{p["slug"]}.html">{img}<span class="eyebrow">{p["category"]} · {p["date_fr"]}</span>'
            f'<span class="card-title">{html.escape(p["title"])}</span><span class="muted" style="font-size:16px">{html.escape(p["summary"])}</span>'
            f'<span class="lien">Lire</span></a>')


def article_body(p):
    return f'''<article>
<section class="section--nuit"><div class="wrap page-hero stack narrow" style="margin-left:auto;margin-right:auto">
<p class="eyebrow"><a href="actualites.html" style="color:inherit">Actualités</a> · {p["category"]} · {p["date_fr"]}</p>
<h1 style="font-size:clamp(34px,4.6vw,52px)">{html.escape(p["title"])}</h1>
<p class="lead muted">{html.escape(p["summary"])}</p>
</div></section>
<section class="section"><div class="wrap narrow prose">
{p["body"].strip()}
<p style="margin-top:48px"><a class="btn btn--nuit" href="actualites.html">Toutes les actualités</a></p>
</div></section>
</article>'''


VEILLE_FILE = ROOT / "_src" / "veille.json"
VEILLE_CATS = ["Réglementaire", "Agricole", "Technique", "Agronomique"]


def date_fr(iso):
    y, mo, d = iso.split("-")
    return f"{int(d)} {MOIS[int(mo) - 1]} {y}"


def load_veille():
    """Revue de veille : _src/veille.json, une entree par actualite retenue.
    Champs : date (publication de la source, AAAA-MM-JJ), semaine (lundi de la veille),
    categorie (une de VEILLE_CATS), titre, source, url, pays, mots_cles (liste), resume, lecture."""
    import json
    items = json.loads(VEILLE_FILE.read_text(encoding="utf-8")) if VEILLE_FILE.exists() else []
    for it in items:
        if it["categorie"] not in VEILLE_CATS:
            raise ValueError(f"Catégorie inconnue : {it['categorie']} ({it['titre']})")
    return sorted(items, key=lambda it: (it["semaine"], it["date"]), reverse=True)


def veille_item(it):
    e = html.escape
    kws = [k.lower() for k in it.get("mots_cles", [])]
    tags = "".join(f"<li>{e(k)}</li>" for k in it.get("mots_cles", []))
    lecture = f'<p class="veille-lecture"><b>Notre lecture</b> : {e(it["lecture"])}</p>' if it.get("lecture") else ""
    return (f'<article class="card veille-item" data-cat="{e(it["categorie"])}" data-kw="{e("|".join(kws))}" '
            f'data-mois="{it["date"][:7]}">'
            f'<p class="eyebrow">{e(it["categorie"])} · {e(it.get("pays", ""))} · <time datetime="{it["date"]}">{date_fr(it["date"])}</time></p>'
            f'<h3 class="card-title">{e(it["titre"])}</h3>'
            f'<p>{e(it["resume"])}</p>{lecture}'
            f'<ul class="tags">{tags}</ul>'
            f'<p class="veille-source">Source : <a href="{e(it["url"])}" rel="noopener">{e(it["source"])}</a></p>'
            f'</article>')


def veille_blocks(items):
    """Renvoie les remplacements des marqueurs {{VEILLE...}} de la page Actualités."""
    e = html.escape
    weeks = []
    for it in items:
        if not weeks or weeks[-1][0] != it["semaine"]:
            weeks.append((it["semaine"], []))
        weeks[-1][1].append(it)
    sections = "\n".join(
        f'<section class="veille-semaine stack"><h3>Semaine du {date_fr(w)}</h3>'
        f'<div class="press-list">{"".join(veille_item(it) for it in lst)}</div></section>'
        for w, lst in weeks)
    cats = "\n".join(f'<button type="button" class="veille-chip" aria-pressed="false" data-val="{e(c)}">{c}</button>' for c in VEILLE_CATS)
    kws = {}
    for it in items:
        for k in it.get("mots_cles", []):
            kws.setdefault(k.lower(), k)
    kw_opts = "\n".join(f'<option value="{e(k)}">{e(v)}</option>' for k, v in sorted(kws.items()))
    mois = sorted({it["date"][:7] for it in items}, reverse=True)
    mois_opts = "\n".join(f'<option value="{m}">{MOIS[int(m[5:]) - 1].capitalize()} {m[:4]}</option>' for m in mois)
    return {"{{VEILLE}}": sections, "{{VEILLE_CATS}}": cats, "{{VEILLE_KW}}": kw_opts, "{{VEILLE_MOIS}}": mois_opts}


def main():
    urls = []
    posts = load_posts()
    veille = veille_blocks(load_veille())
    for p in posts:
        fname = f"article-{p['slug']}.html"
        (ROOT / fname).write_text(page(fname, p["title"] + " | Agritech Provence", p["summary"], "actualites", article_body(p)), encoding="utf-8")
        urls.append(SITE_URL + "/" + fname)
    cards_all = "\n".join(card(p) for p in posts)
    cards_latest = "\n".join(card(p) for p in posts[:3])
    for fname, title, desc, key in PAGES:
        body = (SRC / fname).read_text(encoding="utf-8").replace("{{POSTS}}", cards_all).replace("{{LATEST}}", cards_latest).replace("{{PRESS}}", "\n".join(press_card(*x) for x in PRESS)).replace("{{PRESS3}}", "\n".join(press_card(*x) for x in PRESS if x[5]))
        for k, v in veille.items():
            body = body.replace(k, v)
        (ROOT / fname).write_text(page(fname, title, desc, key, body), encoding="utf-8")
        if fname != "404.html":
            urls.append(SITE_URL + "/" + ("" if fname == "index.html" else fname))
    (ROOT / "en").mkdir(exist_ok=True)
    for fname, title, desc, key in EN_PAGES:
        body = (EN_SRC / fname).read_text(encoding="utf-8")
        body = body.replace("{{PRESS}}", "\n".join(press_card_en(*x) for x in PRESS)).replace(
            "{{PRESS3}}", "\n".join(press_card_en(*x) for x in PRESS if x[5]))
        (ROOT / "en" / fname).write_text(page(fname, title, desc, key, body, "en"), encoding="utf-8")
        urls.append(SITE_URL + "/en/" + ("" if fname == "index.html" else fname))
    # Anciennes adresses du site Google Sites : redirections vers les nouvelles pages
    for old, new in REDIRECTS.items():
        d = ROOT / old
        d.mkdir(exist_ok=True)
        target = SITE_URL + "/" + new
        (d / "index.html").write_text(
            '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
            f'<link rel="canonical" href="{target}">'
            '<meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={target}">'
            f'<script>location.replace("{target}")</script>'
            '<title>Agritech Provence</title></head>'
            f'<body><p><a href="{target}">Agritech Provence</a></p></body></html>\n', encoding="utf-8")
    # Ancienne adresse de la revue de veille : redirige vers la section de la page Actualités
    (ROOT / "veille.html").write_text(
        '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8">'
        f'<link rel="canonical" href="{SITE_URL}/actualites.html#veille">'
        '<meta name="robots" content="noindex">'
        '<meta http-equiv="refresh" content="0; url=actualites.html#veille">'
        '<title>Revue de veille | Agritech Provence</title></head>'
        '<body><p><a href="actualites.html#veille">Revue de veille</a></p></body></html>\n', encoding="utf-8")
    sm = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print("ok", len(PAGES), "pages")


if __name__ == "__main__":
    main()
