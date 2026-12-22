from hashlib import sha256
from html import escape
from pathlib import Path
import json
import re
from urllib.parse import quote
from source.graphics import icon

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
CSS_VERSION = sha256((DOCS / "assets/site.css").read_bytes()).hexdigest()[:10]
CARS = json.loads((ROOT / "source/cars.json").read_text(encoding="utf-8"))
COPY = json.loads((ROOT / "source/copy.json").read_text(encoding="utf-8"))
BY_SLUG = {car["slug"]: car for car in CARS}
LANG = {"ru": "ru", "en": "en", "zh": "zh-Hans"}
LANG_NAME = {"ru": "RU", "en": "EN", "zh": "中文"}
PATH = {"ru": "", "en": "en/", "zh": "zh/"}
SITE = "https://rs-diz.github.io/DriverLux/"
TEL = "+79150010230"
MAP = "https://yandex.ru/maps/?text=" + quote("Москва, Коробейников переулок, 1")
NAV_SECTIONS = ["top", "about", "catalog", "benefits", "reviews", "faq", "contact"]
NAV_MODELS = [
    ("s-class-w223", ["S класс W223", "S-Class W223", "S 级 W223"]),
    ("s-class-w222", ["S класс W222", "S-Class W222", "S 级 W222"]),
    ("mercedes-maybach", ["Maybach 222", "Maybach 222", "迈巴赫 222"]),
    ("e-class", ["E класс", "E-Class", "E 级"]),
    ("g-class", ["G класс", "G-Class", "G 级"]),
    ("v-class", ["V класс", "V-Class", "V 级"]),
]


def text(value, lang):
    if lang == "ru":
        value = re.sub(r"(?<=\d) (?=\d{3}\b|₽|мм\b|км\b|лет\b|году\b)", "\u00a0", value)
        value = re.sub(r"(?<=\w) (?=(?:же|ли|бы)\b)", "\u00a0", value, flags=re.I)
        value = re.sub(r"(?<![\w-])([А-ЯЁа-яё]{1,3}) (?=[\w«])", r"\1" + "\u00a0", value)
        value = re.sub(r" +-(?= ) +", "\u00a0-\u00a0", value)
    return escape(value)


def attrs(value):
    return escape(value, quote=True)


def car_name(car):
    return " ".join(part for part in (car["name"], car["series"]) if part)


def route(lang, slug=None):
    return PATH[lang] + (f"cars/{slug}/" if slug else "") + "index.html"


def motion(prefix, name):
    asset = f"{prefix}assets/{name}"
    return (
        f'<video class="section-motion" data-motion="{asset}.mp4" poster="{asset}.webp" '
        'width="880" height="440" muted playsinline preload="none" aria-hidden="true"></video>'
    )


def page(lang, car=None):
    t = COPY[lang]
    slug = car["slug"] if car else None
    prefix = "../" * route(lang, slug).count("/")
    block = lambda key: text(t[key], lang)
    link = lambda locale=lang, model=None: prefix + route(locale, model)
    home = link()
    booking = "#booking"
    model_links = "".join(
        f'<a href="{link(model=model)}"{(" aria-current=page" if slug == model else "")}>{text(names[list(LANG).index(lang)], lang)}</a>'
        for model, names in NAV_MODELS
    )
    lang_links = "".join(
        f'<a href="{link(locale, slug)}" data-language hreflang="{LANG[locale]}" lang="{LANG[locale]}"'
        f'{(" aria-current=page" if locale == lang else "")}>{LANG_NAME[locale]}</a>'
        for locale in LANG
    )
    section_links = "".join(
        f'<a href="{home}#{section}">{text(name, lang)}</a>'
        for section, name in zip(NAV_SECTIONS[1:], t["nav"][1:])
    )
    fleet_links = "".join(f'<a href="{link(model=c["slug"])}">{attrs(car_name(c))}</a>' for c in CARS)
    header = f"""<header class="site-header" id="top">
      <div class="wrap header-row">
        <a class="logo" href="{home}">DriverLux</a>
        <nav class="desktop-nav" aria-label="{block('menu')}">
          <a href="{home}">{text(t['nav'][0], lang)}</a>{model_links}
        </nav>
        <a class="button button-light header-book" href="{booking}">{block('book')}</a>
        <details class="language">
          <summary aria-label="{block('language')}">{LANG_NAME[lang]} <span aria-hidden="true">⌄</span></summary>
          <div class="popover">{lang_links}</div>
        </details>
        <details class="mobile-nav">
          <summary aria-label="{block('menu')}"><span aria-hidden="true">☰</span></summary>
          <nav class="popover" aria-label="{block('menu')}"><a href="{home}">{text(t['nav'][0], lang)}</a>
            {section_links}{model_links}<a href="{booking}">{block('book')}</a>
          </nav>
        </details>
      </div>
    </header>"""
    footer_notes = "".join(f'<li>{text(item, lang)}</li>' for item in t["footer"])
    footer = f"""<footer class="site-footer">
      <div class="wrap footer-grid">
        <div><a class="logo" href="{home}">DriverLux</a><ul>{footer_notes}</ul></div>
        <nav aria-label="{block('menu')}">{section_links}</nav>
        <nav aria-label="{block('catalog')}">{fleet_links}</nav>
        <a class="back-top" href="#top"><span aria-hidden="true">↑</span>{block('top')}</a>
      </div>
    </footer>"""
    model_info = f'<p class="selected-model">{block("model")} · {attrs(car_name(car))}</p>' if car else ""
    booking_form = f"""<div class="booking-copy" id="booking">
        <h3>{block('request')}</h3>{model_info}
        <div class="form-inner">
          <form class="booking-form" hidden>
            <label for="customer-name">{block('name')}</label>
            <input id="customer-name" name="customer-name" autocomplete="name" maxlength="80" required>
            <label for="customer-phone">{block('phone')}</label>
            <input id="customer-phone" name="customer-phone" type="tel" autocomplete="tel" maxlength="35" required>
            <button class="button button-light" type="submit">{block('send')}</button>
          </form>
          <div class="receipt" hidden aria-live="polite"><p>{block('receipt')}</p><p class="receipt-data"></p></div>
          <p class="form-note">{block('formNote')} <a href="tel:{TEL}">{block('call')}</a></p>
        </div>
      </div>"""
    social_label = {"ru": "Мессенджеры и соцсети", "en": "Messengers and social media", "zh": "社交平台"}[lang]
    social_icons = "".join(
        f'<li aria-label="{name}" title="{name}">{icon(name)}</li>'
        for name in ("MAX", "Telegram", "WhatsApp", "VK")
    )
    contact_section = f"""<section class="wrap contact" id="contact">
      <div class="contact-info">
        <h2>{text(t['nav'][-1], lang)}</h2>
        <address>
          <p>{icon('pin')}{block('address')}</p>
          <p>{icon('phone')}<a href="tel:{TEL}">+7 915 001 02 30</a></p>
        </address>
        <ul class="social-icons" aria-label="{social_label}">{social_icons}</ul>
        {booking_form}
      </div>
      <div class="contact-visual">
        <a class="map-link" href="{MAP}" target="_blank" rel="noopener noreferrer">
          <img src="{prefix}assets/map.webp" alt="{block('map')}" loading="lazy"><span>{block('map')} ↗</span>
        </a>
        {motion(prefix, 'studio-profile')}
      </div>
    </section>"""

    def amount(price):
        value = f"{price:,}".replace(",", "\u00a0" if lang == "ru" else ",")
        return f"{value}\u00a0₽"

    def price(car):
        labels = [text(label, lang) for label in t["fees"]]
        rate, distance = amount(car["rate"]), amount(car["distance"])
        return f"""<p class="price">{labels[0]} · {rate}<br>{labels[1]} · {rate}<br>{labels[2]} · +{distance} {labels[3]}</p>"""

    if car:
        model = attrs(car_name(car))
        headline, description = (text(item, lang) for item in car["copy"][lang])
        main = f"""<main>
          <section class="wrap model-hero">
            <a class="back-link" href="{home}#catalog">← {block('back')}</a>
            <h1>{model}</h1><p>{attrs(car['years'])} · {block('seo')}</p>
          </section>
          <section class="model-panel">
            <div class="wrap model-grid">
              <img class="model-photo" src="{prefix}assets/{slug}.webp" alt="{model}">
              <div><h2>{headline}</h2><p class="model-description">{description}</p>{price(car)}
                <a class="button button-dark" href="{booking}">{block('order')}</a>
                <a class="source-link" href="{attrs(car['source'])}" target="_blank" rel="noopener noreferrer">{block('source')} ↗</a>
              </div>
            </div>
          </section>
          {contact_section}
        </main>"""
        seo = f"{car_name(car)} | {t['seo']}"
        description_meta = car["copy"][lang][1]
    else:
        cards = []
        for entry in CARS:
            model = attrs(car_name(entry))
            model_url = link(model=entry["slug"])
            cards.append(f"""<article class="car-card">
              <a href="{model_url}" aria-label="{model}"><img src="{prefix}assets/{entry['slug']}.webp" alt="{model}" loading="lazy"></a>
              <h3>{model}<br>{attrs(entry['years'])}</h3>{price(entry)}
              <div class="car-actions">
                <a class="button button-dark" href="{model_url}#booking" aria-label="{block('order')} · {model}">{block('order')}</a>
                <a class="button button-outline" href="{model_url}" aria-label="{block('more')} · {model}">{block('more')}</a>
              </div>
            </article>""")
        benefits = "".join(
            f'<div>{icon(symbol)}<p>{text(label, lang)}</p></div>'
            for symbol, label in zip(["insured", "guard", "policy", "chauffeur"], t["benefits"])
        )
        stats = "".join(f'<div><strong>{text(value, lang)}</strong><p>{text(label, lang)}</p></div>'
                        for value, label in zip(t["metrics"], t["metricLabels"]))
        reviews = "".join(
            f'<blockquote><p>{text(author, lang)}</p><img src="{prefix}assets/author-{n}.webp" alt="" loading="lazy">'
            f'<div class="stars" aria-label="5 / 5">★★★★★</div><p>{block("reviewService")}</p><p>{text(body, lang)}</p></blockquote>'
            for n, (author, body) in enumerate(zip(t["reviewAuthors"], t["reviewBodies"]), 1)
        )
        detail = (
            f'<img src="{prefix}assets/review-screenshot.webp" alt="{block("reviews")}" loading="lazy" class="ratings-proof">'
            if lang == "ru" else
            '<div class="rating-panel rating-quotes">' +
            "".join(f'<p><span class="stars" aria-hidden="true">★★★★★</span><br>{text(body, lang)}</p>' for body in t["extraReviews"]) +
            '</div>'
        )
        faq = "".join(f'<details{" open" if index == 0 else ""}><summary>{text(question, lang)}</summary><p>{text(answer, lang)}</p></details>'
                      for index, (question, answer) in enumerate(zip(t["questions"], t["answers"])))
        hero = [text(item, lang) for item in t["hero"]]
        about = [text(item, lang) for item in t["about"]]
        main = f"""<main>
          <section class="wrap hero">
            <div class="hero-title"><h1>{hero[0]}<br>{hero[1]}</h1><p>{hero[2]}</p></div>
            <div class="hero-actions">
              <a class="button button-light" href="{booking}">{block('book')}</a>
              <a class="button button-outline" href="#catalog">{block('choose')}</a>
            </div>
            <img class="hero-image" src="{prefix}assets/hero.webp" alt="Mercedes-Benz" fetchpriority="high" width="1920" height="768">
          </section>
          <section class="wrap about" id="about">
            <div><h2>{about[0]}</h2><p>{about[1]}</p><p>{about[2]}</p></div>
            <div class="about-secondary"><p>{about[3]}</p><p>{about[4]}</p><p>{about[5]}</p><strong>{about[6]}</strong>
              {motion(prefix, 'headlight')}</div>
          </section>
          <section class="catalog" id="catalog"><div class="wrap"><h2>{block('catalog')}</h2><div class="car-grid">{"".join(cards)}</div></div></section>
          <section class="wrap benefits" id="benefits"><h2>{block('advantages')}</h2>
            <div class="benefits-body">
              <div class="benefits-grid">{benefits}</div><div class="metrics">{stats}</div>
              {motion(prefix, 'night-drive')}
            </div>
          </section>
          <section class="wrap reviews" id="reviews"><h2>{block('reviews')}</h2>
            <div class="rating-grid">
              <div class="rating-panel"><div><strong>5,0</strong> <span class="stars" aria-hidden="true">★★★★★</span></div><p>{block('rating')}</p>
                <div class="rating-bars" aria-hidden="true">
                  {"".join(f'<div><span class="stars">{"★"*n}<i>{"★"*(5-n)}</i></span><b></b><span>{15 if n==5 else 0}</span></div>' for n in range(5,0,-1))}
                </div>
              </div>{detail}
            </div><div class="review-grid">{reviews}</div>
            <details class="review-more"><summary class="button button-light">{block('reviewMore')}</summary>
              <div>{"".join(f'<p>★★★★★<br>{text(body, lang)}</p>' for body in t["extraReviews"][:1])}</div>
            </details>
          </section>
          <section class="wrap faq" id="faq"><h2>{block('faq')}</h2>{faq}</section>
          {contact_section}
        </main>"""
        seo, description_meta = t["seo"], t["hero"][2]

    alternates = "".join(
        f'<link rel="alternate" hreflang="{LANG[locale]}" href="{SITE + route(locale, slug)}">'
        for locale in LANG
    )
    return f"""<!doctype html>
<html lang="{LANG[lang]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#141414">
  <title>{attrs(seo)} | DriverLux</title>
  <meta name="description" content="{attrs(description_meta)}">
  <link rel="canonical" href="{SITE + route(lang, slug)}">{alternates}
  <link rel="alternate" hreflang="x-default" href="{SITE + route('ru', slug)}">
  <link rel="stylesheet" href="{prefix}assets/site.css?v={CSS_VERSION}">
  <script src="{prefix}assets/site.js" defer></script>
</head>
<body>
{header}
{main}
{footer}
</body>
</html>
"""


def main():
    for lang in LANG:
        for car in [None, *CARS]:
            path = DOCS / route(lang, car["slug"] if car else None)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(page(lang, car), encoding="utf-8", newline="\n")
    (DOCS / ".nojekyll").touch()


if __name__ == "__main__":
    main()
