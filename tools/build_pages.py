"""Generates the four case-study pages (large-image layout)."""
import os, glob

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "projects")
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(OUT + "/*.html"):
    os.remove(f)

ICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%226%22 fill=%22%23141414%22/%3E%3Ctext x=%2216%22 y=%2222%22 font-family=%22Arial%22 font-size=%2215%22 font-weight=%22600%22 fill=%22%23F2F1ED%22 text-anchor=%22middle%22%3EFJ%3C/text%3E%3C/svg%3E">'


def head(title, desc, og):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Filip Johansson</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title} | Filip Johansson">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="../assets/img/{og}">
{ICON}
<link rel="stylesheet" href="../assets/style.css">
</head>
<body class="p-{title.lower().replace('å','a')}">
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="../">Filip Johansson</a>
    <nav class="nav">
      <a href="../#work" aria-current="page">Work</a>
      <a href="../odds.html">Odds</a>
      <a href="../about.html">About</a>
      <a href="mailto:hello@filjo.se">Contact</a>
    </nav>
  </div>
</header>
<main>
"""


ORDER = [("celina.html", "Celina", "cel-header-wide.jpg", "50% 30%"),
         ("modulix.html", "Modulix", "mod-hero-wide.jpg", "47% 70%"),
         ("oris.html", "Canur", "oris-hero.jpg", "60% 50%"),
         ("abacka.html", "Åbacka", "aba-hero-wide.jpg", "50% 60%")]


def foot(next_href, next_name):
    # a full-width band split in two: the previous project on the left, the next one on the right
    i = [o[0] for o in ORDER].index(next_href)
    nxt, prv = ORDER[i], ORDER[(i - 2) % len(ORDER)]

    def half(o, side, word):
        return f"""    <a class="pn-half pn-{side}" href="{o[0]}" aria-label="{word} project: {o[1]}">
      <img src="../assets/img/{o[2]}" alt="" loading="lazy" style="object-position:{o[3]}">
      <span class="pn-text"><span class="pn-word">{word}</span><span class="pn-name">{o[1]}</span></span>
    </a>"""
    return f"""
  <nav class="prevnext" aria-label="More projects">
{half(nxt, "next", "next")}
  </nav>
</main>
<footer class="contact" id="contact">
  <div class="wrap">
    <div class="foot"><a class="contact-cta" href="mailto:hello@filjo.se">contact</a><span>© <span id="year">2026</span> Filip Johansson</span></div>
  </div>
</footer>
<script src="../assets/main.js"></script>
</body>
</html>
"""


def cover(src, alt, pos="50% 50%", cap=None):
    c = f'<p class="cap wrap">{cap}</p>' if cap else ""
    return f'  <div class="case-cover"><img src="../assets/img/{src}" alt="{alt}" style="object-position:{pos}"></div>{c}\n'


def cover_video(src, poster, alt):
    return f'  <div class="case-cover"><video autoplay muted loop playsinline preload="metadata" poster="../assets/video/{poster}" aria-label="{alt}"><source src="../assets/video/{src}" type="video/mp4"></video></div>\n'


def video_band(src, poster, alt, cap=None):
    c = f'<p class="cap wrap">{cap}</p>' if cap else ""
    return f'  <div class="vband reveal"><video data-inview muted loop playsinline preload="auto" poster="../assets/video/{poster}" aria-label="{alt}"><source src="../assets/video/{src}" type="video/mp4"></video></div>{c}\n'


def scrolly(src, poster, alt):
    return f"""  <section class="scrolly" data-scrolly aria-label="{alt}">
    <div class="scrolly-sticky">
      <video muted playsinline preload="auto" poster="../assets/video/{poster}"><source src="../assets/video/{src}" type="video/mp4"></video>
      <div class="scrolly-fade"></div>
      <p class="scrolly-hint">Scroll</p>
    </div>
  </section>
"""


def split_intro(img, alt, eyebrow, title, lead, meta):
    m = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)
    return f"""  <section class="case-split wrap">
    <div class="split-text reveal"><p class="eyebrow">{eyebrow}</p><h1 class="display">{title}</h1><p class="lead">{lead}</p><dl class="meta">{m}</dl></div>
    <figure class="split-img"><img src="../assets/img/{img}" alt="{alt}"></figure>
  </section>
"""


def intro(eyebrow, title, lead, meta):
    m = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in meta)
    return f"""  <section class="case-intro wrap">
    <div class="case-head">
      <div class="reveal"><h1 class="display">{title}</h1><p class="lead">{lead}</p></div>
      <dl class="meta reveal">{m}</dl>
    </div>
  </section>
"""


def pair(left, title, sub, body, right, rev=False):
    """Clean grid block: a wide picture with a short note under it, and a tall picture beside them.
    The tall picture always matches the height of the picture and note together."""
    r = " rev" if rev else ""
    return f"""  <section class="pair wrap{r}">
    <div class="pair-l">{left}<div class="note reveal"><h2 class="note-t">{title}</h2>{f'<p class="note-s">{sub}</p>' if sub else ""}{body}</div></div>
    <div class="pair-r">{right}</div>
  </section>
"""


def full(src, alt, pos="50% 50%"):
    """A picture on its own, edge to edge and close to the height of the screen."""
    return f'  <div class="full-shot"><img src="../assets/img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></div>\n'


def wide(src, alt, whole=False, pos="50% 50%", cap=None, ratio=None):
    """A large picture with the same side margins as the front page.
    whole=True shows the full picture at its own proportions (no cropping)."""
    w = " whole" if whole else ""
    c = f'<p class="cap">{cap}</p>' if cap else ""
    return f'  <div class="wide-shot{w} reveal"><img src="../assets/img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}{';aspect-ratio:' + ratio if ratio else ''}">{c}</div>\n'


def sec(label, html):
    """A named part of a case page (Project, Problem, Result, Process ...).
    The name becomes the small label of the section's first header, or a header of its own."""
    import re
    if label == "project":
        return html
    name = label[:1].upper() + label[1:]
    first = html.find("<section")
    end = html.find("<section", first + 1) if first >= 0 else -1
    head_part = html if end < 0 else html[:end]
    m = re.search(r'<p class="label( sec-l)?">[^<]*</p>', head_part)
    if m:
        return html[:m.start()] + f'<p class="label{m.group(1) or ""}">{name}</p>' + html[m.end():]
    m = re.search(r'<div class="chapter-text[^"]*">\s*<div>', head_part)
    if m:
        return html[:m.end()] + f'<p class="label sec-l">{name}</p>' + html[m.end():]
    if 'class="note reveal">' in head_part:
        return html.replace('class="note reveal">', f'class="note reveal"><p class="label note-l">{name}</p>', 1)
    if html.lstrip().startswith('<div class="wrap"><p class="quote'):
        return html.replace('<div class="wrap"><p class="quote', f'<div class="wrap"><p class="label quote-l">{name}</p><p class="quote', 1)
    return f'  <div class="wrap"><p class="label quote-l">{name}</p></div>\n' + html


def row(*items, cls="c2"):
    """A picture row in the clean grid: same gap as the Work page, no captions."""
    return f'  <div class="grow wrap {cls}">{"".join(items)}</div>\n'


def chapter(label, title, body, media="", side=""):
    hs = " has-side" if side else ""
    sd = f'<div class="side">{side}</div>' if side else ""
    lab = f'<p class="label sec-l">{label}</p>' if label else ""
    return f"""  <section class="chapter wrap">
    <div class="chapter-text{hs} reveal">
      <div>{lab}<h2>{title}</h2>{body}</div>{sd}
    </div>
{media}  </section>
"""


def fig(src, alt, cls="r45", cap=None):
    f = f'<figure class="{cls}"><img src="../assets/img/{src}" alt="{alt}" loading="lazy"></figure>'
    return f'<div class="figwrap">{f}<p class="cap">{cap}</p></div>' if cap else f


def vfig(src, poster, alt, cls="r169"):
    return f'<figure class="{cls}"><video data-inview muted loop playsinline preload="metadata" poster="../assets/video/{poster}" aria-label="{alt}"><source src="../assets/video/{src}" type="video/mp4"></video></figure>'


def ph(title, text, cls="r45"):
    return f'<div class="ph {cls}"><b>Placeholder · {title}</b>{text}</div>'


def dxffig(name, ratio=None):
    """A line drawing exported from Filip's DXF; its lines draw in when it scrolls into view."""
    import re
    svg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diagrams", name), encoding="utf-8").read().strip()
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    ar = ratio or f"{w:.2f}/{h:.2f}"
    return f'<figure class="dxf-fig" style="aspect-ratio:{ar};--swm:{w/380:.3f}">{svg}</figure>'


def svgfig(name, cls="r11 fit"):
    svg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diagrams", name), encoding="utf-8").read().strip()
    return f'<figure class="{cls}">{svg}</figure>'


def page(html):
    """Give a statement a full screen of its own, so the next part is out of view while it is read."""
    return html.replace('class="chapter wrap"', 'class="chapter wrap page"', 1)


def statement(label, text, body="", media="", side=""):
    """A chapter that opens with one large sentence instead of a heading and paragraphs.
    Wrap the second half of the sentence in <span class="mute"> to set it in grey."""
    hs = " has-side" if side else ""
    sd = f'<div class="side">{side}</div>' if side else ""
    lab = f'<p class="label sec-l">{label}</p>' if label else ""
    return f"""  <section class="chapter wrap">
    <div class="chapter-text{hs} reveal">
      <div>{lab}<h2 class="statement">{text}</h2>{body}</div>{sd}
    </div>
{media}  </section>
"""


def cols(items, numbered=False, on=None):
    """A full-width row of short text columns: process steps, principles or products.
    items: (title, text) pairs. numbered adds 01, 02... on: index of the item to highlight (others are dimmed)."""
    out = []
    for i, (t, x) in enumerate(items):
        cls = "" if on is None else (" on" if i == on else " dim")
        n = f'<span class="n">{i + 1:02d}</span>' if numbered else ""
        out.append(f'<div class="col{cls}">{n}<h3>{t}</h3><p>{x}</p></div>')
    return f'    <div class="cols reveal" style="--n:{len(items)}">{"".join(out)}</div>\n'


def timeline(items):
    """Numbered steps 1, 2, 3... each with a cut-out image, joined by a line. items: (src, alt, title, text)."""
    out = []
    for i, (src, alt, t, x) in enumerate(items):
        out.append(f'<li class="tl-i"><figure><img src="../assets/img/{src}" alt="{alt}" loading="lazy"></figure>'
                   f'<div class="tl-t"><span class="tl-n">{i + 1}</span><h3>{t}</h3><p>{x}</p></div></li>')
    return f'    <ol class="tl reveal" style="--n:{len(items)}">{"".join(out)}</ol>\n'


def specs(rows):
    """A two-column list of facts (label, value) instead of a paragraph."""
    r = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
    return f'<dl class="specs">{r}</dl>'


def media(cols, *items, cap=None):
    c = f'<p class="cap">{cap}</p>' if cap else ""
    return f'    <div class="media {cols} reveal">{"".join(items)}</div>{c}\n'


def bleed(src, alt, crop=False, pos="50% 50%", cap=None):
    c = f'<p class="cap wrap">{cap}</p>' if cap else ""
    cl = "bleed crop" if crop else "bleed"
    return f'  <div class="{cl} reveal"><img src="../assets/img/{src}" alt="{alt}" loading="lazy" style="object-position:{pos}"></div>{c}\n'


def quote(text):
    return f'  <div class="wrap"><p class="quote reveal">{text}</p></div>\n'


def write(name, html):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)
    print("wrote", name)


h = head("Celina", "Celina, a floating ceiling lamp for Reijmyre Glasbruk. Bachelor's thesis, Linköping University 2026.", "card-celina.jpg")
h += cover("cel-header-wide.jpg", "Celina pendant with blue inner glass above a set dining table in a bright room", "50% 30%")
_ = ""
_ += intro("Reijmyre Glasbruk · Bachelor's thesis · 2026", "Celina",
           "A ceiling lamp where glass meets metal to create a floating design, built to celebrate the colours Reijmyre Glasbruk is known for.",
           [("Year", "2026"), ("Client", "Reijmyre Glasbruk"),
            ("Capabilities", "Industrial design, mechanical design, prototyping, lighting")])

_ += statement("Introduction", 'Existing glass, new light. <span class="mute">Two pieces from Thomas Sandell\'s <i>Lina</i> collection for Reijmyre, one inside the other, turned into a ceiling lamp.</span>', """
      <p class="st-body">A bachelor's thesis for Reijmyre Glasbruk: combine glass the glassworks already makes with standard, purchased components into lighting that works technically, can be reproduced and meets today's requirements.</p>""",
    side=fig("cel-intro.jpg", "Ribbed Lina vases from Reijmyre in pink, amber, clear, blue and green glass on white shelves", "r45"))

_ += chapter("", "Handblown glass since 1810.",
          "<p>Reijmyre Glasbruk in Östergötland has blown glass by hand since 1810 and is known for its rich, saturated colours. Celina was designed around that heritage: instead of new moulds, it uses glass the glassworks already makes and lets light bring its colours forward.</p>")
_ += wide("cel-reijmyre.jpg", "Handblown Reijmyre tealight holders in amber, pink, green, clear, blue and turquoise glass with the Reijmyre 1810 Sweden emblem")

h += sec("project", _)

_ = ""
_ += page(statement("Problem", 'Beautiful glass, <span class="mute">but not made for light.</span>', """
      <p class="st-body">Reijmyre's saturated colours are the reason people buy the glass, yet the same qualities work against a lamp. Coloured glass tints all the light that passes through it, so a lamp that tries to light a whole room through it ends up casting the room in one colour. Glass is not solid like a shade either: a bulb seen through it glares, so the light source has to be hidden and diffused.</p>
      <p class="st-body">There is a business side too. Making a glass vase is costly, sales may go down, and handblown pieces whose dimensions are not good enough often end up in the trash. A product that gives these second grade vases a use improves the margins and is better for the environment.</p>
      <p class="st-body">On top of that, every piece is blown by hand and no two are exactly alike in thickness or shape. The challenge was to turn existing <i>Lina</i> vases into a ceiling lamp that lifts the colours of the glass, gives a soft and comfortable light, and can still be assembled and reproduced reliably from pieces that vary.</p>"""))
h += sec("problem", _)

_ = ""
_ += statement("", 'Glass Reijmyre already makes, <span class="mute">turned into a premium light.</span>', "")
_ += row(fig("cel-closing-render.jpg", "Celina pendants by a large window over the sea in a timber room with a desk hung on the wall and stools", "r710"),
         fig("cel-family.jpg", "Three Celina lamps with blue, green and amber inner glass against a concrete wall", "r710"))
_ += row(fig("cel-lit-pendant.jpg", "Celina lit, the blue inner glass glowing inside the ribbed clear outer glass against a warm wall", "r710"),
         fig("cel-dining-tall.jpg", "Celina with blue inner glass above a marble café table in a grey room", "r710"))

h += sec("result", _)

_ = ""
_ += chapter("Three principles of light", "Ambient luminescence.",
          "<p>Lighting designer Richard Kelly describes three kinds of light: ambient luminescence, focal glow and play of brilliants. Celina is built on the first, a soft, shadowless light that fills the room, with the coloured glass glowing at its centre.</p>",
          side=fig("cel-principles.jpg", "Diagram of Richard Kelly's three principles of light in a living room", "r43 fit"))
_ += pair(fig("cel-mood-living.jpg", "Bright living room with wooden furniture and large windows facing a lake", "r32", cap="Scandinavian"),
          "Moodboard", "",
          "<p>Five words set the tone for Celina: daylight and natural wood, the glow of handblown glass, Reijmyre's own warm colours, brushed metal against ribbed glass, and a soft light that welcomes you in.</p>",
          fig("cel-mood-blowing.jpg", "Glowing orange glass being shaped by hand at the glassworks", "r34", cap="Ambient"))
_ += row(fig("cel-mood-reijmyre.jpg", "Amber Reijmyre bubble vase on a cotton bag with the Reijmyre 1810 Sweden emblem", "r32", cap="Elegant"),
         fig("cel-mood-brass.jpg", "Brushed brass ring against clear ribbed glass", "r32", cap="Classic"))
_ += row(fig("cel-mood-globe.jpg", "A glowing opal globe on a green wall with soft rings of light around it", "r169", cap="Inviting"), cls="c1")

_ += chapter("Light tests", "Measured, not guessed.",
          "<p>Already in the concept phase, light sources and glass were tested in a light lab. A luminance meter showed how bright the glass appears and when a light source starts to glare, so the choice of colour temperature, luminous flux and globe could rest on measurements instead of a quick look.</p>",
          side=fig("cel-light-test.jpg", "Measuring the light from a glowing test box with a handheld luminance meter in a dim light lab", "r34"))
_ += pair(fig("cel-lab-grid.jpg", "Light lab tests of light sources inside Reijmyre glass", "r43", cap="Light lab: colour temperature, luminous flux, opal and filament globes, and glass structures"),
          "Process", "From light lab to floating glass",
          "<p>The light lab compared colour temperature, luminous flux, globe types and glass structures against Reijmyre's glass. Fifteen concepts followed. No.&nbsp;3 became Celina, developed in Fusion&nbsp;360 and through physical test versions.</p>",
          fig("cel-pink-test.jpg", "An early test version in pink glass hanging from its cable", "r34"))
_ += row(fig("cel-sketches.jpg", "Early concept sketches No. 1 to No. 6", "r11 fit", cap="Concepts No.&nbsp;1 to 6. No.&nbsp;3 went forward"),
         fig("cel-pink-glass.jpg", "Pink Lina glass with a waterjet cut opening for the cable and socket", "r11", cap="Waterjet cut opening in a <i>Lina</i> vase"))
_ += row(fig("cel-proto.jpg", "Early test version of Celina with a blue inner glass", "r34", cap="Test version with a blue inner glass"),
         fig("cel-proto-hang.jpg", "Test version hanging in the workshop to judge height and proportions", "r34", cap="Hung in the workshop to judge height and proportions"))

_ += quote('Hide the light source, <span class="mute">let the glass carry the colour.</span>')

h += sec("process", _)

_ = ""
_ += pair(fig("cel-wiring.jpg", "Fitting the bracket and GX53 holder into the top cap", "r43"),
          "Production &amp; assembly", "Optimised for production, easy to assemble",
          "<p>Everything except the glass is standard or simple to make: existing <i>Lina</i> vases with no new moulds, CNC turned aluminium parts and a hidden GX53 LED puck. The outer glass is clamped between the top cap and the lock ring, and the inner vase hangs on three 1&nbsp;mm wires held by the lock ring. A 300&nbsp;mm gravity pipe keeps the lamp straight, and a bent sheet metal bracket fixes the GX53 to the pipe with the cable running through it, so the ceiling canopy stays small.</p>",
          fig("cel-pipe.jpg", "The gravity pipe mounted in the CNC turned aluminium top cap", "r34"))
_ += row(fig("cel-bracket.jpg", "Bent sheet metal bracket with strain relief mounted on the GX53 holder", "r34", cap="Sheet metal bracket with strain relief on the GX53 holder"),
         fig("cel-lit.jpg", "The assembled lamp lit, with the blue inner glass glowing inside the ribbed outer glass", "r34", cap="The assembled lamp, lit"))
_ += chapter("", "One bracket, several jobs.",
          "<p>The mounting bracket was developed to serve several purposes at once and to keep the top part of the lamp as low as possible. Bent from a single sheet of metal, it is easy to produce and can only be fitted in one position. It connects directly to the gravity pipe and then works as the cable stop and holder for the GX53 mount.</p>",
          side=fig("cel-bracket-cad.jpg", "CAD model of the bent sheet metal mounting bracket with its centre hole for the gravity pipe and the tab for the cable", "r11"))

_ += video_band("celina-exploded.mp4", "celina-exploded.jpg", "Animated exploded view of Celina and its components")

h += sec("production", _)

_ = ""
_ += statement("Light", 'Soft ambience around the lamp, <span class="mute">useful light on the table below it.</span>', """
      <p class="st-body">The top of the inner vase is cut off to send an even beam downwards, and a fabric diffuser in the lock ring prevents glare. The distance between the light source and the glass is tuned to balance the glow around the lamp with the light on the table.</p>
      <div class="facts-row"><div>GX53<small>LED puck</small></div><div>2700 K<small>Colour temperature</small></div><div>500 lm<small>Luminous flux</small></div><div>300 mm<small>Gravity pipe</small></div></div>""",
    media("", fig("cel-diffuser.jpg", "How the fabric diffuser scatters light", "r32 fit")),
    side=svgfig("celina-light.svg", "r11 fit"))

h += sec("light", _)

_ = ""
_ += chapter("Vernissage", "Shown at the final vernissage.", """
      <p>Presented at Linköping University in a staged dining scene, with Reijmyre's vases and the project posters around it.</p>""",
    media("c2", fig("cel-vernissage-3.jpg", "Celina lit above a set round dinner table with tulips at the vernissage", "r34"), fig("cel-vernissage-4.jpg", "Close view of Celina glowing blue above the dinner table at the vernissage", "r34")),
    side=fig("cel-vernissage-2.jpg", "Celina lit above the dinner table at the vernissage", "r34"))
h += sec("vernissage", _)

write("celina.html", h + foot("modulix.html", "Modulix"))

h = head("Modulix", "Modulix, modular outdoor furniture in perforated metal. Materials for Design, Linköping University 2025.", "card-modulix.jpg")
h += cover("mod-hero-wide.jpg", "Modulix sofa in perforated aluminium on a sunlit wooden deck outside a timber house among pine trees", "47% 70%")
_ = ""
_ += intro("Materials for Design · 2025", "Modulix",
           "Modular outdoor furniture in perforated aluminium, designed to get people out into their gardens.",
           [("Year", "2025"), ("Context", "Materials for Design, Linköping University"),
            ("Theme", "Inconcrete brutalism"), ("Direction", "UT&amp;NJUT, get out and enjoy")])
_ += statement("Introduction", 'Getting people out into their gardens: <span class="mute">modular outdoor furniture for homes in Vadstena.</span>', """
      <p class="st-body">Modulix was made for a customer base in Vadstena, by lake Vättern, under the direction UT&amp;NJUT, get out and enjoy. The goal was furniture that makes it easier and more inspiring to spend time outside, and that adapts as needs change.</p>""")
_ += wide("mod-intro.jpg", "Vadstena seen from lake Vättern: the church spire, houses with red roofs and trees along the shore under a blue sky", whole=True, cap="Photo: Unsplash.")
h += sec("project", _)

_ = ""
_ += page(statement("Problem", 'Outdoor furniture is often bulky, <span class="mute">needs a lot of care and risks rusting or breaking.</span>', """
      <p class="st-body">The brief was a multimaterial product on the theme <i>Inconcrete brutalism</i>. Most outdoor furniture is heavy to move, takes up space when it is not in use and suffers in rain and a changing climate. The new furniture had to handle all of that without being damaged, and still make it easy to get outside.</p>"""))
h += sec("problem", _)

_ = ""
_ += statement("", '<span class="mute">One aluminium module, clamped together, becomes a</span> <span class="rotate" data-words="sofa,chair,table,sunbed"><span>sofa</span></span><span class="mute">.</span>', """
      <div class="facts-row"><div>1<small>Module</small></div><div class="inf">&infin;<small>Configurations</small></div><div>8.5 kg<small>Per module</small></div></div>""",
    """
    <div class="viewer reveal">
      <script type="module" src="../assets/js/model-viewer.min.js"></script>
      <div class="cfg-tabs" role="tablist" aria-label="Modulix configurations">
        <button role="tab" aria-selected="true" data-src="modulix-sofa.glb" data-alt="/_blob/3c91870297e62bc04a1f9375acbfe499" data-cap="Two seat modules with upright modules as armrests and backrest, plus cushions.">Sofa</button>
        <button role="tab" aria-selected="false" data-src="modulix-single.glb" data-alt="/_blob/92ab692d7303f423be727a82c0cbbb20" data-cap="One module as a side table or stool.">Side table</button>
        <button role="tab" aria-selected="false" data-src="modulix-lounger.glb" data-alt="/_blob/804200318404638ceea0e552f4bab41f" data-cap="Two modules end to end with an upright backrest and a full-length cushion.">Sun lounger</button>
        <button role="tab" aria-selected="false" data-src="modulix-stack.glb" data-alt="/_blob/233151c03e19b26ea81ecd89e0fcc364" data-cap="One stack for winter, with the cushions stored inside each module.">Winter storage</button>
      </div>
      <model-viewer id="mod-viewer" src="../assets/models/modulix-sofa.glb" alt="Interactive 3D model of Modulix configurations" camera-controls disable-zoom loading="lazy" interaction-prompt="auto" interaction-prompt-style="basic" interaction-prompt-threshold="600" shadow-intensity="0.8" exposure="1.05" environment-image="neutral" camera-orbit="35deg 70deg auto" ar ar-modes="webxr scene-viewer quick-look" touch-action="pan-y">
        <div slot="interaction-prompt" class="drag-hint"><svg viewBox="0 0 64 32" aria-hidden="true"><path class="arr" d="M8 16l5-5M8 16l5 5"/><path class="arr" d="M56 16l-5-5M56 16l-5 5"/><g class="mouse"><rect x="24" y="5" width="16" height="23" rx="8"/><path d="M32 9v5"/></g></svg><span class="hint-mouse">Drag to rotate</span><span class="hint-touch">Swipe to rotate</span></div>
      </model-viewer>
      <p class="cap"><span id="mod-cap">Two seat modules with upright modules as armrests and backrest, plus cushions.</span> Drag to rotate.</p>
      <script>
        (function(){var mv=document.getElementById('mod-viewer'),cap=document.getElementById('mod-cap'),bs=document.querySelectorAll('.cfg-tabs button'),cur=bs[0];
        mv.addEventListener('error',function(){var a=cur.dataset.alt;if(a&&mv.getAttribute('src')!==a)mv.setAttribute('src',a);});
        bs.forEach(function(b){b.addEventListener('click',function(){cur=b;bs.forEach(function(x){x.setAttribute('aria-selected',x===b)});mv.setAttribute('src','../assets/models/'+b.dataset.src);cap.textContent=b.dataset.cap;});});})();
      </script>
    </div>
""")
_ += quote('Create, rebuild and adapt. <span class="mute">Modulix makes it possible.</span>')
_ += wide("mod-garden.jpg", "Modulix sofa in perforated aluminium with grey cushions on a brick plaza beneath a brutalist concrete staircase", whole=True)
h += sec("result", _)

_ = ""
_ += chapter("Process", "From sketch to sheet metal.",
    "<p>The sketches moved step by step from heavy brutalist forms to a single module. Foam blocks and a sheet metal scale model then tested proportions and joints.</p>",
    timeline([("mod-tl-1.jpg", "Sketches of heavy, curved mesh forms", "Brutalist forms", "Heavy shapes, like a mesh, taken from the theme."),
              ("mod-tl-2.jpg", "Sketches of chairs folded from perforated sheet", "Perforated sheet", "Seats folded from perforated metal sheet."),
              ("mod-tl-3.jpg", "Sketches of slatted chairs and loungers", "Repeating forms", "One shape repeated to build seats and loungers."),
              ("mod-tl-4.jpg", "Sketches of soft, rounded blocks combined into a chair, a table and stools", "Rounded modules", "Soft blocks that combine into chairs and tables."),
              ("mod-tl-5.jpg", "Sketches of one module used as a sofa, a lounger and an armrest", "Module system", "A single module that becomes every piece.")]) +
    media("c2", fig("mod-foam-1.jpg", "Blue foam model of modules combined into a chair", "r11"), fig("mod-foam-2.jpg", "Blue foam blocks testing how modules combine", "r11"), cap="Foam models testing how the modules combine.") +
    media("c2", fig("mod-process-1.jpg", "Cutting perforated sheet for the scale model", "r34"), fig("mod-model.jpg", "The finished Modulix scale model as a sofa", "r34"), cap="Building the scale model."))
_ += row(fig("mod-poster-render.jpg", "Modulix poster: a render of the sofa's armrest module on a sunlit deck", "r710"),
         fig("mod-poster-process.jpg", "Modulix process poster: sketches, the module system, materials, technical solutions and production steps", "r710"))
_ += wide("mod-exhibit.jpg", "The Modulix scale model in front of the project poster at the exhibition", pos="50% 55%", cap="The scale model in front of the posters at the exhibition.")
h += sec("process", _)

_ = ""
_ += chapter("Technical details", "Light, dry and simple to assemble.", specs([
        ("Module", "Perforated aluminium sheet, about 8.5 kg, light enough to carry and stack"),
        ("Production", "Cut from flat sheet, perforated and bent twice, with an inner frame of bent tube in a profile of two parts"),
        ("Clamp and feet", "Powder coated steel with EPDM rubber, protecting both the module and the deck"),
        ("Mounting", "Modules join through the side walls with one clamp, simple to mount and take apart"),
        ("Cushions", "Polyester mesh with quick drying foam and a cover in solution dyed polyester")]),
    cols([("Easy to store and use", "The modules stack, so the furniture takes little space when it is not in use."),
          ("Dries fast", "Perforated aluminium and quick drying foam let rain run straight through."),
          ("Durable and free of maintenance", "Aluminium modules, powder coated steel clamps with EPDM rubber and covers in solution dyed polyester."),
          ("Flexible and adaptable", "One module, joined with simple clamps, becomes a chair, sofa, table or sun lounger.")], numbered=True) +
    media("", fig("mod-production.jpg", "Production steps: flat sheet, perforated, bent twice, with bent tube frames in a profile of two parts; and the clamp joining two modules", "fit"), cap="Production from flat sheet to module, and the clamp that joins modules.") +
    media("", vfig("mod-clamp-seq.mp4", "mod-clamp-seq.jpg", "Section view of the clamp: the wing nut turns on the M12 bolt and pulls the two module tubes together"), cap="A clamp pulls the two jaws together and locks the modules side by side with an easy to use handle."),
    side=fig("mod-clamp.jpg", "Clamp joining two modules", "r45"))
h += sec("technical details", _)

write("modulix.html", h + foot("oris.html", "Canur"))

h = head("Canur", "Canur, a family of audio products with a shared design language and headphones powered by Epishine's flexible solar cells. Linköping University 2024.", "card-oris.jpg")
h += cover("oris-hero.jpg", "Canur headphones on aluminium stands", "60% 50%")
_ = ""
_ += intro("Course project · Year 1 · 2024", "Canur",
           "A family of three audio products with one design language, where the headphones harvest light through a flexible solar cell in the headband.",
           [("Year", "2024"), ("Context", "Year 1, Linköping University"),
            ("Products", "S1 compact speaker, S2 home speaker, S3 headphones"), ("Capabilities", "Industrial design, CMF, CAD, rendering")])

_ += statement("Introduction", 'A functional electronic product <span class="mute">that helps people in their everyday life.</span>', """
      <p class="st-body">The brief was to create an electronic product that is genuinely useful. Sound follows people through the day: on the way to work, at home and in moments of rest. Canur became a family of three audio products, headphones and two speakers, where the headphones draw energy from the light around them.</p>""",
    "",
    side=fig("oris-intro.jpg", "A person in a scarf looking up, city lights blurred behind her", "r45", cap="Photo: Unsplash."))
h += sec("project", _)

_ = ""
_ += page(statement("Problem", 'New energy technology exists, <span class="mute">but hardly any everyday electronics use it.</span>', """
      <p class="st-body">Thin, flexible printed solar cells, like the ones Epishine develops in Linköping, can harvest energy from ordinary indoor light. They open up products that top themselves up while they are used or simply left in a lit room, with less charging and fewer cables.</p>
      <p class="st-body">Yet very few electronic products take advantage of these innovations, and even fewer are designed with materials that can break down or be taken care of at the end of their life. Most electronics still depend on the wall socket and end up as waste that is hard to handle. Canur explores how a solar cell can become a natural part of an everyday product: in the S3 headphones it follows the curve of the headband and becomes part of the look instead of being hidden.</p>
      <p class="credit-logo"><span>Solar cell technology</span><img src="../assets/img/epishine-logo.png" alt="Epishine" width="134" height="29"></p>""",
    "",
    side=fig("oris-epishine.jpg", "A flexible Epishine solar cell bent between two fingers", "r45", cap="Photo: Epishine.")))
h += sec("problem", _)

_ = ""
_ += statement("", 'Three products, one design language: <span class="mute">calm, soft volumes broken by precise horizontal grooves.</span>', "",
    media("c2", fig("oris-s1.jpg", "S1 compact speaker with horizontal grooves", "r45", cap="<b>S1</b> Compact speaker. Shares the organic pebble shape of the headphones."),
          fig("oris-s2.jpg", "S2 home speaker with horizontal grooves", "r45", cap="<b>S2</b> Home speaker. Shares the horizontal grooves with S1.")),
    side=fig("oris-s3.jpg", "S3 headphones on their aluminium stand", "r45", cap="<b>S3</b> Headphones with a solar cell in the headband."))
_ += wide("oris-family.jpg", "The Canur family: S1, S3 and S2 side by side", whole=True)
h += sec("result", _)

_ = ""
_ += statement("Process", 'It started with the earcup. <span class="mute">Its side profile was drawn again and again before the rest of the headphones followed.</span>', """
      <p class="st-body">The first concepts were drawn as side views to find a cup that is comfortable to wear and easy to recognise: from a soft, tilted pebble, to a rounder square, to a larger oval. From there the work moved into 3D, where cup, yoke and headband were developed together, one step at a time, towards the final S3.</p>""",
    media("dxf-side", dxffig("oris-earcup.svg") + '<div class="dxf-keys k3"><span>#1</span><span>#2</span><span>#3</span></div>'))
_ += row(fig("oris-c1.jpg", "Concept 1 in 3D: a double rail headband with a fork above each earcup, shaped like a pebble", "r45", cap="<b>Concept 1</b> A double rail band and a fork that holds a soft cup shaped like a pebble."),
         fig("oris-c2.jpg", "Concept 2 in 3D: the same double rail band with squarer earcups", "r45", cap="<b>Concept 2</b> The same band and fork with a squarer, flatter cup."))
_ += row(fig("oris-c3.jpg", "Concept 3 in 3D: a single earcup with a black cushion and a frame wrapping its edge", "r45", cap="<b>Concept 3</b> The cup grows and tilts, and a frame wraps around its edge."),
         fig("oris-c4.jpg", "Concept 4 in 3D: complete headphones with a black padded band, slim stems and sage green earcups", "r45", cap="<b>Concept 4</b> A complete pair: padded band, slim stems and fuller cups."))
_ += row(fig("oris-c5.jpg", "Concept 5 in 3D: headphones with sage green earcups fitted on a white mannequin head", "r169", cap="<b>Concept 5</b> Tried on a head to check size and proportions."), cls="c1")
h += sec("process", _)


_ = ""
_ += """  <section class="mat wrap">
    <p class="label">Materials</p>
    <h2 class="mat-words reveal">Cool metal, <span class="mute">soft textile.</span></h2>
    <p class="mat-body reveal">Metal frames the sound and gives a precise feel. Mesh textile adds warmth where the products meet the body.</p>
  </section>
"""
h += sec("materials", _)

_ = ""
# dark full-width band: one big number, one bar, three figures
_ += """  <section class="calc-band" aria-label="What the light is worth">
    <div class="wrap">
      <p class="label">What the light is worth</p>
      <div class="calc-hero reveal">
        <div class="facts-row calc-big"><div>22 %</div></div>
        <p class="calc-lead">of the headphones' daily energy could come from the light around them.</p>
      </div>
      <div class="calc-bar reveal" role="img" aria-label="22 percent of daily energy from light, 78 percent from the charger">
        <div class="calc-track"><i></i></div>
        <div class="calc-keys"><span class="k-light">From light</span><span class="k-grid">From the charger</span></div>
      </div>
      <div class="facts-row calc-facts reveal"><div class="good">+28 %<small>More days between charges</small></div><div class="good">&minus;22 %<small>Smaller battery, same charging</small></div><div class="good">55 g<small>Less CO&#8322;e per headphone</small></div></div>
      <p class="calc-note">Concept estimate based on typical values for Epishine's indoor solar cells.</p>
    </div>
  </section>
"""
h += sec("energy", _)

_ = ""
_ += '  <div class="fp-band">\n'
_ += statement("Footprint", 'About 30 % lower climate footprint <span class="mute">than typical over ear headphones, before they are even switched on.</span>', """
      <div class="facts-row"><div class="good">&minus;30 %<small>Cradle to gate CO&#8322;e</small></div><div>5.25 kg<small>CO&#8322;e per S3</small></div><div class="good">&minus;2.2 kg<small>Per pair produced</small></div></div>""",
    """    <div class="fp-props reveal"><p class="fp-title">Where the footprint comes from, Canur S3</p><div class="fp-stack"><i class="s0" style="width:42%" title="Electronics and solar cell 42 %"></i><i class="s1" style="width:23%" title="Manufacturing &amp; logistics 23 %"></i><i class="s2" style="width:21%" title="Aluminium 21 %"></i><i class="s3" style="width:6%" title="Textile and foam 6 %"></i><i class="s4" style="width:4%" title="Polymers 4 %"></i><i class="s5" style="width:4%" title="Battery 4 %"></i></div><dl><div><dt><span class="sw s0"></span>Electronics and solar cell</dt><dd>42 %</dd></div><div><dt><span class="sw s1"></span>Manufacturing &amp; logistics</dt><dd>23 %</dd></div><div><dt><span class="sw s2"></span>Aluminium</dt><dd>21 %</dd></div><div><dt><span class="sw s3"></span>Textile and foam</dt><dd>6 %</dd></div><div><dt><span class="sw s4"></span>Polymers</dt><dd>4 %</dd></div><div><dt><span class="sw s5"></span>Battery</dt><dd>4 %</dd></div></dl></div>
    <p class="fp-title">Material highlights</p>
    <div class="fp-cards reveal"><div class="fp-card"><div class="swatch alu"></div><h3>Recycled aluminium</h3><p>Ear cups and stand in recycled aluminium, which takes around 5 % of the energy of new aluminium and can be recycled again and again.</p></div><div class="fp-card"><div class="swatch mesh"></div><h3>Recycled mesh textile</h3><p>Headband and ear cushions in a mesh woven from recycled PET. The cushions are removable, so they can be washed or replaced.</p></div><div class="fp-card"><div class="swatch cell"></div><h3>Printed solar cell</h3><p>Epishine's organic cell is printed in a thin roll to roll process and replaces part of the battery the headphones would otherwise need.</p></div></div>
""" + cols([("Use phase", "Light tops up the battery, so the headphones are charged less often, and the battery works through fewer cycles over its life."),
            ("End of life", "Cushions, headband and battery can be replaced instead of the whole product, and the aluminium can be recycled.")]))
_ += "  </div>\n"
h += sec("footprint", _)

write("oris.html", h + foot("abacka.html", "Åbacka"))

h = head("Åbacka", "Åbacka, outdoor furniture made for its site by Stångån in Linköping. Linköping University 2024.", "card-abacka.jpg")
h += cover("aba-hero-wide.jpg", "Åbacka deck, slatted loungers and pergola by the river", "50% 60%")
_ = ""
_ += intro("Course project · Year 1 · 2024", "Åbacka",
           "Outdoor furniture made for its site, with form, function and material taken from the place itself.",
           [("Year", "2024"), ("Context", "Year 1, Linköping University"),
            ("Location", "Stångån by Drottningbron, Linköping")])
_ += statement("Introduction", 'Outdoor furniture for one place: <span class="mute">the riverbank along Stångån in Linköping.</span>', """
      <p class="st-body">The site is a grassy slope on the east bank, just south of Drottningbron, where a walking path follows the water. The brief was to design furniture for this one place, with form, function and material taken from the site itself.</p>""",
    "",
    side=fig("aba-intro.jpg", "A white canal boat gliding along Stångån at sunset, past a wooden pavilion on a jetty", "r45", cap='Photo: Publikhavet, via <a href="https://tadigut.nu/plats/centrala-stangastraket-halsans-stig-linkoping/" target="_blank" rel="noopener">tadigut.nu</a>'))
h += sec("project", _)

_ = ""
_ += page(statement("Problem", 'How could the riverbank along Stångån in Linköping become a place to sit, <span class="mute">not just a path people walk past?</span>', ""))
h += sec("problem", _)

_ = ""
_ += statement("Result", 'A pergola like a tree <span class="mute">connects the path with the seating area and invites people down to the water.</span>', """
      <p class="st-body">It gives a new way of enjoying the area, with many different experiences along the riverbank.</p>""")
_ += '  <div class="wide-shot whole logo-shot reveal"><img src="../assets/img/aba-hero-wide.jpg" alt="Render of the Åbacka deck with the two slatted sofas and the steel pergola by Stångån" loading="lazy"><img class="shot-logo" src="../assets/img/aba-logo.svg" alt="Åbacka logo: från generation till generation, sedan 2024"></div>\n'
_ += statement("Meeting place", 'Two sofas with seats back to back, <span class="mute">so different groups can share the same place.</span>', """
      <p class="st-body">Some sit facing the path and the people walking by, others face the water. A passage between the sofas leads down to the river, where there is room to sit right at the edge of the deck.</p>""",
    "",
    side=svgfig("abacka-meeting.svg", "r32 fit"))
_ += wide("aba-sofa-render.jpg", "Render of an Åbacka sofa: cream slats curving up into a backrest along one side, on a yellow base", whole=True)
_ += statement("The sofa", 'One profile, two ways to sit. <span class="mute">The backrest sits off centre, with a short, upright seat on one side and a long, reclined seat on the other.</span>', "",
    media("dxf-side", dxffig("abacka-side.svg") + '<div class="dxf-keys"><span>Short side: upright</span><span>Long side: reclined</span></div>') +
    media("c2 dxf-pair", dxffig("abacka-front.svg", "3/2"), dxffig("abacka-top.svg", "3/2"), cap="Front view and plan view.") +
    cols([("Short side", "A steep back and a shallow seat for sitting up straight, talking and watching people pass."),
          ("Long side", "A deep seat and a reclined back for leaning back, lounging or lying down."),
          ("Stepped ends", "The backrest steps down slat by slat towards both ends, so the sofa has no hard corners."),
          ("Curved in plan", "Seen from above, the slats shift along the length and give the seat edge a soft curve.")]))
h += sec("result", _)

_ = ""
_ += statement("Process", 'It started on site: <span class="mute">how people move along the path, where they stop and how the slope meets the water.</span>', "",
    media("c2", fig("aba-site-1.jpg", "The path along Stångån", "r43"), fig("aba-site-2.jpg", "People walking along the riverbank", "r43"), cap="The path along Stångån, and the slope down to the water."),
    side=svgfig("abacka-map.svg", "r45 fit"))
_ += statement("", 'Repetition as a method: <span class="mute">simple discs and slices, cut and stacked, to find how the riverbank could become a place to sit.</span>', """
      <p class="st-body">Quick models in cardboard and foam explored rhythm, curves and height. Studying the surroundings meant the area was designed for this exact place, making use of what the site itself offers.</p>""",
        media("c2", fig("aba-proc-3.jpg", "Cutting sections for the model", "r34"), fig("aba-proc-1.jpg", "Model parts on the workshop table", "r34"), cap="From loose experiments to cut sections.") +
    media("c2", fig("aba-proc-4.jpg", "Assembling the model base", "r34"), fig("aba-model-1.jpg", "Finished model", "r34"), cap="Assembling the base, and the finished model."),
    side=fig("aba-discs.jpg", "Cardboard and foam discs glued into flowing, wavelike forms on the workshop table", "r43"))
h += sec("process", _)

_ = ""
_ += """  <section class="mat wrap">
    <p class="label">Materials</p>
    <h2 class="mat-words reveal">Quartz composite slats, <span class="mute">leaves in robust steel.</span></h2>
    <p class="mat-body reveal">The form comes from how it is produced: cut slats stacked into seats, and steel leaves forming the pergola. No part is repeated anywhere else, which makes the place unique and built to last.</p>
    <div class="mat-cards reveal">
      <div class="mat-card"><figure class="r32"><img src="../assets/img/aba-mat-quartz.jpg" alt="The sofa's cream slats in quartz composite, stepping down towards the end" loading="lazy"></figure>
        <h3>Quartz composite slats</h3><p>Hard as stone and nonporous, so it doesn't rot, splinter or soak up water. The seats dry quickly after rain, need no oiling and stand up to sun, frost and the wear of a public place. Each slat is cut to its own profile.</p></div>
      <div class="mat-card"><figure class="r32"><img src="../assets/img/aba-mat-steel.jpg" alt="The pergola's branching steel leaves reaching out over the path" loading="lazy"></figure>
        <h3>Robust steel leaves</h3><p>Steel carries long, slender branches on few supports, so the pergola can reach out over the path like a tree and give shade and shelter. It invites people in from the path and ties it to the social area. Rising straight up at the base, it is hard to climb, making the place safe and social for everyone.</p></div>
    </div>
  </section>
"""
h += sec("materials", _)

write("abacka.html", h + foot("celina.html", "Celina"))


# ---------- Odds: smaller projects and studies on one page (written to the site root) ----------
# Add a project by adding an entry to ODDS. media: ("pair", ratio, [item, item]) or ("wide", ratio, [item]);
# item: ("img" | "video", file, alt). Images live in assets/img, videos (with a .jpg poster of the same name) in assets/video.
ODDS = [
    ("Cordless screwdriver", "A compact cordless screwdriver. It started as a vector sketch and was then modelled, rendered and animated as a short product film.",
     [("wide", "16/9", [("video", "odd-screwdriver.mp4", "Animation of two green cordless screwdrivers on a wooden board scattered with screws")]),
      ("pair", "16/9", [("img", "odd-screwdriver-sketch.jpg", "Inkscape sketch of the screwdriver in blue with red details and a grey grip"),
                        ("img", "odd-screwdriver.jpg", "Side view render of the green and grey cordless screwdriver with a red trigger")])]),
    ("Glue gun", "From a quick digital sketch to a clay model, to test how the grip feels in the hand, and on to a finished render.",
     [("wide", "2/1", [("img", "odd-gluegun-render.jpg", "Render of a white glue gun with a dark blue trigger and cable on a grey background")]),
      ("pair", "1/1", [("img", "area-concept.jpg", "Digital sketch of a glue gun"),
                       ("img", "area-prototyping.jpg", "Hand holding a clay model of a glue gun")])]),
    ("Tape dispenser", "A new take on the classic tape dispenser, with a silhouette inspired by the peaks of the Karakoram range. A functional design made to be injection moulded in a single mould for large scale production.",
     [("wide", "2/1", [("k2", "", "The ridge of K2 and its smaller neighbour in the Karakoram, traced as a line that turns into the side profile of the tape dispenser")]),
      ("pair", "4/3", [("img", "odd-tape-1.jpg", "Side view render of the dark blue tape dispenser with its sloping body, amber tape roll and ORIAM logo"),
                       ("img", "odd-tape-2.jpg", "The tape dispenser straight from above, with the tape roll on its axle and the tape running out to the cutter")])]),
    ("Familjen", "A social app for older people to keep in touch with their family. Messages, photos, calls and the calendar sit in one calm feed, without the clutter and hidden menus of today’s social media platforms.",
     [("wide", "2/1", [("img", "odd-app.jpg", "Four screens of the Familjen app: the family feed, a menu for new posts, a menu with map, calendar and settings, and a photo with a comment field")])]),
    ("Unreal Engine warehouse", "A landscape and warehouse built in Unreal Engine to show the possibilities of self driving warehouses in the future. Using splines and programming, it became a working system that updates in real time.",
     [("wide", "16/9", [("img", "odd-unreal.jpg", "Real time render of a warehouse with trucks in a desert landscape, with a yellow warning sign in the foreground")]),
      ("wide", "2/1", [("img", "odd-unreal-hall.jpg", "Inside the warehouse: red pallet racks under a steel truss roof, with forklift trucks parked by the wall")]),
      ("pair", "4/3", [("img", "odd-unreal-truck.jpg", "Render of the forklift truck model with a pale mast and forks against a plaster wall"),
                       ("img", "odd-unreal-editor.jpg", "Unreal Engine viewport showing the spline paths the forklifts follow across the warehouse floor")])]),
    ("Vaccine sphere handler", "A concept for a mobile vaccine factory that can be deployed in any kind of landscape. Inside, this machine picks fragile vaccine spheres from one fast machine and hands every other sphere to two slower ones.",
     [("wide", "1063/499", [("img", "odd-machine-side.jpg", "Side view of the machine with an inclined screw conveyor between two black end plates")]),
      ("pair", "4/3", [("img", "odd-machine-1.jpg", "The machine from above with two blue screw conveyors and an Arduino board"),
                       ("img", "odd-machine-2.jpg", "The machine seen from above: the delta arm on the left, two blue screw conveyors and the Arduino board")])]),
]


# K2 -> tape dispenser: the ridge of the two peaks is drawn on the photo, then the same line
# morphs into the dispenser's side profile (traced from Filip's Inkscape drawing, scaled 4.3x).
K2_RIDGE = [(0,240),(62,190),(150,263),(200,258),(275,175),(375,90),(470,12),(560,85),(650,129),(750,192),(860,310),(900,320)]
_T = lambda x, y: (round(207 + (x - 44.3) * 3.6), round(374 - (169 - y) * 3.6))   # Inkscape mm -> svg units (centred in the 900x450 frame)
K2_TAPE = [_T(44.3,169),_T(44.3,116.7),_T(53.5,116.7),_T(81.6,140.5),_T(110,126.1),_T(140,111),_T(179.1,91.3),_T(179.1,110),_T(179.1,140),_T(179.1,169),_T(110,169),_T(44.3,169)]

ODDS_BG = "<script>/* a new soft background tone on every visit, never the same twice in a row */(function(){var c=['#DCE8F5','#F5DCDC','#DDEED5','#F6E7C4','#E6DCF4','#F8DCC8','#D3ECE7','#F3D8E9'],l=-1;try{l=+sessionStorage.getItem('oddsBg')}catch(e){}var n;do{n=Math.floor(Math.random()*c.length)}while(n===l);try{sessionStorage.setItem('oddsBg',n)}catch(e){}document.documentElement.style.setProperty('--bg',c[n])})();</script>"

def k2_morph(alt):
    d = lambda pts: "M" + " L".join(f"{x},{y}" for x, y in pts)
    ridge, tape = d(K2_RIDGE), d(K2_TAPE)
    a = lambda attr, frm, to, beg, dur, extra="": (f'<animate attributeName="{attr}" from="{frm}" to="{to}" begin="{beg}s" dur="{dur}s" '
                                                  f'fill="freeze" calcMode="spline" keySplines=".45 0 .2 1" keyTimes="0;1"{extra}/>')
    det = 'fill="none" stroke="#141414" stroke-width="2.4" opacity="0"'
    rx, ry = _T(143.0, 116.1); b0, b1 = _T(44.3, 159.2), _T(179.1, 159.2); t0, t1 = _T(44.3, 116.2), _T(113, 116.2)
    s1, s2 = _T(44.3, 159.2), _T(179.1, 91.3); m = (s2[1] - s1[1]) / (s2[0] - s1[0])
    cx1, cy1, cx2, cy2 = 0, round(s1[1] - m * s1[0]), 900, round(s1[1] + m * (900 - s1[0]))
    fade = a("opacity", 0, 1, 4.6, .9)
    return (f'<figure class="k2"><svg data-morph viewBox="0 0 900 450" role="img" aria-label="{alt}">'
            f'<defs><clipPath id="k2-above"><polygon points="0,0 900,0 {cx2},{cy2} {cx1},{cy1}"/></clipPath></defs>'
            '<rect width="900" height="450" fill="#ECEBE7"/>'
            f'<image href="assets/img/odd-k2.jpg" width="900" height="600" preserveAspectRatio="xMidYMid slice">{a("opacity",1,0,2.6,2.0)}</image>'
            f'<path d="{ridge}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
            f'{a("stroke-dashoffset",1,0,.3,2.0)}<set attributeName="stroke-dasharray" to="none" begin="2.4s" fill="freeze"/>{a("d",ridge,tape,2.6,2.0)}{a("stroke","#ffffff","#141414",2.6,2.0)}{a("stroke-width",3,2.4,2.6,2.0)}</path>'
            f'<g clip-path="url(#k2-above)"><circle cx="{rx}" cy="{ry}" r="108" {det}>{fade}</circle><circle cx="{rx}" cy="{ry}" r="65" {det}>{fade}</circle>'
            f'<circle cx="{rx}" cy="{ry}" r="47" {det}>{fade}</circle></g>'
            f'<path d="M{b0[0]},{b0[1]} L{b1[0]},{b1[1]} M{t0[0]},{t0[1]} L{t1[0]},{t1[1]}" {det}>{fade}</path>'
            f'<text x="36" y="52" class="k2-l" fill="#fff" style="fill:#fff">{a("opacity",1,0,2.6,1.2)}K2, Karakoram</text>'
            f'<text x="36" y="52" class="k2-l" opacity="0">{fade}Tape dispenser</text>'
            '</svg></figure>')


def odd_item(kind, src, alt):
    if kind == "k2":
        return k2_morph(alt)
    if kind == "video":
        poster = src.rsplit(".", 1)[0] + ".jpg"
        return (f'<figure><video data-inview muted loop playsinline preload="metadata" poster="assets/video/{poster}" aria-label="{alt}">'
                f'<source src="assets/video/{src}" type="video/mp4"></video></figure>')
    return f'<figure><img src="assets/img/{src}" alt="{alt}" loading="lazy"></figure>'


def odds_page():
    body = []
    for name, text, media in ODDS:
        m = "".join(f'<div class="odd-media {"c2" if kind == "pair" else "c1"}" style="--ar:{ar}">{"".join(odd_item(*it) for it in items)}</div>'
                    for kind, ar, items in media)
        body.append(f'  <section class="odd wrap reveal">\n    <div class="odd-head"><h2>{name}</h2><p>{text}</p></div>\n    {m}\n  </section>\n')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Odds | Filip Johansson</title>
<meta name="description" content="Odds: smaller projects, quick studies and side projects by industrial designer Filip Johansson.">
<meta property="og:title" content="Odds | Filip Johansson">
<meta property="og:image" content="assets/img/odd-screwdriver.jpg">
{ICON}
<link rel="stylesheet" href="assets/style.css">
{ODDS_BG}
</head>
<body class="odds-page">
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="./">Filip Johansson</a>
    <nav class="nav">
      <a href="./#work">Work</a>
      <a href="odds.html" aria-current="page">Odds</a>
      <a href="about.html">About</a>
      <a href="mailto:hello@filjo.se">Contact</a>
    </nav>
  </div>
</header>
<main>
  <section class="odds-hero">
    <h1 class="visually-hidden">Odds</h1>
    <div class="marquee" aria-hidden="true"><div class="mq-track">{"".join('<span class="display">Odds</span>' for _ in range(12))}</div></div>
    <div class="wrap reveal"><p class="lead">Smaller projects, quick studies and things made on the side.</p></div>
  </section>
{"".join(body)}</main>

<footer id="contact" class="contact">
  <div class="wrap">
    <h2 class="display"><a class="contact-cta" href="mailto:hello@filjo.se">contact</a></h2>
    <div class="foot"><span>© <span id="year">2026</span> Filip Johansson</span></div>
  </div>
</footer>

<script src="assets/main.js"></script>
</body>
</html>
"""


with open(os.path.join(OUT, "..", "odds.html"), "w") as f:
    f.write(odds_page())
print("wrote odds.html")
