"""Builds team.html. Run from the homepage folder:  python3 _build/build_team.py .
Shell (head, header, footer) comes from services.html, like the other generators.
Page plan from the Moxi Website Map: hover each photo for an about-me, plus name,
direct booking link, Instagram handle and service menu for each person.

To fill someone in: replace None with their text (or link) below and rebuild.
Anything left as None shows as "coming soon" and carries a data-todo attribute."""
import html, sys, pathlib, re

SITE = pathlib.Path(sys.argv[1])
BOOK = "https://moxistudios.glossgenius.com"

MENUS = {
    "manicures": ("manicures.html", "Manicures"),
    "pedicures": ("pedicures.html", "Pedicures"),
    "waxing": ("waxing.html", "Waxing"),
    "lashes-brows": ("lashes-brows.html", "Lashes &amp; brows"),
    "pmu": ("permanent-makeup.html", "Permanent makeup"),
}

# The about-me questions, in the order they show on the card.
ABOUT = [
    ("why", "Why I do this"),
    ("free_time", "Off the clock"),
    ("favorite_service", "Favorite service"),
    ("coffee", "Coffee order"),
    ("products", "Products I swear by"),
]

TEAM = [
    {
        "id": "angelina", "name": "Angelina", "role": "Co-owner. Nails.",
        "intro": "Angelina runs nails at Moxi, with Russian and European-style cuticle work and structured gel that keeps your natural nails healthy.",
        "menus": ["manicures", "pedicures"],
        "book": None, "instagram": "nailsbyangelinab",
        "about": {},
    },
    {
        "id": "jessica", "name": "Jessica", "role": "Co-owner. Esthetics and permanent makeup.",
        "intro": "Jessica has 15+ years of experience and does every permanent makeup service at Moxi, along with waxing, lash lifts and brows.",
        "menus": ["waxing", "lashes-brows", "pmu"],
        "book": None, "instagram": "thejaxwaxlady",
        "about": {},
    },
    {
        "id": "emily", "name": "Emily", "role": "Front desk. Esthetics student.",
        "intro": None,
        "menus": [],
        "book": None, "instagram": None,
        "about": {},
    },
    # Hannah is hidden for now (still working elsewhere). Uncomment to bring her back.
    # {
    #     "id": "hannah", "name": "Hannah", "role": "Nails.",
    #     "intro": None,
    #     "menus": ["manicures", "pedicures"],
    #     "book": None, "instagram": "nailtechhannah",
    #     "about": {},
    # },
    {
        "id": "kennedy", "name": "Kennedy", "role": "Waxing.",
        "intro": None,
        "menus": ["waxing"],
        "book": None, "instagram": "waxbykennedyjax",
        "about": {},
    },
]

SOON = "Coming soon"


def about_panel(p):
    rows = []
    for key, label in ABOUT:
        val = p["about"].get(key)
        dd = val if val else f'<span class="soon" data-todo="bio-{p["id"]}-{key}">{SOON}</span>'
        rows.append(f"              <div><dt>{label}</dt><dd>{dd}</dd></div>")
    return "\n".join(rows)


def person(p):
    pid, name = p["id"], p["name"]
    intro = (f'<p class="person__intro">{p["intro"]}</p>' if p["intro"]
             else f'<p class="person__intro soon" data-todo="intro-{pid}">Intro coming soon.</p>')
    menus = ""
    if p["menus"]:
        links = "".join(f'<li><a href="{MENUS[m][0]}">{MENUS[m][1]}</a></li>' for m in p["menus"])
        menus = f'''
          <div class="person__menus">
            <h3>{name}’s menu</h3>
            <ul>{links}</ul>
          </div>'''
    book = ""
    if p["menus"]:
        href = p["book"] or BOOK
        todo = "" if p["book"] else f' data-todo="book-{pid}"'
        book = f'<a class="pill pill--solid" href="{href}"{todo}>Book with {name}</a>'
    if p["instagram"]:
        handle = p["instagram"].lstrip("@")
        gram = f'<a class="text-link" href="https://www.instagram.com/{handle}/">@{handle}</a>'
    else:
        gram = f'<span class="soon" data-todo="instagram-{pid}">Instagram coming soon</span>'
    return f'''      <li class="person" id="{pid}">
        <div class="person__card">
          <figure class="photo person__photo">
            <div class="photo__slot" data-todo="photo"><span>Portrait</span>{name}</div>
          </figure>
          <button class="person__toggle" type="button" aria-expanded="false" aria-controls="{pid}-about">About {name}</button>
          <div class="person__about" id="{pid}-about">
            <p class="person__about-name">{name}</p>
            <dl>
{about_panel(p)}
            </dl>
          </div>
        </div>
        <div class="person__info">
          <h2>{name}</h2>
          <p class="person__role">{p["role"]}</p>
          {intro}{menus}
          <div class="person__actions">{book}{gram}</div>
        </div>
      </li>
'''


src = (SITE / "services.html").read_text()
pre = src[:src.index("  <main id=\"main\">")]
post = src[src.index("  </main>") + len("  </main>"):]
title = "Team | Moxi Studios, Avondale, Jacksonville"
desc = ("Meet the Moxi Studios team: nail artists, estheticians and permanent makeup "
        "in a private one-on-one studio in Avondale, Jacksonville.")
head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", pre, flags=re.S)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', head)
head = head.replace(' aria-current="page"', '').replace('<a href="team.html">', '<a href="team.html" aria-current="page">')

main = f'''  <main id="main">
    <header class="page-head">
      <h1>Team</h1>
      <p>One client, one provider, one private suite. Here’s who you’ll see. Hover a photo, or tap “About,” to get to know each of us.</p>
    </header>

    <!-- Generated by _build/build_team.py. Edit the team there, not here. -->

    <ul class="people-page">
{"".join(person(p) for p in TEAM)}      <li class="person join">
        <a class="join__link" href="careers.html" aria-label="Join our team: see career opportunities">
          <span class="join__box" aria-hidden="true"><span class="join__script">Join our team</span><span class="join__plus">+</span></span>
        </a>
        <div class="person__info">
          <h2>You?</h2>
          <p class="person__role">Join our team.</p>
          <p class="person__intro">Love this work as much as we do? We’d love to hear from you.</p>
          <div class="person__actions"><a class="pill" href="careers.html">See career opportunities</a></div>
        </div>
      </li>
    </ul>

    <section class="book-note" aria-labelledby="book-note-title">
      <h2 id="book-note-title">Not sure who to book?</h2>
      <p>Prices start at our Level 1 rate and vary by provider, based on experience, certifications and training. You’ll see each provider’s price when you book.</p>
      <div class="book-note__actions">
        <a class="pill pill--solid" href="{BOOK}">Book an appointment</a>
        <a class="text-link" href="services.html">See all services</a>
      </div>
    </section>
'''
(SITE / "team.html").write_text(head + main + "  </main>" + post)
print("built team.html:", len(TEAM), "people")
