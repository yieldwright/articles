"""Builds the Yieldwright articles site into the repo folder given as argv[1]."""
import os, sys, html, json

OUT = sys.argv[1]
SITE = "https://articles.yieldwright.com"
MAIN = "https://yieldwright.com"
AUDIT = MAIN + "/#rank"
CALC = MAIN + "/#fee-calculator"
UPDATED = "December 2026"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces&family=Lora:ital@0;1'
         '&family=Source+Serif+4:wght@600&family=Work+Sans:wght@400;500&display=swap" rel="stylesheet">')

HEADER = f'''<header class="top"><div class="wrap wide">
<a class="brand" href="{MAIN}">Yieldwright</a>
<nav class="nav"><a href="/">Articles</a><a class="hide-sm" href="{CALC}">Fee calculator</a><a class="btn" href="{AUDIT}">Free audit</a></nav>
</div></header>'''

FOOTER = f'''<footer class="foot"><div class="wrap wide">
<span class="cred">Hilton-trained &middot; 1,500+ rooms managed &middot; PriceLabs RM Partner</span>
<span><a href="{MAIN}">yieldwright.com</a> &middot; <a href="{AUDIT}">Free revenue audit</a> &middot; <a href="{CALC}">Free fee check</a> &middot; <a href="{MAIN}/#privacy">Privacy</a></span>
<span>&copy; 2026 Yieldwright</span>
</div></footer>'''

AUDIT_BOX = f'''<aside class="audit">
<h2>Where does your rental rank?</h2>
<p>I'll send you a free one-page audit that ranks your rental against similar ones nearby on nightly rate and occupancy, and shows the yearly gap in dollars.</p>
<a class="btn" href="{AUDIT}">Get your free audit &rarr;</a>
<p class="small">Want to check a fee change first? Try the <a href="{CALC}">free fee calculator</a>.</p>
</aside>
<p class="about"><strong>Marvin Braxton</strong> is a Hilton-trained revenue manager (1,500+ rooms managed) and a PriceLabs RM Partner. He runs the pricing for short-term rental owners at <a href="{MAIN}">Yieldwright</a>.</p>'''


def page(path, title, desc, body, article=None):
    url = SITE + "/" + (path + "/" if path else "")
    ld = ""
    if article:
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "Article", "headline": title,
            "description": desc, "dateModified": article if isinstance(article, str) else "2026-12-08",
            "author": {"@type": "Person", "name": "Marvin Braxton"},
            "publisher": {"@type": "Organization", "name": "Yieldwright", "url": MAIN},
            "mainEntityOfPage": url}) + '</script>'
    t = html.escape(title); d = html.escape(desc)
    doc = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}{"" if "Yieldwright" in title else " | Yieldwright"}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"article" if article else "website"}">
<meta property="og:site_name" content="Yieldwright">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="/style.css">
{ld}
</head><body>
{HEADER}
{body}
{FOOTER}
</body></html>
'''
    folder = os.path.join(OUT, path) if path else OUT
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w") as f:
        f.write(doc)
    return url


def hero(eyebrow, title, lede):
    return f'''<section class="hero"><div class="wrap">
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
<p class="byline">By <strong>Marvin Braxton</strong>, Hilton-trained revenue manager &middot; Updated {UPDATED}</p>
</div></section>'''


ARTICLES = []

# ---------------------------------------------------------------- Vrbo
slug = "vrbo-12-percent-fee"
title = "Vrbo's 12% fee: what to change in your pricing"
desc = "Vrbo now takes 12% from pay-per-booking hosts, cleaning fee included. What it does to your take-home and the price change that keeps you whole."
body = hero("Fees", title, "Vrbo now charges hosts on its pay-per-booking plan a 12% commission. Here is what it is charged on, what it does to your take-home, and the change I would make.") + f'''
<article><div class="wrap">
<h2>What Vrbo charges</h2>
<p>According to Vrbo's own help page, Vrbo takes 12% of the rental amount plus any fees you charge the guest, like cleaning, pet or boat fees.</p>
<p>It does not take the 12% from its own traveler service fee, taxes, refundable deposits or insurance. If Vrbo processes the guest's payment, there is no separate payment processing fee. If you use your own payment processor, that processor's fees come on top of the 12%.</p>
<p>The guest pays Vrbo's traveler service fee on top of your price. It is not part of your 12%, and you do not set it.</p>
<p>According to PriceLabs, the 12% applies to bookings made from October 29, 2026, and it follows the date the booking was made, not the stay date. Vrbo also says it is no longer accepting new annual subscription listings, and existing subscriptions may not be renewed.</p>
<div class="callout"><p>Your exact rate shows in your Vrbo dashboard. Check it there before you change anything.</p></div>

<h2>What it does to your take-home</h2>
<p>A made-up example: two nights at $300 plus a $150 cleaning fee. The booking total is $750.</p>
<p>At 12%, Vrbo keeps $90 and you keep $660. Note that $18 of that $90 comes off your cleaning fee, because the 12% applies to it too.</p>
<p>Before the change, pay-per-booking hosts paid about 8% in total (a 5% commission plus 3% payment processing). On the same booking you kept $690. Now you keep $660, so $30 less on one two-night stay.</p>

<h2>The arithmetic to stay whole</h2>
<div class="math">New price = old price &times; (1 &minus; your old rate) &divide; 0.88<br>From 8%: 0.92 &divide; 0.88 = 1.045</div>
<p>Your Vrbo prices need to be about 4.5% higher to bring home the same money.</p>
<p>In the example, you need a $784 booking to keep $690. Leave cleaning at $150 and the nightly rate goes from $300 to $318. Check: 2 &times; $318 + $150 = $786, and 88% of $786 is $691.68.</p>
<p>Use the rate on your own past Vrbo payout statements, not the 8% in my example. If you paid less before, you need a bigger raise. If you paid more, a smaller one. The <a href="{CALC}">free fee calculator</a> does this math for Vrbo and Airbnb with your own numbers.</p>

<h2>What I would change</h2>
<ol>
<li><strong>Raise Vrbo only.</strong> Your Airbnb and direct bookings have their own costs, so don't move every price by 4.5% because one site changed. If your pricing tool or channel manager can add a Vrbo-only markup, put it there. If you change prices inside Vrbo instead, check after the next sync that your tool did not overwrite them.</li>
<li><strong>Decide where the cleaning fee money comes from.</strong> The 12% now applies to it. You can raise the cleaning fee, or leave it and put the whole raise on the nightly rate. Guests compare the total, so pick one and keep it simple.</li>
<li><strong>Watch your Vrbo bookings for the next month.</strong> If similar rentals nearby keep filling on Vrbo and yours slows, your Vrbo price is now too high for what guests see after their service fee. Pull it back a step rather than dropping the markup.</li>
<li><strong>Look at your cheapest nights.</strong> A slow-season night that barely paid before now pays more in fees. That is a good time to check your minimum price.</li>
</ol>
<p class="note">Sources: Vrbo help center, &ldquo;About the pay-per-booking (PPB) model&rdquo;; Vrbo host terms of service (effective November 20, 2026); PriceLabs blog on Vrbo host fees (start date). The example booking is made up for the arithmetic.</p>
{AUDIT_BOX}
</div></article>'''
ARTICLES.append((slug, title, desc, "Fees", body))

# ---------------------------------------------------------------- PriceLabs
slug = "is-pricelabs-worth-it-broken-bow"
title = "Is PriceLabs worth it for a Broken Bow cabin?"
desc = "What PriceLabs costs, where Broken Bow owners get stuck with the default settings, and how to tell if it is working, with real 3-bedroom market numbers."
body = hero("Broken Bow &middot; Tools", title, "Short answer: yes, if someone sets it up for your cabin and keeps checking it. The tool is cheap. The settings are where the money is.") + f'''
<article><div class="wrap">
<h2>What PriceLabs does</h2>
<p>PriceLabs updates your nightly rate and minimum stay every day, for every date on your calendar, and syncs them to Airbnb, Vrbo, Booking.com or your booking system. It adjusts for demand in your area, the season, the day of the week, and how close or far out the date is.</p>

<h2>What it costs</h2>
<p>PriceLabs' plans page lists $19.99 per listing per month in the US, with lower rates from the second listing on. There is also a plan that charges 1% of your booking revenue instead. You get a 30-day free trial with no credit card, and you can pause or cancel anytime.</p>
<p>For a typical Broken Bow cabin that is a small cost. The middle 3-bedroom cabin in Broken Bow earned about <strong>$46,400</strong> in nightly rate over the last 12 months. A year of PriceLabs at $19.99 a month is about $240, roughly half a percent of that.</p>

<h2>Where owners get stuck</h2>
<p>Buying PriceLabs does not mean your pricing is handled. A few things decide whether it earns its fee.</p>
<h3>Your base price</h3>
<p>PriceLabs builds every rate around a base price you set. Set it too low and the tool will happily fill your calendar at rates that are too cheap. PriceLabs itself says to review your base price monthly.</p>
<h3>Your minimum price</h3>
<p>If you leave it blank, PriceLabs uses a safety minimum of 30% below your base price. On a slow weeknight that can be lower than you would ever choose.</p>
<h3>Last-minute discounts</h3>
<p>By default PriceLabs applies a gradual 30% discount over the next 15 days. In a weekend-driven market like Broken Bow, it is worth checking whether that default is cutting Friday and Saturday rates that would have booked anyway.</p>
<h3>Weekends and holidays</h3>
<p>PriceLabs has settings for day of week, weekends, far-out dates and seasons, but it only uses them the way you set them. Holiday weekends and local events usually need their own minimum stay and their own price.</p>
<h3>Prices only change when sync is on</h3>
<p>It sounds basic, but PriceLabs says your prices will not change until you turn on &ldquo;Sync Prices.&rdquo;</p>

<h2>How to tell if it is working</h2>
<p>Compare your cabin with similar cabins nearby, not with last year. If your occupancy and nightly rate both sit below cabins like yours, the settings need work, not the cabin.</p>
<p>The spread is wide. Among Broken Bow 3-bedroom cabins open most of the year, the top quarter earned <strong>$64,300 or more</strong> in nightly rate over the last 12 months, about <strong>$17,900 more</strong> than the middle cabin. The top-quarter cabins booked more nights (about 63% occupancy against 46%) and charged more per night.</p>

<h2>So is it worth it?</h2>
<p>For a cabin earning real money, the tool usually pays for itself if the settings fit your cabin and someone looks at them every month. Left on defaults, it is a guess with a monthly fee.</p>
<p class="note">Market figures are estimates from PriceLabs Market Dashboards: Airbnb 3-bedroom listings in Broken Bow open at least 292 nights and listed at least 12 months (447 cabins), 12 months to November 22, 2026. They count nightly rate only, before cleaning fees, so they will read lower than an owner's own totals. PriceLabs prices and defaults are from PriceLabs' plans page and help center.</p>
{AUDIT_BOX}
</div></article>'''
ARTICLES.append((slug, title, desc, "Broken Bow &middot; Tools", body))

# ---------------------------------------------------------------- Comparison
slug = "pricing-only-vs-full-service-manager"
title = "Pricing only, or a full-service manager?"
desc = "What a full-service vacation rental manager costs, what a pricing-only service costs, and what you still do yourself with each, worked out on $50,000 a year."
body = hero("Choosing help", title, "A full-service manager runs the whole rental for you. I do one job: your nightly rates. Here is what each costs and what you still do yourself, so you can pick the one that fits.") + f'''
<article><div class="wrap">
<h2>What a full-service manager costs</h2>
<p>Most managers take a share of every booking. Published examples:</p>
<ul>
<li>One Broken Bow and Hochatown manager charges 20% of rental revenue, counted after platform fees and taxes come out. Cleaning fees pass through to the cleaners. Repairs, supplies, linens and hot tub service are billed to the owner at cost.</li>
<li>One Galveston manager says managers there typically charge 20% to 30% of gross rental revenue, with housekeeping billed separately.</li>
<li>National guides put traditional full-service management at 25% to 35% of gross revenue, and one puts the full range at 10% to 40%.</li>
</ul>
<p>The percent alone does not tell you the cost. Ask what it is charged on (the full booking, or what is left after fees and taxes) and what is billed on top.</p>

<h2>What pricing only costs</h2>
<p>$249 per property per month, plus your own PriceLabs subscription (PriceLabs lists $19.99 per listing per month in the US). The fee is the same whether you have a big month or a slow one.</p>

<h2>Worked example: $50,000 a year in rental revenue</h2>
<p>This is arithmetic, not a forecast.</p>
<div class="table-scroll"><table>
<tr><th></th><th>Yearly cost</th></tr>
<tr><td>Manager at 20%</td><td>$10,000</td></tr>
<tr><td>Manager at 25%</td><td>$12,500</td></tr>
<tr><td>Manager at 30%</td><td>$15,000</td></tr>
<tr><td>Pricing only</td><td>$2,988, plus about $240 for PriceLabs</td></tr>
</table></div>
<p>A manager's share grows as your bookings grow. A flat fee does not.</p>

<h2>What you get, and what you still do</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Full-service manager</th><th>Pricing only (me)</th></tr>
<tr><td>Nightly rates, minimum stays, holiday and event dates</td><td>Yes</td><td>Yes</td></tr>
<tr><td>A monthly report on how you did against similar rentals nearby</td><td>Varies</td><td>Yes</td></tr>
<tr><td>Guest messages and reviews</td><td>Yes</td><td>You</td></tr>
<tr><td>Cleaners, turnovers, supplies</td><td>Yes</td><td>You</td></tr>
<tr><td>Repairs and hot tub service</td><td>Coordinated, billed to you</td><td>You</td></tr>
<tr><td>Listing photos and setup</td><td>Often</td><td>You</td></tr>
<tr><td>Who controls the calendar and the listing</td><td>The manager, under their contract</td><td>You</td></tr>
</table></div>

<h2>Which one fits you</h2>
<p>A manager makes sense if you live far away, don't want guest messages at 10pm, or don't have reliable cleaners. That work is real and worth paying for.</p>
<p>Pricing only makes sense if you already handle guests and cleaners, the house runs fine, and the open question is whether your nightly rates are right. That is the part I do, and I came to it from hotel revenue management.</p>
<p class="note">Manager fees are from published pages of one Broken Bow manager and one Galveston manager, and from national vacation rental management guides, read November 2026. PriceLabs price from PriceLabs' plans page.</p>
{AUDIT_BOX}
</div></article>'''
ARTICLES.append((slug, title, desc, "Choosing help", body))

# ---------------------------------------------------------------- Galveston earnings
slug = "galveston-vacation-house-earnings"
title = "What does a Galveston vacation house earn on Airbnb?"
desc = "What the middle and top-quarter Galveston houses earned on Airbnb in the last 12 months, by bedroom count, with beachfront vs not."
body = hero("Galveston &middot; Market", title, "Over the last 12 months, the middle 3-bedroom Galveston house on Airbnb earned about $32,800 and the middle 4-bedroom about $48,000, before cleaning fees. The top quarter earned much more, and among 3- and 4-bedroom houses off the beach, they charged more a night and still booked more of their nights.") + f'''
<article><div class="wrap">
<h2>Where these numbers come from</h2>
<p>I pulled the Galveston Island Airbnb listings in PriceLabs Market Dashboards for the 12 months ending Nov 30, 2026: 4,009 listings. I kept the 1,096 that Airbnb lists as an &ldquo;Entire home&rdquo; and that were open at least 292 nights (about 80% of the year), were not flagged as new listings and earned something. Condos, townhouses, cottages, bungalows, guesthouses and other listing types are left out.</p>
<p>All figures are estimates. They count nightly rate only, before cleaning fees, so they will usually read lower than your own totals, which include cleaning fees. &ldquo;The middle&rdquo; means the median: half the houses earned more, half earned less. &ldquo;Top quarter&rdquo; is the line the best-earning 25% of houses sit above. &ldquo;Nightly rate&rdquo; here means what a house earned per booked night.</p>

<h2>What a Galveston house earns, by bedroom count</h2>
<div class="table-scroll"><table>
<tr><th>Bedrooms</th><th>Houses</th><th>The middle earned</th><th>Top quarter starts at</th><th>Middle occupancy</th><th>Middle nightly rate</th></tr>
<tr><td>2</td><td>224</td><td>$26,200</td><td>$36,100</td><td>52%</td><td>$156</td></tr>
<tr><td>3</td><td>402</td><td>$32,800</td><td>$47,600</td><td>45%</td><td>$230</td></tr>
<tr><td>4</td><td>257</td><td>$48,000</td><td>$71,700</td><td>45%</td><td>$326</td></tr>
<tr><td>5</td><td>110</td><td>$78,200</td><td>$109,500</td><td>47%</td><td>$512</td></tr>
</table></div>
<p>Each figure is its own middle, so occupancy, nightly rate and open nights will not multiply out exactly to the earnings figure. Occupancy here means the share of open nights that were booked.</p>
<p>Across 2 to 5 bedrooms, the middle house was booked between 45% and 52% of the nights it was open. The jump from the middle to the top quarter is roughly $10,000 a year for a 2-bedroom and more than $20,000 for a 4-bedroom.</p>

<h2>Beachfront houses earn much more</h2>
<p>Among 3-bedroom houses, the 38 the data marks as beachfront had a middle of $50,900. The 364 that are not had a middle of $32,000. That is about 59% more.</p>
<p>Among 4-bedroom houses, the 39 beachfront houses had a middle of $73,400, against $43,100 for the 218 that are not. That is about 70% more.</p>
<p>You cannot move your house closer to the water. So the more useful question is what separates the best houses from the middle ones in the same group.</p>

<h2>The top quarter is not winning by being cheaper</h2>
<p>I took the 3- and 4-bedroom houses that are not beachfront and ranked them by earnings per open night, so a house that blocked more nights is not penalized. Then I compared the top quarter with the middle half (the houses between the bottom quarter and the top quarter), using the typical (median) house in each group.</p>
<ul>
<li><strong>3 bedrooms:</strong> the typical top-quarter house charged $313 a night and was booked 61% of its open nights. The typical middle-half house charged $209 and was booked 45%.</li>
<li><strong>4 bedrooms:</strong> the typical top-quarter house charged $458 a night and was booked 62%. The typical middle-half house charged $290 and was booked 44%.</li>
</ul>
<p>So the best-earning houses charged 50% to 60% more a night and still filled more of their nights. This does not prove price is the reason. Other things can play a part, such as finish, photos, reviews and exact location. But as a group, the top quarter did not get there by undercutting on price.</p>

<h2>What I would check if your house sits in the middle</h2>
<p>This part is my advice, not a finding from the data.</p>
<ol>
<li><strong>Work out your own number the same way.</strong> Take the last 12 months of revenue from nightly rates only, before Airbnb or Vrbo take their fees and leaving out cleaning fees, across Airbnb, Vrbo and direct bookings, and divide by the nights you were open. Across all the houses in this data, beachfront included, the middle earned about $95 per open night with 3 bedrooms and $135 with 4. The top quarter starts at about $136 and $200. Every house in this data was open at least 292 nights.</li>
<li><strong>If you are booked well over half your open nights but earn below the middle, look at your nightly rate first.</strong> I would read busy and below the middle as a sign the rate is low for your house.</li>
<li><strong>If you are booked well under 40% of your open nights and your nightly rate is at or above the typical top-quarter rate above</strong> ($313 for a 3-bedroom off the beach, $458 for a 4-bedroom off the beach), I would read that as a rate running ahead of what guests will pay for your house. Look at weekdays and the slower months before you cut weekends.</li>
<li><strong>If both your occupancy and your nightly rate are soft, look at your settings before the house:</strong> base price, minimum price, minimum stay and last-minute discounts.</li>
</ol>
<p>The middle house in Galveston is not a bad house. But the gap to the top quarter is large, and among 3- and 4-bedroom houses off the beach, the ones in it charge more, not less.</p>
<p class="note">Sources: PriceLabs Market Dashboards, Galveston Island Airbnb listings, 12 months ending Nov 30, 2026 (estimates, nightly rate only, before cleaning fees); PriceLabs help pages &ldquo;Market Dashboards: Methodology &amp; Terminology&rdquo; and &ldquo;PriceLabs Market Intel Dashboards Frequently Asked Questions&rdquo;.</p>
{AUDIT_BOX}
</div></article>'''
ARTICLES.insert(0, (slug, title, desc, "Galveston &middot; Market", body))

# ---------------------------------------------------------------- Valentine's 2027
slug = "valentines-weekend-2027-pricing"
title = "Valentine's Day 2027 lands on Presidents' Day weekend"
desc = "Valentine's Day 2027 is a Sunday, the day before Presidents' Day. What the overlap means for short-term rental demand that weekend."
body = hero("Holidays &middot; PriceLabs", title, "Valentine's Day overlaps with Presidents' Day weekend in 2027. Valentine's Day is Sunday, February 14, and Presidents' Day is Monday, February 15, so I expect more traffic than usual for that Sunday.") + f'''
<article><div class="wrap">
<h2>How the dates line up</h2>
<ul>
<li>Friday, February 12 and Saturday, February 13: the start of the long weekend.</li>
<li>Sunday, February 14: Valentine's Day, and the night before a federal holiday.</li>
<li>Monday, February 15: Presidents' Day. Federal law sets Washington's Birthday, its official name, on the third Monday in February.</li>
<li>Tuesday, February 16: a regular weekday again.</li>
</ul>

<h2>Why that Sunday should be busier than usual</h2>
<p>A typical Sunday night comes before a workday for many guests. This one comes before a federal holiday, and it is also Valentine's night. Couples planning a Valentine's trip and travelers taking the long weekend are looking at the same dates, so I expect more traffic than usual for that Sunday.</p>
<p>That is an expectation based on the calendar, not a booking forecast. How much busier it gets will vary by market and by rental.</p>

<h2>How it compares with 2026</h2>
<p>Valentine's Day fell in Presidents' Day weekend in 2026 too, but on the Saturday. In 2027 it moves to the Sunday. That means February 14, 2026 shows what a Valentine's Saturday did, while February 14, 2027 is a Valentine's Sunday with a holiday the next day.</p>

<h2>How PriceLabs treats dates like these</h2>
<p>PriceLabs says its default recommendations already factor in day-of-week trends. It also says its algorithm watches booking patterns and occupancy trends in your area, and raises prices automatically when demand for specific dates jumps unexpectedly.</p>
<p>Day of Week Pricing Adjustments work differently. They are premiums or discounts an owner sets for specific days of the week, and PriceLabs applies them on top of its recommendations. A Sunday discount is written for Sundays in general, and February 14 is not a typical Sunday.</p>
<p>Minimum stays are a separate setting. PriceLabs describes the default minimum stay as the one that applies to all dates unless another minimum stay rule makes an exception.</p>

<h2>The short version</h2>
<p>In 2027, Valentine's Day and Presidents' Day weekend overlap, with Valentine's Day on the Sunday and the holiday on the Monday. That gives Sunday, February 14 two reasons to draw more guests than a normal Sunday.</p>
<p class="note">Sources: 5 U.S.C. 6103, legal public holidays; PriceLabs Help Center articles &ldquo;How PriceLabs Handles Event Pricing?&rdquo;, &ldquo;Setting pricing customizations in PriceLabs&rdquo; and &ldquo;Setting minimum night requirements in PriceLabs&rdquo;. The traffic expectation is my own view, not a market figure.</p>
{AUDIT_BOX}
</div></article>'''
ARTICLES.insert(0, (slug, title, desc, "Holidays &middot; PriceLabs", body))

# Date each article was last changed (Article schema and sitemap). Default: first launch.
DATES = {"galveston-vacation-house-earnings": "2026-12-14",
         "valentines-weekend-2027-pricing": "2026-12-21"}
LATEST = max(DATES.values())

urls = []
for slug, title, desc, eyebrow, body in ARTICLES:
    urls.append(page(slug, title, desc, body, article=DATES.get(slug, "2026-12-08")))

cards = "".join(f'<a class="card" href="/{s}/"><p class="eyebrow">{e}</p><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p></a>'
                for s, t, d, e, _ in ARTICLES)
index_body = f'''<section class="hero"><div class="wrap">
<p class="eyebrow">Articles</p>
<h1>Pricing notes for short-term rental owners</h1>
<p class="lede">Plain answers on nightly rates, fees and pricing tools, with real market numbers from Broken Bow and Galveston.</p>
</div></section>
<div class="wrap"><div class="cards">{cards}</div>{AUDIT_BOX}</div>'''
urls.insert(0, page("", "Pricing notes for short-term rental owners | Yieldwright Articles",
                    "Plain answers on nightly rates, fees and pricing tools for short-term rental owners, with real market numbers from Broken Bow and Galveston.",
                    index_body))

with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        s = u[len(SITE) + 1:].strip("/")
        mod = LATEST if s == "" else DATES.get(s, "2026-12-08")
        f.write(f"  <url><loc>{u}</loc><lastmod>{mod}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("articles.yieldwright.com\n")
with open(os.path.join(OUT, "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0E2A47"/>'
            '<text x="32" y="45" font-family="Georgia,serif" font-size="40" fill="#C9A24A" text-anchor="middle">Y</text></svg>')
open(os.path.join(OUT, ".nojekyll"), "w").close()
print("\n".join(urls))
