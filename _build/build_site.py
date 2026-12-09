"""Builds services.html (overview) and one page per service type.
Prices/times: nails from angelinabudnik.glossgenius.com, everything else from
thejaxwaxbabes.glossgenius.com, both pulled 2026-12-08.
Usage: python3 build_site.py <site dir>   (reads the page shell from services.html)"""
import re, sys, pathlib

SITE = pathlib.Path(sys.argv[1])
BOOK = "https://moxistudios.glossgenius.com"
LEVEL_NOTE = ("Prices start at our Level 1 rate. Providers at higher levels have more years of experience, "
              "more certifications and advanced training, so their services start higher. You’ll see the "
              "exact price when you choose your provider at booking.")

# ---------- data ----------
# G(group name, [(name, price, time, description)], optional group note)
# Prices are the lowest "from" price on each provider's GlossGenius page.
def G(name, items, note=""):
    return (name, items, note)


MANICURES = [
    G("Manicures", [
        ("Structured gel manicure", "$75+", "90 min", "Detailed Russian and European-style cuticle work, then a layer of builder gel that adds strength and a smooth shape to your natural nail. Finished in a solid color you choose. The one to book if you want to grow your own nails longer and stronger."),
        ("Gel-X manicure", "$75+", "90 min", "Length without acrylic. After the same careful dry prep, Angelina applies Gel-X soft gel extensions by Aprés, shaped and finished in a solid color you choose. Gel-X soaks off cleanly, so the natural nail underneath stays intact."),
        ("Gel polish manicure", "$50+", "55 min", "Detailed dry cuticle work and a solid gel polish color for a clean, glossy finish that holds for weeks. Choose this one when your nails are already strong and you want color, not structure."),
    ]),
    G("Nail art", [
        ("Level 1 nail art", "$15+", "20 min", "Clean, classic details: a French tip, ombré, cat eye or chrome. Add it to any manicure when you book."),
        ("Level 2 nail art", "$25+", "35 min", "Hand-painted designs across all ten nails, like mix-and-match sets, animal print or geometric lines. Bring inspiration photos and we’ll plan it together."),
        ("Level 3 nail art", "$35+", "45 min", "Intricate hand-painted work: 3D art, characters, lettering and fine line work. Send your inspiration ahead so we book enough time to do it properly."),
        ("Artist’s choice nail art", "$50", "60 min", "Give Angelina free rein across both hands. You bring the nerve, she brings the design, and no two sets are the same."),
    ], "Nail art is an add-on. Book it together with a manicure."),
    G("Polish changes &amp; removal", [
        ("Gel polish change", "$30+", "30 min", "Your current gel removed gently, nails shaped and a fresh coat of gel polish. Nothing is scraped or filed thin on the way off."),
        ("Regular polish change", "$25", "15 min", "Old polish off, nails shaped and a fresh coat of regular polish. A quick refresh between full manicures."),
        ("Foreign soak-off", "$30", "45 min", "Coming in with product from another salon? Book this first. We only work over product we applied, because we can’t stand behind what’s underneath, and we take it off gently so your natural nails stay intact."),
    ]),
]

PEDICURES = [
    G("Pedicures", [
        ("Sleepy Time Pedicure, regular polish", "$50", "45 min", "Lie back on a full spa bed while we take care of calluses and dry heels, then a scrub, a slow leg and foot massage and hot towels. Finished in regular polish. Naps are encouraged."),
        ("Sleepy Time Pedicure, gel polish", "$65", "60 min", "Everything in our Sleepy Time Pedicure, finished in gel polish that stays glossy and chip-free for weeks. Made for sandal season, which in Jacksonville is most of the year."),
    ]),
]

WAXING = [
    G("Brows", [
        ("New client brow sculpting", "$20+", "20+ min", "Your first brow visit with us. We map your brows to your face shape and bone structure, then shape with Enso Penny soft wax, tweezers and a trim. Grow them out as long as you can stand beforehand; more hair gives us more to work with."),
        ("Eyebrow wax", "$15+", "15+ min", "Upkeep for a shape you already love, best every 3–5 weeks. We clean up regrowth and strays with soft wax and tweezers. Add a hybrid tint when you book for fuller-looking brows."),
        ("Brow tweeze + trim", "$20+", "15+ min", "All precision, no wax. Our go-to if you’re on retinol, tretinoin, Differin, Accutane or antibiotics, which leave skin too delicate to wax safely. Same careful brow mapping, a few extra minutes."),
    ]),
    G("Intimate waxing", [
        ("New client Brazilian", "$75+", "30+ min", "Your first Brazilian, or your first with us. We add time to walk you through it, then remove all the hair from the labia and backside. On the front, take it all off or leave as much as you like. No shame, no commentary, and Fur Oil to calm your skin after."),
        ("Brazilian", "$50+", "15+ min", "All the hair off the labia and backside, with as much or as little left on the front as you like, for clients waxed in the last 6 weeks. Enso Penny soft wax grips short hair at the root, and Fur Oil calms your skin after. ASSET Hole Cleanser and Hole Serum care for the back half between visits."),
        ("Brazilian maintenance", "$60+", "15+ min", "For regulars on a 4–6 week rhythm, when regrowth is finer and the wax goes faster. Staying on schedule is what makes every visit easier. Fur Silk Scrub 2–3 times a week and Fur Oil daily keep ingrowns away."),
        ("New client bikini", "$50+", "30+ min", "Your first bikini wax with us, with a skin check and a no-awkwardness rundown. We remove anything outside your panty line on the sides, then finish with Fur Oil."),
        ("French bikini", "$45+", "15+ min", "The middle ground: a little tighter than a bikini, leaving a thin strip on the labia and some hair on the front, plus the backside. Tell us the shape; we keep any other commentary to ourselves."),
        ("Bikini", "$30+", "15+ min", "Anything outside your panty line on the sides. Fur Silk Scrub 2–3 times a week keeps ingrowns from settling in."),
    ]),
    G("Face", [
        ("Full face", "$50+", "30+ min", "Brows, lip, chin, cheeks and sideburns in one visit, so makeup sits smoother on bare skin. Enso Penny is made for sensitive skin, and Fur Oil is safe on your face after. Add a brow tint when you book."),
        ("Brow + lip", "$30+", "15+ min", "The classic pair: a brow wax to keep your shape tidy and an upper lip wax. Fur Ingrown Concentrate calms any bumps on the lip after."),
        ("Brow, ears + nose", "$45+", "15+ min", "Three quick cleanups in one visit. We wax the outer ear only, never the ear canal, and just the opening of the nose, because deeper hair is there to protect you. Your eyes may water; it’s over fast."),
        ("Lip", "$10+", "15+ min", "Upper lip hair removed at the root, with no shadow or stubble for weeks. Everyone has lip hair; you decide whether it stays."),
        ("Chin", "$10+", "15+ min", "Strays and peach fuzz removed at the root, so you can stop hunting with tweezers in the car mirror. Fur Ingrown Concentrate helps with any bumps."),
        ("Cheeks", "$10+", "15+ min", "Peach fuzz and sideburn hair removed so foundation goes on smoother. Book it on its own or add it to a brow or lip wax."),
        ("Nose", "$10+", "15+ min", "Visible hair just inside the nostrils, removed cleaner and longer-lasting than trimming. We only wax the opening; deeper hair stays because it filters the air you breathe."),
        ("Ears", "$10+", "15+ min", "Hair on and around the outer ear, gone for weeks instead of trimmed every few days. Never inside the ear canal."),
    ]),
    G("Body", [
        ("Underarms", "$15+", "15+ min", "Smooth for weeks, with no shadow, stubble or razor burn. Come with clean, deodorant-free underarms, and skip deodorant for 24 hours after."),
        ("Arms", "$30+", "15+ min", "Half arms starting at $30, full arms starting at $60. Enso Penny grabs fine arm hair cleanly, and Fur KP Body Scrub smooths bumpy skin between visits."),
        ("Legs", "$35+", "15+ min", "Upper or lower half legs starting at $35, full legs starting at $70. Waxing removes hair at the root, so your legs stay smooth for weeks without daily shaving. Fur KP Body Scrub helps with strawberry legs."),
        ("Back", "$50+", "15+ min", "Full back and shoulders, smooth for weeks. Pricing is gender-neutral, because hair is hair. Wear a loose cotton shirt home."),
        ("Chest", "$50+", "15+ min", "A full chest or a cleanup; just tell us which. Fur Silk Scrub 2–3 times a week keeps regrowth from turning into ingrowns."),
        ("Breast", "$15", "15 min", "Hair around the nipples is common, and you don’t have to explain it to us. A few small sections, a quick sting, and Fur Oil to soothe."),
        ("Butt cheeks", "$15+", "15+ min", "The cheeks themselves, for smoother skin in swimsuits and leggings. Between the cheeks is part of a Brazilian. Fur KP Body Scrub smooths bumps and texture."),
    ]),
    G("Bundles", [
        ("Brazilian + brow", "$65+", "30+ min", "Two of our most-booked services in one appointment. Stop tweezing your brows two weeks before so we have something to shape."),
        ("Brazilian + underarm", "$65+", "20+ min", "Smooth everywhere Florida weather shows, in one appointment. Come with clean, deodorant-free underarms."),
        ("Brazilian, underarm + brow", "$80+", "30+ min", "Our most practical trio: smooth where it counts, polished where people look."),
        ("Brazilian, brows + lip", "$75+", "30+ min", "Brazilian, brow and upper lip on the same schedule, so one appointment every 4–6 weeks covers it all."),
        ("Brazilian + full legs", "$155+", "45+ min", "Smooth from the waist down, so you can retire the razor for weeks. Skip lotion and self-tanner the day of so the wax can grip."),
        ("Brazilian, lash, brow + lip", "$170+", "75+ min", "Everything in one visit: Brazilian, lash lift and tint, brow sculpt and tint, and upper lip. Come with clean, makeup-free lashes."),
    ]),
]

LASHES = [
    G("Brows", [
        ("Brow lamination", "$60+", "45+ min", "Brushed-up, fuller-looking brows that hold their shape for 4–6 weeks without gel. Customized to your face, never one-size-fits-all. Add a tint when you book, and GrandeBROW keeps them full between visits."),
        ("Hybrid brow tint", "$15+", "30+ min", "A tint that stains brow hairs and the skin beneath, so sparse spots look filled in and color lasts longer than a regular tint. We match the shade to your hair and skin tone."),
    ]),
    G("Lashes", [
        ("Lash lift", "$90+", "60+ min", "Your natural lashes, curled and lifted for 6–8 weeks, with a tint included. A keratin boost during the lift keeps your lashes strong. Mascara becomes optional. After 48 hours, GrandeLASH-MD keeps them looking long and full."),
        ("Lash tint", "$15+", "15+ min", "Colors your lashes root to tip, so light lashes finally show for weeks without mascara. Swim without smudges. GrandeREPAIR keeps tinted lashes soft and strong."),
    ]),
    G("Bundles", [
        ("Lash + brow bundle", "$120+", "75+ min", "Lash lift and tint, brow wax and hybrid brow tint, so your eyes look done with zero makeup. Our lift products are pregnancy-safe."),
    ]),
]

PMU = [
    G("Start here", [
        ("Permanent makeup consultation", "Free", "", "Every new permanent makeup client starts here. In 15 minutes with Jessica, we talk through your options, screen for anything that affects healing or results, and make an honest plan. Bring inspiration photos."),
    ]),
    G("Brows", [
        ("Nano brows", "$450", "", "Fine, hair-like strokes for natural, fuller brows. Nano brows are the new and improved version of microblading: instead of a hand blade that cuts the skin, a single ultra-fine needle places each stroke. That means less trauma to your skin and crisp strokes that hold up better, including on oily and mature skin."),
        ("Powder brows", "$450", "", "A soft, shaded makeup look, lighter at the front and defined at the tail. A strong choice for oily or combination skin, where hair strokes can blur. Brows look bold for the first week, then soften as they heal."),
        ("Combo brows", "$500", "", "Hair strokes at the front with soft shading through the tail, for natural texture with more definition. Works for most skin types."),
        ("Brow + lash line enhancement", "$750", "", "Permanent brows plus a fine line of pigment between your lashes, so lashes look fuller and eyes look defined, even bare-faced."),
    ], "Every brow service includes two sessions: your first appointment and a touch-up 4–6 weeks later to perfect shape and color."),
    G("Lips", [
        ("Lip blush, natural", "$450", "", "Soft, sheer color that evens out tone and defines a faded lip line. Healed, it looks like your lips, just better. Color looks bright at first, then settles."),
        ("Lip blush, bold", "$500", "", "Deeper, more saturated color for a lipstick-like finish that still heals soft. We’ll choose your shade together at your consultation."),
        ("Lip neutralization (per session)", "$350", "", "For lips with darker, cool or uneven tones. Neutralization corrects the base color first, so lip blush can heal true to the shade you choose. Most lips need more than one session; each is priced on its own."),
    ], "Lip blush includes two sessions: your first appointment and a touch-up about 8 weeks later, once your lips have fully healed. Lip neutralization is priced per session."),
    G("Eyeliner", [
        ("Lash line enhancement", "$350", "", "The most subtle option: pigment placed between your lashes so they look thicker and darker, with no visible line. Ideal if you rarely wear liner."),
        ("Standard eyeliner", "$400", "", "A defined line from the inner to the outer corner that won’t smudge, run or need redoing. No dramatic wing."),
        ("Shaded eyeliner", "$450", "", "A softer, smoky liner, shaded above the lash line for depth. Our boldest liner, for anyone who would wear smoky eyes every day if it took no time."),
    ], "Every eyeliner service includes two sessions: your first appointment and a touch-up 4–6 weeks later."),
    G("Freckles &amp; correction", [
        ("Freckles", "$175", "", "Natural-looking freckles across your nose and cheeks, customized in size, shade and placement. They look darker at first and soften within about a week. Wear SPF to keep them crisp."),
        ("PMU lightening", "$150+", "", "Gradually lifts unwanted pigment from old permanent makeup so it can be corrected or removed. It takes multiple sessions, at least 8 weeks apart, and you’ll need a consultation before booking."),
    ]),
    G("Color boosts", [
        ("Nano brow color boost", "$350", "", "Brings faded hair strokes back to life and sharpens their shape."),
        ("Powder brow color boost", "$300", "", "Restores depth and definition to softened powder brows."),
        ("Combo brow color boost", "$350", "", "Refreshes both the hair strokes and the shading."),
        ("Lip blush color boost", "$400", "", "Brings back color and definition as your lip blush fades."),
        ("Eyeliner color boost", "$350", "", "Darkens and sharpens a faded liner or lash line enhancement."),
    ], "Permanent makeup softens over time. We recommend a color boost every 3–5 years, depending on the service. If you take thyroid medication, you may need one sooner."),
]

# slug, file, name, intro, note (aside), photo (title, desc), groups, featured names
TYPES = [
    ("manicures", "manicures.html", "Manicures",
     "Nail health comes first. Every manicure starts with detailed Russian and European-style cuticle work, then strength or length built on your natural nail. Extensions are soft gel, never acrylic.",
     "Want nail art? Add a level to your manicure when you book. Coming in with product from another salon? Book a foreign soak-off first.",
     ("Manicure photo", "Hands mid-manicure, or a finished structured gel set."), MANICURES,
     ["Structured gel manicure", "Gel-X manicure", "Level 2 nail art"]),
    ("pedicures", "pedicures.html", "Pedicures",
     "Our Sleepy Time Pedicures happen on a full spa bed: callus care, a scrub, a slow massage and hot towels, finished in regular or gel polish.",
     "Close your eyes. We’ll take it from here.",
     ("Pedicure photo", "Feet up on the spa bed, warm towels."), PEDICURES,
     ["Sleepy Time Pedicure, gel polish", "Sleepy Time Pedicure, regular polish"]),
    ("waxing", "waxing.html", "Waxing",
     "Brow, intimate, face and body waxing with Enso Penny, a vegan, hypoallergenic soft wax, finished with Fur Oil to calm your skin. First wax? We’ll walk you through it.",
     "On retinol, tretinoin, Accutane or antibiotics? Tell us before you book. We may tweeze instead of wax.",
     ("Waxing photo", "The waxing suite, bed made, warm light."), WAXING,
     ["Brazilian", "Eyebrow wax", "Brazilian + brow"]),
    ("lashes-brows", "lashes-brows.html", "Lashes &amp; brows",
     "Lifts, lamination and tints for your own lashes and brows. No extensions to maintain.",
     'Looking for brow shaping? Brow waxing and tweezing are on our <a href="waxing.html#brows">waxing menu</a>.',
     ("Lashes &amp; brows photo", "A close-up of a fresh lash lift or laminated brows."), LASHES,
     ["Lash lift", "Brow lamination", "Lash + brow bundle"]),
    ("permanent-makeup", "permanent-makeup.html", "Permanent makeup",
     "Brows, lips, liner and freckles, done by Jessica only, with 15+ years of experience. Brow, lip blush and eyeliner prices include your first touch-up.",
     "Every permanent makeup service comes with an aftercare kit and instructions to take home. A consultation is required before your first appointment, and you must be 18 or older, no exceptions. Most services need a deposit when you book.",
     ("Permanent makeup photo", "Healed brows or lips, close up."), PMU,
     ["Powder brows", "Lip blush, natural", "Permanent makeup consultation"]),
]


def gid(name):
    return re.sub(r"[^a-z0-9]+", "-", name.replace("&amp;", "and").lower()).strip("-")


def meta(price, time):
    p = "Free" if price == "Free" else f"Starting at {price.rstrip('+')}"
    return f"<span>{p}</span>" + (f" <span>{time}</span>" if time else "")


def price_num(p):
    m = re.search(r"\d+", p)
    return int(m.group()) if m else None


def all_items(groups):
    return [i for _, items, _n in groups for i in items]


# ---------- shell ----------
src = (SITE / "services.html").read_text()
pre = src[:src.index("  <main id=\"main\">")]
post = src[src.index("  </main>") + len("  </main>"):]


def page(title, desc, main):
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", pre, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', head)
    return head + main + "  </main>" + post


def type_nav(current):
    cur = ' aria-current="page"'
    links = "\n".join(
        f'        <a href="{f}"{cur if s == current else ""}>{n}</a>'
        for s, f, n, *_ in TYPES)
    return f'''      <nav class="type-nav" aria-label="Service types">
{links}
      </nav>'''


BOOK_NOTE = f'''
    <section class="book-note" aria-labelledby="book-note-title">
      <h2 id="book-note-title">Ready when you are</h2>
      <p>Every booking needs a card on file and agrees to our cancellation and no-show policy. Prices start at our Level 1 rate and vary by your provider’s level.</p>
      <div class="book-note__actions">
        <a class="pill pill--solid" href="{BOOK}">Book an appointment</a>
        <a class="text-link" href="book.html">How booking works</a>
      </div>
    </section>
'''


# ---------- overview ----------
rows = []
for i, (slug, f, name, intro, note, (pt, pd), groups, featured) in enumerate(TYPES):
    items = {n: (pr, t) for n, pr, t, _ in all_items(groups)}
    low = min(x for x in (price_num(p) for p, _ in items.values()) if x)
    feat = "\n".join(
        f'            <li><span>{n}</span><span>{meta(*items[n])}</span></li>' for n in featured)
    rows.append(f'''    <section class="type-row" id="{slug}" aria-labelledby="{slug}-title">
      <figure class="photo type-row__photo"><div class="photo__slot" data-todo="photo"><span>{pt}</span>{pd}</div></figure>
      <div class="type-row__body">
        <h2 id="{slug}-title"><a href="{f}">{name}</a></h2>
        <p>{intro}</p>
        <p class="type-row__facts">{len(items)} services, starting at ${low}</p>
        <ul class="type-row__featured" aria-label="Popular {name.replace('&amp;', 'and').lower()} services">
{feat}
        </ul>
        <a class="pill" href="{f}">See the {name.lower()} menu</a>
      </div>
    </section>
''')

jump = "\n".join(f'        <a href="#{s}">{n}</a>' for s, f, n, *_ in TYPES) + '\n        <a href="#skincare">Skincare</a>'
overview = f'''  <main id="main">
    <header class="page-head">
      <h1>Services</h1>
      <p>Every service is one-on-one, in a private suite. Pick a type to see its full menu. Prices start at our Level 1 rate and rise with your provider’s level of experience.</p>
      <nav class="jump" aria-label="Service types">
{jump}
      </nav>
    </header>

    <!-- Generated by build_site.py. Prices: nails from angelinabudnik.glossgenius.com,
         everything else from thejaxwaxbabes.glossgenius.com (Dec 2026).
         Update when Moxi's own pricing is set. -->

{"".join(rows)}
    <section class="type-row type-row--soon" id="skincare" aria-labelledby="skincare-title">
      <figure class="photo type-row__photo"><div class="photo__slot" data-todo="photo"><span>Skincare photo</span>A facial in progress, or the treatment room.</div></figure>
      <div class="type-row__body">
        <h2 id="skincare-title">Skincare</h2>
        <p>Facials and skin treatments. Our full menu is coming soon.</p>
        <p>Follow <a class="text-link" href="https://www.instagram.com/moxijax/">@moxijax</a> to hear when it’s ready.</p>
      </div>
    </section>
{BOOK_NOTE}'''
(SITE / "services.html").write_text(page(
    "Services | Moxi Studios, Avondale, Jacksonville",
    "Manicures, pedicures, waxing, lash lifts and brow lamination, permanent makeup and skincare at Moxi Studios, private one-on-one suites in Avondale, Jacksonville.",
    overview))


# ---------- type pages ----------
def items_html(items):
    return "\n".join(
        f'          <li>\n'
        f'            <div class="menu-list__top"><h3>{n}</h3><p class="menu-list__meta">{meta(p, t)}</p></div>\n'
        f'            <p>{d}</p>\n'
        f'          </li>' for n, p, t, d in items)


for slug, f, name, intro, note, (pt, pd), groups, featured in TYPES:
    jump = "\n".join(f'        <a href="#{gid(g)}">{g}</a>' for g, _, _n in groups)
    menu = "\n".join(
        f'''        <section class="menu-section" id="{gid(g)}" aria-labelledby="{gid(g)}-title">
          <h2 class="menu-group" id="{gid(g)}-title">{g}</h2>{f"""
          <p class="menu-section__note">{gn}</p>""" if gn else ""}
          <ul class="menu-list">
{items_html(items)}
          </ul>
        </section>''' for g, items, gn in groups)
    others = "\n".join(f'        <a href="{of}">{on}</a>' for os_, of, on, *_ in TYPES if os_ != slug)
    main = f'''  <main id="main">
    <header class="page-head">
      <p class="crumb"><a href="services.html">Services</a></p>
      <h1>{name}</h1>
      <p>{intro}</p>
{type_nav(slug)}
      <nav class="jump" aria-label="{name.replace('&amp;', 'and')} sections">
{jump}
      </nav>
    </header>

    <!-- Generated by build_site.py. Edit the data there, not here. -->

    <div class="category">
      <aside class="category__aside">
        <figure class="photo category__photo"><div class="photo__slot" data-todo="photo"><span>{pt}</span>{pd}</div></figure>
        {"" if slug == "permanent-makeup" else f'<p class="category__note">{LEVEL_NOTE}</p>'}
        <p class="category__note">{note}</p>
        <a class="pill pill--solid" href="{BOOK}">Book {name.lower()}</a>
      </aside>
      <div class="category__menu">
{menu}
      </div>
    </div>

    <nav class="more-services" aria-labelledby="more-title">
      <h2 id="more-title">More services</h2>
      <div class="jump">
{others}
        <a href="services.html#skincare">Skincare</a>
      </div>
    </nav>
{BOOK_NOTE if slug != 'permanent-makeup' else BOOK_NOTE.replace(' Prices start at our Level 1 rate and vary by your provider’s level.', '')}'''
    plain = name.replace("&amp;", "and")
    (SITE / f).write_text(page(
        f"{plain} | Moxi Studios, Avondale, Jacksonville",
        f"{plain} menu with prices at Moxi Studios, private one-on-one suites in Avondale, Jacksonville.",
        main))

print("built", ["services.html"] + [t[1] for t in TYPES])
