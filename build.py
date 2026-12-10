#!/usr/bin/env python3
"""Builds the static pages for heyimchris.com: shared shell + per-page main content.

Run: python3 build.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'


# Header wordmark: live text, so it stays sharp at any size. site.js flips
# letters between the sans and the italic serif on a short loop.
WORDMARK = (
    '<a class="site-name" href="/" aria-label="Chris Edington, home"><span data-wordmark aria-hidden="true">'
    + "".join("<span>&nbsp;</span>" if c == " " else f"<span>{c}</span>" for c in "Chris Edington")
    + "</span></a>"
)


def shell(path, title, description, main, og_description=None, extra_head="", index=True):
    og_description = og_description or description
    robots = "" if index else '  <meta name="robots" content="noindex" />\n'
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-6TJBZGSJ59"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-6TJBZGSJ59');
  </script>
  <script>document.documentElement.className = 'js';</script>
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
{robots}  <link rel="canonical" href="https://heyimchris.com/{path}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{og_description}" />
  <meta property="og:url" content="https://heyimchris.com/{path}" />
  <meta property="og:image" content="https://heyimchris.com/assets/og-image.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Hey, I&rsquo;m Chris, in bold black type beside a lime three-eyed smiley face" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="theme-color" content="#ffffff" />
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png" />
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" />
  <link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/assets/fonts/instrument-serif-latin-400-italic.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="/site.css" />
  <script defer src="/_vercel/insights/script.js"></script>
{extra_head}</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="grid-bg" aria-hidden="true"><canvas data-grid></canvas></div>
  <header class="site-header">
    <div class="wrap header-inner">
      {WORDMARK}
      <nav class="site-nav" aria-label="Primary">
        <a href="/#builds">Builds</a>
        <a href="/#about">About</a>
        <a href="/#notes">Notes</a>
        <a href="/#contact">Contact</a>
      </nav>
    </div>
  </header>

{main}
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <p>&copy; <span data-year>2026</span> Chris Edington</p>
      <p>Pittsburgh, PA</p>
    </div>
  </footer>
  <script src="/site.js" defer></script>
</body>
</html>
"""


def write(filename, html):
    with open(os.path.join(ROOT, filename), "w") as f:
        f.write(html)
    print("wrote", filename)


# ---------------------------------------------------------------- HOME
PERSON_SCHEMA = """  <script type="application/ld+json">
  {"@context":"https://schema.org","@type":"Person","name":"Chris Edington","url":"https://heyimchris.com/","jobTitle":"Creative director and founder","address":{"@type":"PostalAddress","addressLocality":"Pittsburgh","addressRegion":"PA","addressCountry":"US"},"worksFor":{"@type":"Organization","name":"Edington Studio","url":"https://www.edington.co"},"sameAs":["https://www.edington.co","https://www.shopquell.co","https://www.mrsniffs.co","https://www.linkedin.com/in/chris-edington/","https://dribbble.com/ChrisEdington"]}
  </script>
"""

HOME_MAIN = """  <main id="main">
    <section class="hero wrap">
      <p class="status"><span class="dot" aria-hidden="true"></span>Building three, sold one</p>
      <h1 data-reveal>Hey, I&rsquo;m Chris. I build brands. <span>Some for founders, some for myself.</span></h1>
    </section>

    <section class="builds wrap" id="builds" aria-label="Builds">
      <div class="cards">

        <article class="card is-active" data-card>
          <img class="card-img" src="/assets/edington-studio-work.jpg" alt="" />
          <button class="card-toggle" type="button" aria-expanded="true" aria-label="Edington Studio"></button>
          <span class="card-spine" aria-hidden="true">Edington Studio</span>
          <div class="card-body">
            <div class="card-top"><span>01 / 04</span><span class="card-years">2024 to now</span></div>
            <div class="card-meta">
              <div>
                <h2 class="card-name">Edington Studio</h2>
                <p class="card-line">Brand studio for founder-led companies.</p>
                <p class="card-role"><span class="tag tag--active">Active</span>Founder, creative director</p>
              </div>
              <div class="card-links"><a class="card-cta card-cta--ghost" href="https://www.instagram.com/heyitschrise/" target="_blank" rel="noopener" aria-label="Instagram: @heyitschrise">@heyitschrise</a><a class="card-cta" href="https://www.edington.co" target="_blank" rel="noopener">edington.co <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a></div>
            </div>
          </div>
        </article>

        <article class="card" data-card>
          <img class="card-img" src="/assets/quell-product.jpg" alt="" />
          <button class="card-toggle" type="button" aria-expanded="false" aria-label="Quell"></button>
          <span class="card-spine" aria-hidden="true">Quell</span>
          <div class="card-body">
            <div class="card-top"><span>02 / 04</span><span class="card-years">2023 to now</span></div>
            <div class="card-meta">
              <div>
                <h2 class="card-name">Quell</h2>
                <p class="card-line">Art supplies for working artists.</p>
                <p class="card-role"><span class="tag tag--active">Active</span>Co-founder</p>
              </div>
              <div class="card-links"><a class="card-cta card-cta--ghost" href="https://www.instagram.com/shop.quell/" target="_blank" rel="noopener" tabindex="-1" aria-label="Instagram: @shop.quell">@shop.quell</a><a class="card-cta" href="https://www.shopquell.co" target="_blank" rel="noopener" tabindex="-1">shopquell.co <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a></div>
            </div>
          </div>
        </article>

        <article class="card" data-card>
          <img class="card-img" src="/assets/mr-sniffs-incense.jpg" alt="" />
          <button class="card-toggle" type="button" aria-expanded="false" aria-label="Mr. Sniff&rsquo;s"></button>
          <span class="card-spine" aria-hidden="true">Mr. Sniff&rsquo;s</span>
          <div class="card-body">
            <div class="card-top"><span>03 / 04</span><span class="card-years">2026 to now</span></div>
            <div class="card-meta">
              <div>
                <h2 class="card-name">Mr. Sniff&rsquo;s</h2>
                <p class="card-line">Incense, built from scratch.</p>
                <p class="card-role"><span class="tag tag--active">Active</span>Co-founder</p>
              </div>
              <div class="card-links"><a class="card-cta card-cta--ghost" href="https://www.instagram.com/mrsniffs.co/" target="_blank" rel="noopener" tabindex="-1" aria-label="Instagram: @mrsniffs.co">@mrsniffs.co</a><a class="card-cta" href="https://www.mrsniffs.co" target="_blank" rel="noopener" tabindex="-1">mrsniffs.co <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a></div>
            </div>
          </div>
        </article>

        <article class="card" data-card>
          <img class="card-img" src="/assets/puddle-pirate-hats.jpg" alt="" />
          <button class="card-toggle" type="button" aria-expanded="false" aria-label="Puddle Pirate"></button>
          <span class="card-spine" aria-hidden="true">Puddle Pirate</span>
          <div class="card-body">
            <div class="card-top"><span>04 / 04</span><span class="card-years">2013 to 2023</span></div>
            <div class="card-meta">
              <div>
                <h2 class="card-name">Puddle Pirate</h2>
                <p class="card-line">Apparel for the Coast Guard community.</p>
                <p class="card-role"><span class="tag">Sold 2023</span>Founder</p>
              </div>
              <div class="card-links"><a class="card-cta card-cta--ghost" href="https://www.instagram.com/Puddlepirateco/" target="_blank" rel="noopener" tabindex="-1" aria-label="Instagram: @Puddlepirateco">@Puddlepirateco</a></div>
            </div>
          </div>
        </article>

      </div>
    </section>

    <div class="wrap">
      <section class="section" id="about">
        <h2 class="section-label">About</h2>
        <div>
          <p class="lead">Creative director by trade, founder by habit. I like the part where the idea has to survive contact with a factory, a P&amp;L, and a customer.</p>
          <div class="prose">
            <p>I spent the first half of my career in agencies and in-house, working on Porsche, Audi, and Milk-Bone, then as creative director and CMO at Island Brands USA. Along the way I started Puddle Pirate, an apparel brand for the Coast Guard community, ran it for ten years, and sold it in 2023.</p>
            <p>Now I split my time between Edington Studio, where I build brands for founder-led companies, and two of my own: Quell and Mr. Sniff&rsquo;s.</p>
          </div>
          <dl class="facts">
            <div><dt>Based in</dt><dd>Pittsburgh, PA</dd></div>
            <div><dt>Service</dt><dd>U.S. Coast Guard, 2004 to 2008</dd></div>
            <div><dt>Education</dt><dd>B.A. Graphic Design, Art Institute of Charleston</dd></div>
            <div><dt>Credential</dt><dd>Edington Studio is a certified veteran-owned small business (VOSB)</dd></div>
          </dl>
        </div>
      </section>

      <section class="section" id="notes">
        <h2 class="section-label">Notes</h2>
        <ul class="rows">
          <li><a href="/notes.html#discipline-is-the-strategy"><span class="row-meta">On building</span><span class="row-title">Discipline is the strategy</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a></li>
          <li><a href="/notes.html#what-owning-it-taught-me"><span class="row-meta">On owning what you sell</span><span class="row-title">What running my own P&amp;L taught me</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a></li>
        </ul>
      </section>

      <section class="section" id="contact">
        <h2 class="section-label">Contact</h2>
        <div>
          <a class="contact-mail" href="mailto:chris@edington.co">chris@edington.co</a>
          <p class="contact-links">
            <a href="https://www.linkedin.com/in/chris-edington/" target="_blank" rel="noopener">LinkedIn <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a>
            <a href="https://dribbble.com/ChrisEdington" target="_blank" rel="noopener">Dribbble <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a>
          </p>
          <p class="contact-note">Need a brand built? That&rsquo;s Edington Studio, at <a href="https://www.edington.co" target="_blank" rel="noopener">edington.co</a>.</p>
        </div>
      </section>
    </div>
  </main>

"""

write("index.html", shell(
    "",
    "Chris Edington — Creative director and founder",
    "Chris Edington builds brands: Edington Studio for founders, plus his own, Quell and Mr. Sniff&rsquo;s. Previously founded and sold Puddle Pirate. Based in Pittsburgh, PA.",
    HOME_MAIN,
    og_description="The things I&rsquo;ve built and am building: Edington Studio, Quell, Mr. Sniff&rsquo;s, and Puddle Pirate.",
    extra_head=PERSON_SCHEMA,
))

# ---------------------------------------------------------------- NOTES
NOTES = [
    ("discipline-is-the-strategy", "On building", "Discipline is the strategy", [
        "Every founder I&rsquo;ve worked with has a strategy deck. Almost none of them have a production calendar. That&rsquo;s the gap. Strategy tells you what to build. Discipline is what actually builds it.",
        "I learned this before I learned branding. In the Coast Guard, the plan mattered less than whether you showed up and executed it in bad conditions. Design school never taught me that. Running two of my own consumer brands did.",
        "When I sit down with a founder now, I spend less time on the mood board than most creative directors would like to admit. I spend more time on the calendar: what ships this week, who owns it, what happens if it slips. A brand with a beautiful identity and no production discipline is a brand that never launches.",
        "Strategy is the map. Discipline is the mileage. Most businesses fail on the second one, not the first.",
    ]),
    ("what-owning-it-taught-me", "On owning what you sell", "What running my own P&amp;L taught me", [
        "Client work teaches you craft. Owning a brand teaches you consequence.",
        "When I advised brands as a creative director, a bad packaging decision was a hard conversation. Owning Puddle Pirate Co., and now Quell and Mr. Sniff&rsquo;s, made a bad packaging decision a cost I pay, a shipment I have to explain, a customer I have to win back myself. That difference changes how carefully you work.",
        "It also changes what you charge for. I don&rsquo;t sell mood boards anymore. I sell the judgment that comes from having paid for my own mistakes already. That&rsquo;s what a founder is really hiring when they hire Edington Studio: someone who has run the numbers on his own brand and knows what a decision costs before he makes it for yours.",
        "Most creative directors have opinions about business. I have a P&amp;L with my name on it. That&rsquo;s the difference worth paying for.",
    ]),
]

notes_html = "".join(f"""
      <article class="section note" id="{slug}">
        <p class="section-label">{category}</p>
        <div>
          <h2 class="lead">{title}</h2>
          <div class="prose">
{chr(10).join(f"            <p>{p}</p>" for p in paras)}
          </div>
        </div>
      </article>
""" for slug, category, title, paras in NOTES)

NOTES_MAIN = f"""  <main id="main">
    <section class="hero hero--page wrap">
      <h1 data-reveal>Notes. <span>Short, occasional. On brand, business, and building more than one thing at a time.</span></h1>
    </section>
    <div class="wrap">{notes_html}    </div>
  </main>
"""

write("notes.html", shell(
    "notes.html",
    "Notes — Chris Edington",
    "Short, occasional writing from Chris Edington on brand discipline, ownership, and building more than one thing at a time.",
    NOTES_MAIN,
))

# ---------------------------------------------------------------- 404
MAIN_404 = f"""  <main id="main">
    <section class="hero hero--page wrap">
      <p class="status"><span class="dot" aria-hidden="true"></span>404</p>
      <h1 data-reveal>Page not found. <span>It may have moved when the site got simpler.</span></h1>
      <p class="contact-links"><a href="/">Back home {ARROW}</a></p>
    </section>
  </main>
"""

write("404.html", shell("404.html", "Page not found — Chris Edington", "This page does not exist.", MAIN_404, index=False))
