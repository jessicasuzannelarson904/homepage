"""Builds faq.html. Run from the homepage folder:  python3 _build/build_faq.py .
Shell (head, header, footer) comes from services.html, like build_site.py.
Sources: Moxi Brand Voice Guide (booking policy), Moxi Website Map (FAQ topics),
thejaxwaxbabes.glossgenius.com prep/aftercare notes (Dec 2026), and Jessica's answers in chat."""
import re, sys, pathlib

SITE = pathlib.Path(sys.argv[1])
BOOK = "https://moxistudios.glossgenius.com"
TEXT = '<a href="sms:+19047559689">(904) 755-9689</a>'
ADDRESS = "4070 Herschel Street, Suite 6, Jacksonville, FL 32210"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=4070+Herschel+St+Suite+6+Jacksonville+FL+32210"

# (section id, title, one-line intro, [(question id, question, answer html)])
FAQ = [
    ("booking", "Booking &amp; policies",
     "Every appointment is reserved one-on-one, just for you. These policies keep that time fair for everyone.",
     [
        ("how-to-book", "How do I book?",
         f"<p>Online, through our <a href=\"{BOOK}\">booking page</a>. Booking ahead is the best way to get the time you want. We don’t book by text, email or phone. After you book, you can change or cancel anytime with the link in your confirmation.</p>"),
        ("walk-ins", "Do you take walk-ins?",
         f"<p>Yes, when a provider is free. We do prefer that you book ahead, though. It gives you time to fill out your intake forms and gives us time to make sure you’re properly prepped for your service. <a href=\"{BOOK}\">Book online</a> to see every opening.</p>"),
        ("cancellation", "What’s your cancellation and no-show policy?",
         "<ul>"
         "<li><strong>Cancel or reschedule within 48 hours:</strong> 50% of the services booked.</li>"
         "<li><strong>Cancel or reschedule within 24 hours, or on the same day:</strong> 100% of the services booked. At that point the time can’t realistically be filled.</li>"
         "<li><strong>No-show:</strong> 100% of the services booked, charged to your card on file. If that charge is declined, future booking is paused until the balance is paid.</li>"
         "</ul>"
         "<p>Cancellation fees and deposits are non-refundable and can’t be applied to a future visit.</p>"
         f"<p>Life happens. If something comes up, text us at {TEXT} as soon as you can and we’ll work with you where we’re able.</p>"),
        ("late", "What if I’m running late?",
         "<p>If you think you’re going to be late at all, it’s always best to tell us first so we can make the right accommodations. If you arrive more than 5 minutes late, we may need to reschedule so every client after you still gets their full time. A late arrival we don’t hear about is treated as a no-show.</p>"),
        ("card", "Why do you need a card on file?",
         "<p>A valid card on file is required for every client, with no exceptions. It lets us apply our policies fairly and consistently. You won’t be charged ahead of time for a service unless it needs a deposit.</p>"),
        ("confirm", "Do I need to confirm my appointment?",
         "<p>Yes, please. Confirm when your reminder comes through. We don’t cancel unconfirmed appointments, so your spot is still held, and our policies still apply, if you don’t reply.</p>"),
        ("refunds", "Can I get a refund?",
         "<p>Services aren’t refundable, and cancellation fees and deposits can’t be refunded or put toward a future visit. If something isn’t right, tell us. We want you to love your results.</p>"
         "<p>For nails: if a nail lifts or breaks within 3 days, text us and we’ll fix it at no charge. Damage from using your nails as tools, picking or peeling isn’t covered.</p>"),
        ("changes", "Can I change my service after I book?",
         "<p>Yes, just tell us ahead of time. If you want to add a service, switch to something longer or shorter, or add detailed nail art, text us before your appointment so we can make sure the time works. We can’t always stretch an appointment on the day.</p>"),
        ("pricing", "Why do prices vary by provider?",
         "<p>Our prices start at the Level 1 rate. Providers at higher levels have more years of experience, more certifications and advanced training, so their services start higher. You’ll see the exact price when you choose your provider at booking.</p>"),
        ("gift-cards", "Do you offer gift cards?",
         f"<p>Yes. <a href=\"{BOOK}\" data-todo=\"gift-card-url\">Buy a gift card online</a> or pick one up in the studio. Gift cards can be used with any provider, and for any product you buy in the studio.</p>"),
        ("refuse", "Can you turn down a service?",
         "<p>Yes. We may decline or stop a service if something makes it unsafe for your skin, such as a medication or an active infection, or if your provider’s comfort or safety is at risk. It’s always about doing right by you, and by the person doing your service.</p>"),
     ]),
    ("visiting", "Visiting the studio",
     "Private suites, a calm room and a little quiet. Here’s what to know before you walk in.",
     [
        ("where", "Where are you, and where do I park?",
         f"<p>We’re at <a href=\"{MAPS}\">{ADDRESS}</a>. Our suite is in the corner near Harps Restaurant, between uBreakiFix and One Cool Shop.</p>"
         "<p>Park in the lot out front. When it’s full, there’s overflow parking on the street. Plan to arrive 5–10 minutes early, especially around lunch and dinner, when the restaurants fill the lot.</p>"
         "<p>While you’re here, explore our neighbors in the strip, including KMO, One Cool Shop and Steady Coffee.</p>"),
        ("etiquette", "Is there anything I should know about the studio?",
         "<p>Other clients are relaxing nearby, so please keep your voice low and take phone calls outside. Arrive 5–10 minutes early, and fill out your intake form before your visit. If anything about your health, medication or skincare has changed, tell us before we start.</p>"),
        ("guests", "Can I bring a friend or my kids?",
         f"<p>Ask us first. Our suites are small and private, so text us at {TEXT} before your appointment and we’ll let you know if there’s room.</p>"
         "<p>About the little ones: we don’t have a front desk or staff on babysitting duty. But if you’re in for something quick, like a brow wax, we won’t expect you to call a sitter. Just keep in mind that other clients nearby may be in the middle of permanent makeup or a lash lift, so a calm, quiet visit goes a long way.</p>"),
        ("minors", "Do you see clients under 18?",
         "<p>Yes, with a parent or guardian. They’ll sign a consent form and stay for the whole appointment. Permanent makeup is the exception: you must be 18 or older, no exceptions.</p>"),
     ]),
    ("waxing", "Waxing",
     "We use Enso Penny, a vegan, hypoallergenic soft wax, and finish with Fur Oil to calm your skin.",
     [
        ("first-wax", "How should I prep for my first wax?",
         "<p>Book a new client service, like the New client Brazilian. We add extra time to walk you through it.</p>"
         "<ul>"
         "<li><strong>Let it grow.</strong> Hair needs to be at least 1/4 inch long to wax, about 2–3 weeks after shaving. Longer is fine, so don’t worry about trimming beforehand. We’ll take care of it.</li>"
         "<li><strong>Exfoliate gently 1–2 days before.</strong> Skip it the day of.</li>"
         "<li><strong>Worried about sensitivity?</strong> Skip caffeine and alcohol before your appointment. You can also take ibuprofen or Tylenol beforehand.</li>"
         "</ul>"
         "<p>Expect a quick sting and some redness for a day. Waxing should never be a life-altering, painful experience, and it gets easier every visit as hair grows back finer.</p>"),
        ("trim", "Do I need to trim before coming in for a wax?",
         "<p>No. Even if it’s been a while since you last shaved or trimmed, we’d rather trim for you. If you trim it yourself, it’s easy to go too short, and that can keep us from getting a totally clean wax.</p>"),
        ("hurt", "Does waxing hurt?",
         "<p>A little, for a second. Most clients say the first visit is the hardest. With regular appointments, hair grows back finer and comes out more easily, so each wax gets easier. To make it more comfortable, skip caffeine and alcohol the day of, and if you can, avoid the few days right before your period, when skin is most sensitive.</p>"),
        ("undress", "What do I take off for a Brazilian or bikini wax?",
         "<p>Just your bottoms. Your top stays on. We step out while you get settled, and we’ll tell you exactly what to do. We’ve seen it all, and we’re focused on doing a great wax, not on anything else.</p>"),
        ("brazilian-vs-bikini", "What’s the difference between a bikini, French bikini and Brazilian?",
         "<ul>"
         "<li><strong>Bikini:</strong> removes anything outside your panty line on the sides.</li>"
         "<li><strong>French bikini:</strong> comes in a little tighter. It leaves a thin strip of hair on the labia and some hair on the mons pubis, and it includes the backside.</li>"
         "<li><strong>Brazilian:</strong> removes all the hair from the labia and includes the backside. On the mons pubis, you can take it all off or leave a strip, or as much hair as you like.</li>"
         "</ul>"
         "<p>We’re not anti-bush. We’re pro whatever makes you feel the most confident. Not sure which to book? Ask at your appointment and we’ll help you choose.</p>"),
        ("prep", "How should I prepare for a wax?",
         "<ul>"
         "<li>Let hair grow to at least 1/4 inch. No need to trim beforehand, and don’t shave or tweeze between visits.</li>"
         "<li>Exfoliate gently 1–2 days before. Skip it the day of.</li>"
         "<li>Skip caffeine and alcohol the day of. Both can make skin more sensitive.</li>"
         "<li>Come with clean skin: no lotion, oil or self-tanner, and no deodorant if you’re getting underarms done.</li>"
         "<li>No sunburn on the area.</li>"
         "</ul>"),
        ("medications", "I’m on medication. Can I still get waxed?",
         "<p>Tell us before you book. Some medications thin the skin, so wax can lift it along with the hair.</p>"
         "<ul>"
         "<li><strong>Antibiotics:</strong> be off them for at least 7 days before waxing.</li>"
         "<li><strong>Accutane (isotretinoin) in the past year, steroids or blood thinners:</strong> talk to us first.</li>"
         "<li><strong>Retinol, tretinoin, Differin or acids:</strong> stop using them on the area 7 days before. If you can’t, we’ll tweeze your brows instead.</li>"
         "</ul>"),
        ("treatments", "I’ve had Botox, filler, a peel or laser. Is that a problem?",
         "<p>It can be. Wait 2 weeks after Botox or filler before waxing nearby, and let any laser treatment or chemical peel fully heal first. If you’re not sure, text us and we’ll tell you how long to wait.</p>"),
        ("contraindications", "When should I reschedule a wax?",
         "<p>Reschedule if the area has a sunburn, a rash, an open cut, an active cold sore (for lip waxing) or an infection. Skip ear and nose waxing if you have a cold, sinus infection or ear infection. Waxing over irritated skin can cause lasting damage.</p>"),
        ("period", "Can I get a wax on my period?",
         "<p>Yes. Wear a tampon or menstrual cup and we’ll take it from there. Your skin may be a little more sensitive than usual, which is completely normal.</p>"),
        ("pregnant-wax", "Can I get waxed while pregnant?",
         "<p>Yes, and many clients do. Pregnancy can make your skin more sensitive, so tell us when you book and we’ll adjust as needed. Check with your doctor if you’ve been told to avoid anything specific.</p>"),
        ("aftercare", "How do I care for my skin after a wax?",
         "<p>For 24–48 hours, skip sex, workouts, hot tubs, pools, saunas, heavy sun and tight clothes. Freshly waxed follicles are open, and heat, sweat and friction can irritate them. After underarms, skip deodorant for 24 hours. After face or brow waxing, skip makeup on the area for 24 hours.</p>"),
        ("exfoliation", "What should my routine look like between waxes?",
         "<p>Start exfoliating 48 hours after your wax. Use Fur Silk Scrub 2–3 times a week, and Fur Oil daily to keep skin soft and hair coming in smooth. Rebook every 4–6 weeks so hair stays on the same growth cycle.</p>"),
        ("how-long-smooth", "How long will I stay smooth?",
         "<p>Expect no hair for 10–14 days. When it does come back, it grows in softer and much sparser than it would after shaving. Book every 4–6 weeks to keep your hair on the same growth cycle, so each wax is smoother and faster.</p>"),
        ("thicker", "Will waxing make my hair grow back thicker?",
         "<p>No. That’s a myth. Shaving cuts hair at the surface, leaving a blunt tip that feels coarse as it grows. Waxing removes hair from the root, so it grows back with a soft, tapered tip. Over time, many clients notice their hair grows back finer and sparser.</p>"),
        ("shave-between", "Can I shave between waxes?",
         "<p>Please don’t. Shaving puts your hair back on a different growth cycle, so your next wax won’t be as smooth or last as long. If you need to tidy up, trim with scissors instead.</p>"),
        ("bumps", "I have small white bumps a few days later. What do I do?",
         "<p>Don’t pick them. Small bumps are your follicles reacting, and they usually clear on their own in a few days. Keep the area clean, skip tight clothes and heavy products, and use Fur Ingrown Concentrate to calm them. If bumps are spreading, painful or not getting better, see your doctor.</p>"),
        ("ingrowns", "How do I deal with ingrown hairs?",
         "<p>Exfoliate regularly, starting 48 hours after your wax, and don’t pick or tweeze them out. Fur Ingrown Eliminator Serum helps clear ingrowns and fades dark spots. For the back half of a Brazilian, ASSET Hole Cleanser and Hole Serum keep skin calm.</p>"),
        ("comfort", "What if I feel nervous or uncomfortable?",
         "<p>Tell us. You can ask us to pause, slow down or explain anything at any point. Your comfort matters, and so does your provider’s. We keep things private, professional and judgment-free.</p>"),
     ]),
    ("nails", "Nails",
     "Nail health comes first. No acrylics, no thinning your natural nail, and careful cuticle work every time.",
     [
        ("what-to-expect", "What happens at a manicure?",
         "<p>Every manicure is dry, with Russian and European-style cuticle work: detailed, careful prep that gives a cleaner, longer-lasting result. Then we build strength or length on your natural nail with structured gel or Gel-X, or finish in gel polish.</p>"),
        ("russian", "What is a Russian or European-style manicure?",
         "<p>Both focus on the cuticle. Instead of soaking your hands and cutting around the nail, we work on a dry nail and gently lift and clean the cuticle area. It looks cleaner, grows out neater and lets product sit closer to the cuticle, so your manicure lasts longer.</p>"),
        ("thin", "Will you file my nails down thin?",
         "<p>Never. Your natural nail should never be filed down thin. We only lightly prep the surface so product can bond, then build strength on top. A manicure should protect your nails, not damage them.</p>"),
        ("which-service", "Structured gel or Gel-X: which is right for me?",
         "<p>Structured gel is builder gel applied over your natural nail. It adds strength so your own nails can grow out without breaking. Choose it if you like your natural length, or want to grow it. Gel-X uses soft gel extensions for instant length and shape. Choose it if you want longer nails now. Not sure? Book structured gel, and we’ll talk through it at your appointment.</p>"),
        ("gel-damage", "Will gel damage my nails?",
         "<p>Gel itself doesn’t damage nails. Damage comes from aggressive filing, prying, and picking or peeling product off. We prep gently and never thin your nail, and we remove product carefully when it’s time. Your part is simple: don’t peel it. If you want it off, book a removal.</p>"),
        ("uv-lamp", "Is the nail lamp safe?",
         "<p>Dermatologists consider the risk from nail lamps low, but UV exposure adds up over time. If you get gel manicures often, put on a broad-spectrum SPF 30 or higher before your appointment, or bring a pair of fingerless UV gloves. We’re happy to work around either.</p>"),
        ("art", "How do I book nail art?",
         "<p>Add a nail art level to your manicure when you book: Level 1 for simple designs like French tips or chrome, Level 2 for hand-painted designs across all ten nails, Level 3 for intricate work like 3D art, characters and lettering. Or choose Artist’s choice and let your nail artist design it.</p>"),
        ("inspo", "I have an intricate design in mind. What should I do?",
         f"<p>Text your inspiration photos to {TEXT} before your appointment. We’ll tell you which art level fits and whether you need extra time. Every set is hand-done, so yours will be inspired by the photo, not a copy of it.</p>"),
        ("other-salon", "I have product on my nails from another salon. Can you work over it?",
         "<p>No. We only work over product we applied, because we can’t vouch for what’s underneath. Book a foreign soak-off first, and we’ll remove it gently before your manicure.</p>"),
        ("dry-pedi", "What is a dry pedicure?",
         "<p>A pedicure without a soaking tub. Our Sleepy Time Pedicure happens on a full spa bed: callus care, a scrub, a slow massage and hot towels. No soaking means no waterlogged nails, so polish lasts longer. It’s also more hygienic than a shared tub.</p>"),
        ("callus", "Where’s the cheese grater?",
         "<p>We don’t use one. Shaving or grating off calluses removes too much skin, and your feet respond by building calluses back faster and thicker. It can also open skin to infection. We soften and smooth instead, so your feet stay comfortable longer.</p>"),
        ("nail-contra", "When should I reschedule a nail appointment?",
         "<p>Reschedule if you have signs of a nail or skin infection, like nail fungus, an open cut, a wart or swelling around the nail. We can’t work over it safely, and we’d rather you see your doctor first.</p>"),
        ("last", "How do I make my manicure last?",
         "<ul>"
         "<li>Use cuticle oil every day. It keeps nails flexible and product bonded.</li>"
         "<li>Wear gloves for cleaning and dishes.</li>"
         "<li>Don’t use your nails as tools, and never pick or peel product off. Peeling takes layers of your natural nail with it.</li>"
         "<li>Rebook every 3–4 weeks.</li>"
         "</ul>"),
        ("how-often-nails", "How often should I book?",
         "<p>Every 3–4 weeks. As your nails grow, the balance shifts toward the tips, which puts stress on the nail and makes breaks more likely. Booking on schedule keeps your nails strong and your manicure looking fresh.</p>"),
        ("hand-foot", "How should I care for my hands and feet at home?",
         "<p>Moisturize your hands after washing, and wear SPF on the backs of your hands. For feet, use a rich foot cream at night and wear socks over it. Keep calluses soft rather than cutting them, and leave the rest to your next pedicure.</p>"),
     ]),
    ("lashes-brows", "Lash lifts &amp; brow lamination",
     "Your own lashes and brows, lifted, shaped and tinted. No extensions to maintain.",
     [
        ("lift-prep", "How should I prepare for a lash lift or brow lamination?",
         "<ul>"
         "<li>Come with clean lashes and brows, and no makeup.</li>"
         "<li>Skip waterproof mascara the week before.</li>"
         "<li>Lash extensions need to be fully off.</li>"
         "<li>For brows, stop retinol and tretinoin on the area 7 days before.</li>"
         "<li>Tell us if you’ve taken Accutane in the past year.</li>"
         "</ul>"),
        ("lift-expect", "What happens during the appointment?",
         "<p>You lie back with your eyes closed the whole time. A lash lift takes about an hour and brow lamination about 45 minutes. Lash lifts include a tint, so you leave mascara-optional. Reschedule if you have pink eye, a stye or recent eye surgery.</p>"),
        ("lift-last", "How long does it last?",
         "<p>A lash lift lasts about 6–8 weeks, as your lashes naturally shed and grow. Brow lamination lasts about 4–6 weeks.</p>"),
        ("lift-longer", "How can I make my lash lift last longer?",
         "<p>Your lift fades as your natural lashes shed and new, untreated lashes grow in. So the trick is keeping the lashes you have for as long as possible.</p>"
         "<ul>"
         "<li><strong>Care for it early:</strong> keep lashes dry for 24 hours, skip steam, saunas and swimming for 48 hours, and avoid waterproof mascara and lash curlers.</li>"
         "<li><strong>Use GrandeLASH-MD:</strong> starting 48 hours after your lift, it helps your lashes stay connected to the hair follicle longer, so they grow longer and your lift lasts.</li>"
         "</ul>"),
        ("lift-damage", "Will a lash lift damage my lashes?",
         "<p>Not when it’s done carefully and spaced out. A lash lift is a chemical process, like a perm, so the key is not overdoing it. We add a keratin boost during every lift to protect the strength of your lashes. Wait until your lashes have grown out, about 6–8 weeks, before your next lift, and condition them with GrandeREPAIR between appointments.</p>"),
        ("short-lashes", "Will a lash lift work on short or straight lashes?",
         "<p>Yes. We choose the size of the lift to match your lashes, so short lashes get a curl that suits them. Very short lashes will see a subtler result, and the tint makes them look longer and darker.</p>"),
        ("lift-vs-ext", "Lash lift or lash extensions: what’s the difference?",
         "<p>A lash lift works with your own lashes. There’s nothing to fill, fall off or remove. Extensions add length and volume with individual lashes that need fills every 2–3 weeks. If you want low-maintenance lashes that look like yours, only better, a lift is the one.</p>"),
        ("lift-after", "What’s the aftercare?",
         "<p>For 24 hours, keep lashes and brows dry: no water, makeup or rubbing. For 48 hours, skip steam, saunas and swimming. After a lash lift, skip waterproof mascara and lash curlers. After 48 hours, GrandeLASH-MD and GrandeBROW help keep everything looking full. Skip the serums if you’re pregnant or nursing.</p>"),
        ("mascara", "Can I wear mascara after a lash lift?",
         "<p>Yes, after the first 24 hours. Use a regular, non-waterproof mascara. Waterproof formulas need more rubbing to remove, which can shorten your lift. Most clients find they don’t need mascara at all.</p>"),
        ("pregnant-lift", "Can I get a lash lift or brow lamination while pregnant or nursing?",
         "<p>Check with your doctor first. Our lift products are considered pregnancy-safe, but hormone changes can make results less predictable. We also recommend skipping lash and brow serums while you’re pregnant or nursing.</p>"),
        ("contacts", "I wear contacts or glasses. What should I do?",
         "<p>Take your contacts out before your appointment, so bring your case or wear your glasses. You can put contacts back in once we’re done.</p>"),
     ]),
    ("permanent-makeup", "Permanent makeup",
     "Done by Jessica only, with 15+ years of experience. A consultation is required, and you must be 18 or older.",
     [
        ("pmu-start", "How do I get started?",
         "<p>Book a free permanent makeup consultation. Before it, we’ll send an intake form to fill out. Bring inspiration photos. In 15 minutes, we’ll talk through your options, screen for anything that affects healing, and make an honest plan.</p>"),
        ("pmu-fit", "Is permanent makeup right for me?",
         "<p>Permanent makeup isn’t a fit if you’re pregnant or nursing, have taken Accutane in the past year, or are prone to keloids. Tell us at your consultation if you have diabetes, take blood thinners, get cold sores, or have had Botox, filler, a peel or laser recently. Some of these just mean planning around timing.</p>"),
        ("pmu-prep", "How should I prepare?",
         "<p>Good prep means less bleeding, better color and an easier heal. Think of it as priming the canvas.</p>"
         "<ul>"
         "<li><strong>2 weeks before:</strong> no tanning, and no sunburn on the area.</li>"
         "<li><strong>1 week before:</strong> no facials, and no picking, tweezing, waxing or electrolysis on the area. Stop fish oil and vitamin E, which thin your blood.</li>"
         "<li><strong>3 weeks before:</strong> no Botox.</li>"
         "<li><strong>48–72 hours before:</strong> stop aspirin, ibuprofen and niacin. Never stop a prescribed medication without your doctor’s OK.</li>"
         "<li><strong>24 hours before:</strong> no alcohol. On the day, skip coffee and caffeine, and save your workout for another day.</li>"
         "<li><strong>Brows:</strong> no brow tint for 3 days before.</li>"
         "<li><strong>Eyeliner:</strong> lash extensions off, lash serums stopped 4 weeks before, and wear glasses instead of contacts. Had LASIK or cataract surgery? Get your doctor’s OK first.</li>"
         "<li><strong>Lips:</strong> keep them moisturized in the days before, because we can’t work on chapped lips. Ever had a cold sore, even years ago? Ask your doctor about an antiviral to take beforehand. No lip filler for 2–4 weeks before.</li>"
         "</ul>"),
        ("pmu-expect", "What happens during my appointment?",
         "<p>We map your shape or choose your color together first, and nothing is permanent until you approve it. We numb the area, then build pigment gradually. Every service comes with an aftercare kit and instructions to take home.</p>"),
        ("pmu-hurt", "Does permanent makeup hurt?",
         "<p>Most clients describe it as mild discomfort, not pain. We numb the area before we start and keep it numb as we work. Lips and eyeliner tend to be a bit more sensitive than brows.</p>"),
        ("pmu-natural", "Will it look natural?",
         "<p>That’s the goal. We map your brows to your face and bone structure, and choose a pigment that suits your skin tone and hair color. We start soft, because it’s always easier to add more at your touch-up than to take it away.</p>"),
        ("pmu-old", "I have old permanent makeup. Can you work over it?",
         "<p>Sometimes. It depends on how faded it is, its color and its shape. Bring it to your consultation and we’ll give you an honest answer. If the old pigment is too dark or the wrong shape, PMU lightening can lift it first, so we have a clean start.</p>"),
        ("color-shock", "Why does it look so dark at first?",
         "<p>That’s normal. Fresh pigment sits at the surface while your skin forms a thin scab over it, so everything looks bolder and darker for the first week. Almost everyone has an “oh no” moment around day 2. Hang in there. It softens over the next 1–2 weeks.</p>"),
        ("healing", "What does healing look like, day by day?",
         "<p>Every client heals a little differently, but here’s the usual path for brows:</p>"
         "<ul>"
         "<li><strong>Day 1:</strong> tender, and the area weeps clear fluid for a few hours. By evening it can feel stiff as it starts to scab.</li>"
         "<li><strong>Days 2–4:</strong> darkest and boldest. Then the shape starts to shrink and feel dry and tight.</li>"
         "<li><strong>Days 5–7:</strong> flaking starts, and so does the itch. Tap, don’t scratch.</li>"
         "<li><strong>Days 7–10:</strong> most flakes are gone. Color can look light, patchy, or even a little gray or lavender. This is the part that worries people, and it’s normal.</li>"
         "<li><strong>Days 14–21:</strong> color comes back and settles in.</li>"
         "<li><strong>Day 30 and beyond:</strong> settled. Full results can take up to 2 months, and your touch-up fills in anything that healed light.</li>"
         "</ul>"
         "<p>Lips follow a similar path, with 1–3 days of swelling at the start and color that looks bright before it fades to its healed shade. Eyeliner may be puffy for a day or two.</p>"),
        ("pmu-aftercare", "What’s the aftercare?",
         "<p>Your aftercare kit has everything you need, with step-by-step instructions. The routine is simple: absorb, wash, moisturize.</p>"
         "<ul>"
         "<li><strong>Absorb, the day of:</strong> for the rest of the day, gently blot the area with a clean tissue about every 5 minutes until it stops weeping. Clearing that fluid keeps thick scabs from forming.</li>"
         "<li><strong>Wash, days 1–5:</strong> morning and night, wash the area with water and a gentle, fragrance-free cleanser, using a light touch with clean fingertips. Rinse well and pat dry. Washing won’t remove your pigment. Skip anything with acids or exfoliants.</li>"
         "<li><strong>Moisturize, days 1–7:</strong> once the area is completely dry, apply a rice-grain amount of the aftercare balm from your kit with a cotton swab. It should be barely noticeable. Too much smothers the skin and slows healing.</li>"
         "</ul>"
         "<p>Let flakes fall off on their own. Picking can pull pigment out with them and leave gaps.</p>"),
        ("pmu-avoid", "What should I avoid while it heals?",
         "<ul>"
         "<li><strong>For 10 days:</strong> keep the area out of sweat and soaking water. That means no swimming, hot tubs, saunas or long, hot showers. Keep showers to about 5 minutes and get your face wet last. Sleep on your back on a clean pillowcase.</li>"
         "<li><strong>For 1 week:</strong> hot, sweaty workouts.</li>"
         "<li><strong>For 2 weeks:</strong> makeup, sunscreen, retinoids, acids and exfoliants on or near the area.</li>"
         "<li><strong>For 4 weeks:</strong> sun and tanning, so wear a hat outside. Also no facials, Botox, peels or microdermabrasion.</li>"
         "<li><strong>Lips:</strong> use a straw, keep lips moisturized, and skip spicy and salty food until they’re healed.</li>"
         "<li><strong>Eyeliner:</strong> no contacts for 48–72 hours, and start with a new mascara.</li>"
         "</ul>"),
        ("pmu-patchy", "It looks patchy or too light. Did something go wrong?",
         "<p>Probably not. Around days 7–10, once the flakes come off, color often looks light or uneven while new skin forms over it. It usually comes back over the next couple of weeks. Anything that still looks thin once you’re fully healed is exactly what your touch-up is for.</p>"),
        ("pmu-makeup", "When can I wear makeup or use my skincare again?",
         "<p>Wait 14 days before putting makeup, sunscreen or active skincare like retinol and acids on or near the area. Makeup on the rest of your face is fine, as long as you keep it off the treated area. Once your brows have flaked, around days 7–10, you can lightly fill them in if you want more definition while the color comes back.</p>"),
        ("pmu-call", "When should I text you during healing?",
         "<p>Anytime you’re unsure. We’d rather hear from you than have you worry. Text us right away if redness or swelling is getting worse after day 3–5, or if you see pus or signs of infection. If you have a fever, see your doctor too.</p>"),
        ("touch-ups", "Is a touch-up included?",
         "<p>Yes. Brows, lip blush and eyeliner include two sessions: your first appointment, then a touch-up 4–6 weeks later for brows and eyeliner, or about 8 weeks later for lip blush, once your skin has fully healed. Freckles, color boosts, lip neutralization and lightening are single sessions.</p>"),
        ("pmu-last", "How long does permanent makeup last?",
         "<p>It softens gradually over a few years. How fast depends on your skin type, sun exposure and skincare: oily skin, lots of sun and exfoliating acids all fade pigment faster. Once you’re healed, daily SPF and gentle skincare on the area keep your color looking fresh longer. We recommend a color boost every 3–5 years, depending on the service.</p>"),
        ("pmu-event", "I have a wedding or vacation coming up. When should I book?",
         "<p>At least 8 weeks before for brows or eyeliner, and about 12 weeks before for lip blush. That gives you time for your included touch-up and for it to heal. Fresh permanent makeup can’t go in the sun, pools or the ocean for the first 10–14 days.</p>"),
        ("pmu-mri", "Can I get an MRI with permanent makeup?",
         "<p>Yes. Permanent makeup doesn’t stop you from having an MRI. Some people feel mild warmth or tingling in the area.</p><p>Either way, always tell your doctor or X-ray technician that you have permanent makeup before any scan or imaging.</p>"),
        ("thyroid", "I take thyroid medication. Does that matter?",
         "<p>It can. Thyroid medication like levothyroxine (Synthroid) can make pigment fade faster, so you may need color boosts sooner than every 3–5 years. Mention it at your consultation and we’ll plan for it.</p>"),
     ]),
]

# ---------- shell ----------
src = (SITE / "services.html").read_text()
pre = src[:src.index("  <main id=\"main\">")]
post = src[src.index("  </main>") + len("  </main>"):]
title = "FAQ | Moxi Studios, Avondale, Jacksonville"
desc = ("Answers about booking, policies, waxing prep and aftercare, nails, lash lifts and permanent makeup "
        "at Moxi Studios in Avondale, Jacksonville.")
head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", pre, flags=re.S)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', head)
head = head.replace(' aria-current="page"', '').replace('<a href="faq.html">', '<a href="faq.html" aria-current="page">')

jump = "\n".join(f'        <a href="#{sid}">{t}</a>' for sid, t, _, _ in FAQ)
sections = []
for sid, t, intro, qs in FAQ:
    items = "\n".join(
        f'''          <details class="faq__item" id="{qid}">
            <summary>{q}</summary>
            <div class="faq__answer">{a}</div>
          </details>''' for qid, q, a in qs)
    sections.append(f'''    <section class="faq" id="{sid}" aria-labelledby="{sid}-title">
      <div class="faq__aside">
        <h2 id="{sid}-title">{t}</h2>
        <p>{intro}</p>
      </div>
      <div class="faq__list">
{items}
      </div>
    </section>
''')

main = f'''  <main id="main">
    <header class="page-head">
      <h1>FAQ</h1>
      <p>Policies, prep and aftercare, answered plainly. Can’t find what you need? Text us at {TEXT}.</p>
      <nav class="jump" aria-label="FAQ sections">
{jump}
      </nav>
    </header>

    <!-- Generated by _build/build_faq.py. Edit the questions there, not here. -->

{"".join(sections)}
    <section class="book-note" aria-labelledby="book-note-title">
      <h2 id="book-note-title">Ready when you are</h2>
      <p>Every booking needs a card on file and agrees to our cancellation and no-show policy.</p>
      <div class="book-note__actions">
        <a class="pill pill--solid" href="{BOOK}">Book an appointment</a>
        <a class="text-link" href="services.html">See all services</a>
      </div>
    </section>
'''
(SITE / "faq.html").write_text(head + main + "  </main>" + post)
print("built faq.html:", sum(len(q) for *_, q in FAQ), "questions")
