# -*- coding: utf-8 -*-
"""locations, the five cities, the blog index and every post.

Only this group edits this file and css/local-blog.css. See README.md for the pieces.

A POST is one file, blog_posts/<slug>.md. Write it, then:  python -B scripts/site/build.py local-blog
It becomes blog/<slug>.html and a line on the blog page. The first lines, between two ---, are:

    title, slug, description, date      needed (date: 2026-07-02, the day it was published; it never changes)
    title_tag                           a shorter title for Google; " | Northern Peak Systems" is added
    modified                            the day the words last changed
    category, keyword                   only in the hidden data
    topic                               the small word above the headline ("Missed calls"); without it: Guide
    image                               a picture in img/ without .webp ("site/trade-roofing"); without it: no picture
    read_time                           minutes
    feature: true                       the large one at the top of the blog page (without it: the newest)
    cta_title, cta_lead, cta_small      the last section's headline, its first line, and a small line
    draft: true                         not published, whatever else it says

The text: ## and ### headings, paragraphs, **bold**, *italic*, [links](../features/website.html), lists, > quotes.
Links are written from the blog folder, as always. Questions go under "## Frequently asked questions", each as "### ...".
"""
import html
import re

import kit as K

F, E = K.F, K.E
BY = f"{F.BRAND} (NPS)"
OUR_NUMBERS = f'<span class="loc-one">NPS Essentials {F.MONTHLY_LINE} ·</span> <span class="loc-one">NPS Solo {F.SOLO_MONTHLY_LINE}</span>'


def build():
    hub()
    for c in CITIES:
        city(c)
    posts = [p for p in map(read_post, sorted((K.ROOT / "blog_posts").glob("*.md"))) if p.get("draft", "").lower() != "true"]
    posts.sort(key=lambda p: p["date"], reverse=True)
    for n, p in enumerate(posts):
        write_post(p, (posts[n + 1:] + posts[:n])[:3])
    blog_index(posts)


# ================================================================ the places

def _census(code: str) -> str:
    return ("https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/details/page.cfm?Lang=E&amp;DGUIDlist="
            f"{code}&amp;GENDERlist=1&amp;STATISTIClist=1&amp;HEADERlist=0")


# Every figure below is from the source beside it (checked 2026-10-21). No number goes in without one.
# "numbers": (figure, what it is, sources). "cards" and "faq": (heading, words, sources). "src": key: (name, address).
CITIES = [
    {
        "slug": "edmonton", "name": "Edmonton",
        "intro": "Edmonton is home: we're based here. It's a city with a lot of older houses, and its weather sends homeowners to the phone in waves. A new caller you can't pick up for gets a text from you, and with NPS Solo you can price the job and send the invoice from the driveway.",
        "photo": "hvac", "pos": "46% 50%", "close": "trade-roofing", "trade": "electrical", "tone": "dark",
        "pic": lambda: K.shot("locations-urgent", "A missed call in the app. Needs: our basement is flooding. Where: 42 Birch Ave, Sherwood Park. Urgent: yes, call them now. Buttons: Call back, Text back", "loc-shot"),
        "h": "Floods, deep freezes and a building boom. <em>The phone rings through all of it.</em>",
        "lede": "Edmonton is a big, growing city with a lot of older houses, and its weather sends homeowners to the phone in waves. Here's what that looks like for the trades who work here.",
        "numbers": [
            ("1,010,899", "people in Edmonton at the 2021 Census, up 8.3% from 2016", ["census"]),
            ("40.5%", "of occupied homes were built in 1980 or earlier", ["census"]),  # 160,615 of 396,400, our sum
            ("15,902", "housing starts in the city in 2025, up from 13,484 in 2024", ["cmhc"]),
        ],
        "cards": [
            ("Storm season fills basements", "Record rain in June and July 2026 overwhelmed Edmonton's sewers again and again. The Insurance Bureau of Canada put the May 31–June 2 flooding alone at more than $80 million in insured losses in the Edmonton area. When basements flood, homeowners start calling plumbers. A new caller who writes \"flood\" reaches you marked urgent.", ["ibc26"]),
            ("Deep freezes mean after-hours calls", "In January 2024, Edmonton spent four straight days between -40 and -45°C. The Insurance Bureau of Canada says that cold snap caused more than $180 million in insured damage across Western Canada, much of it from frozen and burst pipes. No-heat and burst-pipe calls don't wait for business hours. A new caller gets your text at any hour, and what they write reaches you marked urgent. It isn't a live answer, so they're waiting on you.", ["freeze"]),
        ],
        "areas": "the mature neighbourhoods around downtown, newer districts like West Henday, Ellerslie and Horse Hill, and the rest of the capital region",
        "faq": [
            ("Do contractors need a City of Edmonton business licence?", "For gas work, yes: the City's gas permit page says contractors must be licensed with the City of Edmonton. Businesses based outside Edmonton apply for an out-of-town (non-resident) business licence, which carries an extra fee. Check the City's business licence page for the rules for your trade.", ["gas", "bizlic"]),
            ("Can my website explain EPCOR's backwater valve subsidy?", "Yes. If you install backwater valves or do other rebate-eligible work, we can add a page that explains the program in plain language, links to EPCOR's official details, and makes it easy to reach you. We make reasonable changes you ask for while you're subscribed, so we can update it when the program changes.", ["epcor"]),
        ],
        "shared": ("emergency", "everyone_text"),
        "src": {
            "census": ("Statistics Canada, 2021 Census Profile: Edmonton", _census("2021A00054811061")),
            "cmhc": ("CMHC Housing Market Information Portal", "https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/Table?TableId=1.1.1.9&amp;GeographyId=0340&amp;GeographyTypeId=3&amp;DisplayAs=Table&amp;GeograghyName=Edmonton"),
            "ibc26": ("Insurance Bureau of Canada, Sep 22, 2026", "https://www.ibc.ca/news-insights/news/summer-storms-across-alberta-saskatchewan-and-manitoba-cause-more-than-1-8-billion-in-insured-losses"),
            "freeze": ("Insurance Bureau of Canada, Mar 11, 2024", "https://www.ibc.ca/news-insights/news/western-canada-deep-freeze-causes-over-180-million-in-insured-damage"),
            "epcor": ("EPCOR, Backwater Valve Subsidy", "https://www.epcor.com/ca/en/ab/edmonton/safety/home/flood-prevention-at-home/backwater-valve-subsidy.html"),
            "gas": ("City of Edmonton, Gas Permits", "https://www.edmonton.ca/residential_neighbourhoods/gas-permit"),
            "bizlic": ("City of Edmonton, Business Licences", "https://www.edmonton.ca/business_economy/licences_permits/apply-for-a-business-licence"),
        },
    },
    {
        "slug": "st-albert", "name": "St. Albert",
        "intro": "St. Albert is a city of homeowners, in a lot of houses built in the 1960s and '70s. Older houses keep plumbers busy, and the next one calls while you're still in the last one. A new caller gets a text from your business, you keep working, and NPS Solo adds the estimate, the visit and the invoice.",
        "photo": "electrician", "pos": "50% 62%", "close": "hvac", "trade": "plumbing", "tone": "gold",
        "pic": lambda: K.phone("app-ess-call", "A missed call on the phone: a new caller wants to add a bathroom in the basement, at 6 Regency Dr, Sherwood Park, with buttons to call or text back"),
        "h": "Owner-occupied homes, older houses, <em>and a licence for every contractor.</em>",
        "lede": "St. Albert is a city of owner-occupied houses, a lot of them built in the 1960s and '70s, and it has its own rules for contractors coming in from Edmonton.",
        "numbers": [
            ("68,232", "people in St. Albert at the 2021 Census, up 4.0% from 2016", ["census"]),
            ("82.9%", "of households own their home", ["census"]),  # 21,505 of 25,935, our sum
            ("8,345", "homes built from 1961 to 1980, the city's biggest building period", ["census"]),
        ],
        "cards": [
            ("Your Edmonton licence doesn't count here", "Anyone doing business in St. Albert needs a City of St. Albert business licence, including businesses based elsewhere, and a licence from another municipality doesn't count. The out-of-town licence is $683 if issued by April 30, against $150 for a business located in the city, and the fee drops later in the year.", ["fees", "apply"]),
            ("June 2026: sewers at capacity", "On June 21, 2026, heavy rain pushed St. Albert's wastewater system to capacity. With local flooding and sewer backups reported, the City sent an Alberta Emergency Alert asking every resident to stop non-essential water use until the next afternoon. On a day like that, a text back while you're on the job gives the homeowner a reason to wait for you.", ["aea", "ban"]),
        ],
        "areas": "Mission, Braeside along the Sturgeon River, Akinsdale, Erin Ridge, Jensen Lakes, downtown, and the Sturgeon County edge",
        "faq": [
            ("Do I need a St. Albert business licence if I'm based in Edmonton?", "Yes. The City of St. Albert says anyone doing business in St. Albert needs a City business licence, including businesses based elsewhere, and a licence from another municipality doesn't count. The out-of-town licence is $683 if issued by April 30, dropping to $512.25 from May 1 and $341.50 from September 1.", ["fees", "apply"]),
        ],
        "shared": ("keep_number", "who_answers", "which_plan"),
        "src": {
            "census": ("Statistics Canada, 2021 Census Profile: St. Albert", _census("2021A00054811062")),
            "aea": ("Alberta Emergency Alert, Jun 21, 2026", "https://www.alberta.ca/aea/cap/2026/06/21/2026-06-21T13_56_15-06_00=CityofSt.Albert=EE0F1336-A979-4E49-AA2D-755F589CA1B8.htm"),
            "ban": ("City of St. Albert, water use ban lifted", "https://stalbert.ca/cosa/news/releases/residents-must-cease-non-essential-water-use-immediately/"),
            "fees": ("City of St. Albert, Licence Types &amp; Fees", "https://stalbert.ca/dev/business/stalbert/licensing/types-and-fees/"),
            "apply": ("City of St. Albert, Apply for a Business Licence", "https://stalbert.ca/dev/business/stalbert/licensing/apply/"),
        },
    },
    {
        "slug": "sherwood-park", "name": "Sherwood Park",
        "intro": "Sherwood Park work runs from homes in town to acreages out in Strathcona County and the industrial areas. The phone rings while you're driving between them. Quotes get followed up without you, and with NPS Solo your customer is told before you make the drive.",
        "photo": "", "pos": "", "close": "electrician", "trade": "hvac", "tone": "dark",
        "pic": lambda: K.shot("app-on-my-way", "On my way, with 20 min picked, and the text that goes out: Hi Ivy, Mike from Copperlark Plumbing is on the way, about 20 minutes out. See you shortly.", "loc-shot"),
        "h": "No business licence, a lot of older houses, <em>and a county that keeps growing.</em>",
        "lede": "Sherwood Park isn't a town or a city: it's the urban part of Strathcona County, and the Province treats it as equivalent to a city. It started as a planned hamlet in the 1950s, and it's still growing.",
        "numbers": [
            ("103,829", "residents in Strathcona County at its 2024 census, 75,575 of them in Sherwood Park's urban area", ["census24"]),
            ("86.8%", "of county households own their home (2021 Census)", ["census"]),  # 32,215 of 37,130, our sum
            ("1 in 3", "county homes were built in 1980 or earlier (2021 Census)", ["census"]),  # 12,165 of 37,130, our sum
        ],
        "cards": [
            ("No business licence needed", "Strathcona County doesn't require business licences and has no extra municipal registration for businesses, unlike neighbouring Edmonton and St. Albert. Running a business from home does need a development permit, and trade permits go through the County's ePermits system.", ["bizlic"]),
            ("Like-for-like swaps need no permit", "Replacing a furnace or water heater with a similar unit that doesn't change the venting or piping needs no permit in Strathcona County; a replacement that does change them needs a $90 gas permit under the 2026 fee schedule. Decks more than two feet above grade need a building permit, and basement development needs a building permit plus an electrical permit for new wiring.", ["fees", "deck", "basement"]),
        ],
        "areas": "Summerwood, Emerald Hills, Salisbury Village, Cambrian Crossing, Lakeland Ridge, Heritage Hills, Glen Allan and Sherwood Heights, plus rural hamlets like Ardrossan, Josephburg and South Cooking Lake",
        "faq": [
            ("Do I need a business licence to work in Sherwood Park?", "No. Strathcona County says it doesn't require business licences and has no additional registration requirements for businesses. Federal and provincial rules still apply, a home-based business needs a development permit, and trade permits (electrical, plumbing, gas) go through the County's ePermits system.", ["bizlic"]),
            ("Is Sherwood Park a city?", "Not officially. Sherwood Park is the urban part of Strathcona County, which became a specialized municipality in 1996. The Province treats Sherwood Park and the Urban Service Area around it as equivalent to a city for programs and grants.", ["status"]),
        ],
        "shared": ("quoting_software", "employees"),
        "src": {
            "census": ("Statistics Canada, 2021 Census Profile: Strathcona County", _census("2021A00054811052")),
            "census24": ("Strathcona County, 2024 municipal census", "https://www.strathcona.ca/council-county/news/news/2024/9/17/census-24-3"),
            "status": ("Strathcona County, A specialized municipality", "https://strathcona.ca/local-government/about-strathcona-county/specialized-municipality-status/"),
            "bizlic": ("Strathcona County, Permits, licenses and registration", "https://www.strathcona.ca/business-and-development/business/supports/start-your-business/permits-licenses-and-registration/"),
            "fees": ("Strathcona County, 2026 Fees, Rates and Charges Bylaw", "https://storagecdn.strathcona.ca/files/files/mco-bylaw-43-2025-2026-fees-rates-and-charges.pdf"),
            "deck": ("Strathcona County, Building an uncovered deck", "https://www.strathcona.ca/your-property-utilities/residential-permits/residential-improvement/building-an-uncovered-deck/"),
            "basement": ("Strathcona County, Basement development", "https://www.strathcona.ca/your-property-utilities/residential-permits/residential-improvement/basement-development/"),
        },
    },
    {
        "slug": "spruce-grove", "name": "Spruce Grove",
        "intro": "Spruce Grove, Stony Plain and Parkland County are a lot of driving, and a lot of new houses. You can't write to people from behind the wheel. A new caller hears from your business anyway, and with NPS Solo the last customer has the invoice before you pull out.",
        "photo": "trade-concrete", "pos": "", "close": "hero-van-m", "trade": "plumbing", "tone": "gold",
        "pic": lambda: K.phone("app-send-invoice", "Mike's invoice INV-0023 for Ivy Chen on his phone, $3,410.00 of $4,410.00 left to pay, with a Send invoice button"),
        "h": "One licence for two towns, <em>and a city still building fast.</em>",
        "lede": "Spruce Grove sits about 11 kilometres west of Edmonton, next to Stony Plain and rural Parkland County. Its homes are young, its permit counts keep climbing, and 2026 brought historic rainfall.",
        "numbers": [
            ("38,985", "residents at Spruce Grove's 2023 census, after ten years of 3.41% average yearly growth", ["mcensus"]),
            ("783", "new homes in building permits from January to September 2026", ["permits"]),
            ("4,517", "electrical, plumbing and gas permits issued January to September 2026", ["permits"]),
        ],
        "cards": [
            ("One licence, two communities", "Spruce Grove requires a business licence from everyone providing goods or services in the city, contractors and sub-contractors included, and contractors need one to apply for trade permits. Under the Intermunicipal Business Licence Arrangement, Spruce Grove and Stony Plain businesses can get the other community's licence at no charge, and Parkland County businesses can get a $150 flat-rate intermunicipal licence.", ["bizlic", "apply"]),
            ("Stony Plain and Parkland County", "Stony Plain also licenses every business working in town; for businesses based outside Stony Plain, Spruce Grove and Parkland County, the licence is $440 a year. Parkland County doesn't require a business licence at all, and about 89% of its homes are single-detached houses spread over 2,375 square kilometres.", ["stony", "parkland", "parkland_census"]),
        ],
        "areas": "Spruce Grove, Stony Plain, rural Parkland County, and the Acheson area along Highway 16",
        "faq": [
            ("Does my Spruce Grove business licence cover Stony Plain?", "It can. Under the Intermunicipal Business Licence Arrangement, eligible Spruce Grove and Stony Plain businesses can get the other community's licence at no charge, and Parkland County businesses can get a reduced $150 flat-rate intermunicipal licence. Contractors applying for trade permits in Spruce Grove need a valid Spruce Grove licence.", ["apply", "stony", "bizlic"]),
        ],
        "shared": ("new_number", "invoice_tax", "solo_setup"),
        "src": {
            "mcensus": ("City of Spruce Grove, Census", "https://www.sprucegrove.org/government/census/"),
            "permits": ("City of Spruce Grove, Safety Codes Permits Summary, Sep 2026", "https://www.sprucegrove.org/media/10065/safety-codes-permits-summary-september-2026.pdf"),
            "bizlic": ("City of Spruce Grove, Business Licensing", "https://www.sprucegrove.org/business/business-licensing"),
            "apply": ("City of Spruce Grove, Apply for a Business Licence", "https://sprucegrove.org/business/business-licensing/apply-for-a-business-licence"),
            "stony": ("Town of Stony Plain, Business Licences", "https://www.stonyplain.com/work/business-licences/"),
            "parkland": ("Parkland County, Business Development Process", "https://www.parklandcounty.com/en/business-and-development/business-development-process.aspx"),
            "parkland_census": ("Statistics Canada, 2021 Census Profile: Parkland County", _census("2021A00054811034")),
        },
    },
    {
        "slug": "leduc", "name": "Leduc",
        "intro": "Leduc trades work a busy stretch south of Edmonton: the airport, Nisku and nearby Beaumont. 2025 was the city's biggest building year yet. When everybody calls at once, new callers get a text back, and with NPS Solo you can see which finished jobs still have to be billed.",
        "photo": "trade-roofing", "pos": "", "close": "trade-landscaping", "trade": "electrical", "tone": "dark",
        "pic": lambda: K.phone("locations-owed", "The Invoices screen: $6,602.00 owed, $844.20 of it late, and a list of who owes you, oldest first"),
        "h": "A record building year <em>next door to the airport.</em>",
        "lede": "Leduc sits next door to Edmonton International Airport along Highway 2, about 15 minutes south of Edmonton, and 2025 was its biggest building year yet.",
        "numbers": [
            ("1,017", "new homes in 2025's building permits, a record year", ["amr"]),
            ("+13.7%", "population growth from 2016 to 2021, to 34,094 people", ["census"]),
            ("49%", "of Leduc's homes were built in 2006 or later (2021 Census)", ["census"]),
        ],
        "cards": [
            ("New neighbourhoods, new homeowners", "The City's 2025 Annual Monitoring Report counts 1,331 building permits worth $331 million, and 88% of the year's new homes went into Woodbend, West Creek Estates, Black Stone, Meadowview Park and Southfork. Four more neighbourhoods opened: Fraser, Grayson Estates, Anderson and Leduc Landing.", ["amr"]),
            ("Beaumont is growing even faster", "Next door, Beaumont went from 17,457 people in 2016 to 20,888 in 2021, and the Government of Alberta estimates 26,305 for 2025, up 6.32% in a single year.", ["beaumont_census", "beaumont"]),
        ],
        "areas": "downtown Leduc, Woodbend, West Creek Estates, Black Stone, Meadowview Park and Southfork, plus Beaumont, Nisku and the airport corridor",
        "faq": [
            ("Do I need a Leduc business licence if I'm based in Edmonton?", "Yes. The City of Leduc says every business operating in Leduc needs a City business licence. A one-year non-resident licence costs $390, or $195 if you apply after October 1.", ["bizlic"]),
        ],
        "shared": ("everyone_text", "cards", "move_plan"),
        "src": {
            "census": ("Statistics Canada, 2021 Census Profile: Leduc", _census("2021A00054811016")),
            "amr": ("City of Leduc, 2025 Annual Monitoring Report", "https://www.leduc.ca/wp-content/uploads/2026/05/Leduc-2025-Annual-Monitoring-Report.pdf"),
            "beaumont_census": ("Statistics Canada, 2021 Census Profile: Beaumont", _census("2021A00054811013")),
            "beaumont": ("Government of Alberta, Regional Dashboard: Beaumont", "https://regionaldashboard.alberta.ca/region/beaumont/population/"),
            "bizlic": ("City of Leduc, Business Licences", "https://leduc.ca/business-licences-permits"),
        },
    },
]

# Three more, on the areas page only. Old addresses such as /locations/red-deer lead to these ids (netlify.toml).
TOWNS = [
    ("red-deer", "Red Deer", "About 1.5 hours south of Edmonton",
     "Red Deer trades drive a long way, from Olds to Lacombe. New callers you miss on the road get a text back, and your quotes get followed up. With NPS Solo the invoice is sent before you drive home. We do it all online: a free 15-minute demo over Google Meet, then a short list. Nobody has to drive Highway 2.",
     [("100,844", "people in Red Deer at the 2021 Census; the province estimates 115,409 for 2025", ["census", "dash"]),
      ("34%", "of Red Deer's homes were built in 1980 or earlier", ["census"])],
     {"census": ("Statistics Canada, 2021 Census Profile: Red Deer", _census("2021A00054808011")),
      "dash": ("Government of Alberta, Regional Dashboard: Red Deer", "https://regionaldashboard.alberta.ca/region/red-deer/population/")}),
    ("fort-saskatchewan", "Fort Saskatchewan", "About 25 km northeast of Edmonton",
     "Fort Saskatchewan sits on the south bank of the North Saskatchewan River, about 25 km northeast of Edmonton, in the heart of Alberta's Industrial Heartland. For the trades who work there, new callers you miss get a text back, quotes get followed up, and a website comes with both plans.",
     [("30,575", "people in Fort Saskatchewan in 2025 by the Province's estimate, up 11.0% in five years", ["dash"]),
      ("$306M", "in building permits issued in 2025, up 44% from 2024", ["permits"])],
     {"dash": ("Government of Alberta, Regional Dashboard: Fort Saskatchewan", "https://regionaldashboard.alberta.ca/region/fort-saskatchewan/population/"),
      "permits": ("Government of Alberta, Regional Dashboard: Value of Building Permits", "https://regionaldashboard.alberta.ca/region/fort-saskatchewan/value-of-building-permits/")}),
    ("beaumont", "Beaumont", "Just south of Edmonton",
     "Beaumont sits just minutes south of Edmonton, close to the QE2 Highway and Edmonton International Airport, and the City calls it the third-fastest-growing city in Alberta. For the trades who work there, new callers you miss get a text back, quotes get followed up, and a website comes with both plans.",
     [("26,305", "people in Beaumont in 2025 by the Province's estimate, up 6.32% in one year", ["dash"]),
      ("587", "housing starts in 2025, up from 168 in 2020", ["profile"])],
     {"dash": ("Government of Alberta, Regional Dashboard: Beaumont", "https://regionaldashboard.alberta.ca/region/beaumont/population/"),
      "profile": ("City of Beaumont, Community Economic Profile", "https://www.beaumont.ab.ca/business-economy/economic-development/community-profile/")}),
]


def sources(src: dict, keys, tag: str = "p") -> str:
    links = " · ".join(f'<a href="{src[k][1]}">{src[k][0]}</a>' for k in keys)
    return f'<{tag} class="loc-src">{"Sources" if len(keys) > 1 else "Source"}: {links}</{tag}>'


def numbers(L, src: dict, cls: str = "loc-nums") -> str:
    """Big figures, each with what it is and where it comes from."""
    return f'<ul class="{cls}">' + "".join(f"<li><b>{n}</b><p>{K.esc(w)}</p>{sources(src, s)}</li>" for n, w, s in L) + "</ul>"


# The missed call beside each trade's photo: what the new caller writes. The owner in every example is Mike (site_facts).
CALLS = {"plumbing": "No hot water since this morning. Not an emergency, but can someone come today?",
         "hvac": "Furnace quit overnight and the house is at 12 degrees. Can someone come today?",
         "electrical": "Half the kitchen outlets are dead since last night. Not an emergency, but can someone come today?"}


def city_picture(c: dict) -> dict:
    """The top's picture: a trade photo is a card behind the phone, a large photo fills the right half, "" is none."""
    if c["photo"].startswith("trade-"):
        return {"pic": K.pair("site/" + c["photo"], c["pic"](), "100% 50%")}
    return {"pic": c["pic"](), **({"photo": "site/" + c["photo"], "pos": c["pos"]} if c["photo"] else {})}


def city(c: dict) -> None:
    name, page = c["name"], f'locations/{c["slug"]}'
    head = name.replace(". ", ".&nbsp;")  # "St. Albert" stays on one line in a headline
    top = K.page_top(
        f"<span class='nb'>Missed-call</span> <span class='nb'>text-back,</span> invoices and websites <em>for {head} trades.</em>", K.esc(c["intro"]),
        kind=f"{name}, Alberta · Now taking new customers", acts=K.trial(f'{c["slug"]}-top') + K.demo(f'{c["slug"]}-top'),
        small=F.TRIAL_SMALL, fine=f"<b>{OUR_NUMBERS}</b><br>Two plans from {BY}", **city_picture(c), label=E["label"])
    top = top.replace('<section class="sub', '<section id="top" class="loc-top sub', 1)

    who, asks = E["owner"], CALLS[c["trade"]]
    calls = f'''<section class="sec" aria-labelledby="h-calls"><div class="wrap">
<div class="split"><div class="split-txt"><h2 id="h-calls">Miss a call in {head}? <em>New callers get a text back.</em></h2><p class="lede">When you can't pick up, a new caller gets a text from your business asking what they need, and their answer comes to your phone. You get a local business number that rings the cell you already carry, and you keep the number you have.</p>{K.link("How missed-call text-back works", "features/missed-call-text-back.html")}</div>
<div class="split-pic">{K.photo("site/trade-" + c["trade"], over=K.bubbles([("me", f"Hey, it's {who} with {E[c['trade']]}. Sorry I missed your call. What can I help you with? Reply STOP to opt out."), ("them", asks)], E["label"]))}</div></div>
<div class="loc-do"><div>{K.IN}<ul class="names">
<li><h3>You hear about every call you miss.</h3><p>Voicemails, texts and hidden numbers too.</p></li>
<li><h3><a href="features/lead-follow-up.html">Quote follow-ups</a></h3><p>Up to three texts in your name over 10 days, and they stop when your customer answers.</p></li>
<li><h3><a href="features/website.html">Managed website</a></h3><p>We build it and look after it.</p></li></ul></div>
<div class="loc-solo">{K.SOLO}<h3>Estimates, visits and invoices</h3><p>Your customer says yes to the price on their phone, gets a reminder before you come, and gets the invoice before you start the truck.</p>{K.link("Explore NPS Solo", "solo.html")}<figure>{K.shot("est-approve", f"The button on the customer's phone that says Approve version 1, {F.cents(E['total'])}")}</figure></div></div>
<p class="small fine">{F.CALLERS_NOTE}</p></div></section>'''

    facts = K.section(c["h"], numbers(c["numbers"], c["src"]), tone=c["tone"], id="local", lede=K.esc(c["lede"]), cls="loc-local")
    cards = "".join(f'<li><h3>{K.esc(a)}</h3><p>{K.esc(b)}</p>{sources(c["src"], s)}</li>' for a, b, s in c["cards"])
    near = K.chips([(f"Trades in {n}", u) for n, u in K.CITIES if n != name] + [("All service areas", "locations.html")])
    work = f'''<section class="sec grey loc-work" aria-label="Working in {name}"><div class="wrap"><ul class="loc-cards">{cards}</ul>
<div class="loc-where"><p><b>Where we work in {name}:</b> {K.esc(c["areas"])}.</p>{near}</div></div></section>'''

    ess, solo = F.PLAN_LINE.split(". ", 1)
    half = lambda p, line, tag: (f'<div class="{tag}"><h3>{p["label"]}</h3><p class="loc-price">{p["monthly_text"]} <small>CAD a month<br>or {p["annual_text"]} CAD a year</small></p>'  # noqa: E731
                                 f'<p>{line}</p>{K.link("Explore " + p["label"].replace("NPS ", ""), p["page"] + ".html")}</div>')
    plans = K.section(
        f"Two plans. {F.BOTH_PRICES_LINE}.",
        f'<div class="loc-two">{half(F.ESSENTIALS, ess + ".", "loc-e")}{half(F.SOLO, solo, "loc-s")}</div>'
        f'<div class="loc-under"><p>Both come with a local business number and a website. No setup fee, no contract.</p>{K.price_note()}{K.place()}'
        f'<p class="loc-go">{K.link(F.COMPARE_LABEL, F.PRICING_URL)}{K.link("How it starts", "how.html")}</p></div>', id="plans")

    local = [(q, K.esc(a), sources(c["src"], s, "span")) for q, a, s in c["faq"]]
    shared = K.qa_items(*c["shared"])
    ask = K.questions([(q, f"{a} {s}", "") for q, a, s in local] + shared, f"Working in {head}: the short answers", tone="grey")
    last = K.close(f"See it on <em>a {head} job.</em>".replace("a Edmonton", "an Edmonton"),
                   "A free 15-minute demo over Google Meet, and we'll tell you which plan fits, or if neither does.", f'{c["slug"]}-close', img=c["close"], more=K.FAQ_LINK)

    K.write(page, f"{name} Websites & Missed-Call Text-Back for Trades | {F.BRAND}",
            f"Websites and missed-call text-back for {name} trades: NPS Essentials, {F.MONTHLY_LINE}. NPS Solo, {F.SOLO_MONTHLY_LINE}, adds estimates, visits and invoices.",
            "\n".join(["", top, calls, facts, work, plans, ask, last, ""]),
            crumbs=[("Where we work", "locations"), (name, page)], faq=[(q, a, "") for q, a, _ in local] + shared,
            ld=[K.service("essentials", page, name=f"NPS Essentials for trades in {name}", service_type=f"Missed-call text-back, quote follow-up, review requests and a website for trades in {name}"),
                K.service("solo", page, name=f"NPS Solo for trades in {name}", service_type=f"All of NPS Essentials, plus online estimates, scheduling and invoicing for trades in {name}")])


# ---------------------------------------------------------------- the areas page

# Where each place lies from Edmonton in km (east, north), worked out from its coordinates, and where its name stands.
MAP = [("Edmonton", "locations/edmonton.html", 0, 0, "home below"), ("St. Albert", "locations/st-albert.html", -8.7, 9.3, "above"),
       ("Sherwood Park", "locations/sherwood-park.html", 13.1, -.6, "above"), ("Spruce Grove", "locations/spruce-grove.html", -26.9, 0, "below start"),
       ("Leduc", "locations/leduc.html", -3.6, -31.9, "left"), ("Beaumont", "#beaumont", 5.2, -21, "right"),
       ("Fort Saskatchewan", "#fort-saskatchewan", 18.6, 18.6, "above")]


def area_map() -> str:
    left, top, wide, high = 34, 28, 68, 76
    pin = "".join(f'<li class="{cls}" style="left:{(x + left) / wide * 100:.1f}%;top:{(top - y) / high * 100:.1f}%"><a href="{u}">{n}</a></li>' for n, u, x, y, cls in MAP)
    rings = "".join(f'<circle cx="{left}" cy="{top}" r="{r}"/>' for r in (11, 22, 33, 44))
    return (f'<div class="loc-map"><svg viewBox="0 0 {wide} {high}" aria-hidden="true">{rings}<path d="M{left - 3.6} {top + 34}V{high - 7}"/></svg><ul>{pin}'
            f'<li class="far"><a href="#red-deer">Red Deer</a><span>about 1.5 hours south</span></li></ul></div>')


def hub() -> None:
    top = K.page_top(
        f"Based in Edmonton. <em>Working with trades in {F.PROVINCE_COUNT}.</em>",
        "We're based in Edmonton, Alberta. Close to home that means Sherwood Park, St. Albert, Spruce Grove, Leduc, Beaumont, Fort Saskatchewan and Red Deer. Everything happens online and by phone.",
        kind=f"Service areas · {BY}", acts=K.trial("areas-top") + K.demo("areas-top"), small=F.TRIAL_SMALL,
        fine=f"<b>{OUR_NUMBERS}</b><br>No setup fee · No contract · No charge today", pic=area_map())
    top = top.replace('<section class="sub', '<section class="loc-hub sub', 1)

    lines = [("edmonton", "Edmonton", "Home base. Floods, deep freezes and a building boom keep the phone ringing.", "site/contractor"),
             ("st-albert", "St. Albert", "Older houses, and a licence for every contractor.", "site/trade-plumbing"),
             ("sherwood-park", "Sherwood Park", "Homes in town, rural county properties and the industrial areas.", "site/trade-hvac"),
             ("spruce-grove", "Spruce Grove", "Spread-out work across Spruce Grove, Stony Plain and Parkland County.", "site/trade-concrete"),
             ("leduc", "Leduc", "The airport, Nisku and the corridor south of Edmonton.", "site/trade-carpentry")]
    cities = K.section("Cities with their own page", '<ul class="loc-cities">' + "".join(
        f'<li class="{s}"><img src="img/{i}.webp" alt="" loading="lazy"><div><h3>{n}</h3><p>{w}</p><a class="link" href="locations/{s}.html">Trades in {n}</a></div></li>' for s, n, w, i in lines) + "</ul>", id="ab")

    towns = K.section("Also in the service area", '<div class="loc-towns">' + "".join(
        f'<article id="{i}"><div><h3>{n}</h3><p class="loc-far">{far}</p></div><p class="loc-say">{K.esc(words)}</p>{numbers(nums, src, "loc-nums small-nums")}</article>'
        for i, n, far, words, nums, src in TOWNS) + "</div>", tone="grey", id="in-the-service-area", lede="Three more cities we work in, without a page of their own")

    trades = K.section("See one of your own jobs, <em>step by step.</em>", "", tone="dark", id="trades", cls="loc-trades",
                       lede="Each step says if it's in both plans or in NPS Solo.") + K.trades_strip()

    base = K.split("Based in Edmonton. Built for Canadian trades.", K.prose(
        F.POSITIONING,
        "You need new callers to hear from you when you can't pick up, and your quotes followed up. With NPS Solo, the invoice goes while you still remember the job. None of that needs a meeting: a free 15-minute demo over Google Meet, and a short list.",
        "It's the same two plans and the same two prices for a roofer in Red Deer, an HVAC company in Sherwood Park or a landscaper in St. Albert.") + K.link("How it starts", "how.html"),
        K.photo("site/trade-landscaping"), id="based")

    q, a, _ = K.qa_items("where")[0]
    last = K.close("Don't see your city?", f'{a}</p><p class="lede">Book a free demo and we\'ll tell you which plan fits, or if neither does.', "areas-close", img="contractor")
    K.write("locations", K.with_name(f"Service Areas: Edmonton-Based, {F.PROVINCE_COUNT.title()}"),
            f"Based in Edmonton. Two plans in {F.PROVINCE_COUNT}: NPS Essentials, {F.MONTHLY_LINE}, and NPS Solo, {F.SOLO['monthly_text']} CAD. Pages for five Edmonton-area cities.",
            "\n".join(["", top, cities, towns, trades, base, last, ""]), crumbs=[("Where we work", "locations")], sells=("essentials", "solo"))


# ================================================================ the blog

OFFER = (f"NPS Essentials, {F.MONTHLY_LINE}, texts new callers back and follows up on your quotes. NPS Solo, {F.SOLO_MONTHLY_LINE}, adds estimates, "
         "scheduling, invoicing and job profit tracking. Book a free demo and we'll tell you which one fits, or if neither does.")
MONTHS = "January February March April May June July August September October November December".split()


def day(iso: str) -> str:
    y, m, d = iso.split("-")
    return f'<time datetime="{iso}">{MONTHS[int(m) - 1]} {int(d)}, {y}</time>'


def _address(u: str) -> str:
    """A link as a post writes it (from the blog folder), written from the site's root for write()."""
    if re.match(r"(?:[a-z][a-z0-9+.-]*:|/|#)", u, re.I):
        return u
    return u[3:] if u.startswith("../") else "blog/" + u


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{_address(m.group(2)).replace(chr(34), "%22")}">{m.group(1)}</a>', text)


BULLET, NUMBER = r"^\s*[-*] ", r"^\s*\d+\. "


def markdown(md: str) -> str:
    """The small part of Markdown the posts use."""
    out, i, lines = [], 0, md.split("\n")

    def rows(pattern):
        nonlocal i
        got = []
        while i < len(lines) and re.match(pattern, lines[i]):
            got.append(f"<li>{inline(re.sub(pattern, '', lines[i]).strip())}</li>")
            i += 1
        return "".join(got)

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif m := re.match(r"(##|###) (.*)", line):
            tag = "h2" if m.group(1) == "##" else "h3"
            out.append(f"<{tag}>{inline(m.group(2).strip())}</{tag}>")
            i += 1
        elif re.match(BULLET, line):
            out.append(f"<ul>{rows(BULLET)}</ul>")
        elif re.match(NUMBER, line):
            out.append(f"<ol>{rows(NUMBER)}</ol>")
        elif line.startswith("> "):
            said = []
            while i < len(lines) and lines[i].startswith("> "):
                said.append(lines[i][2:].strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(said))}</p></blockquote>")
        else:
            said = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(rf"^(?:#|> )|{BULLET}|{NUMBER}", lines[i]):
                said.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(said))}</p>")
    return "\n".join(out)


def read_post(path) -> dict:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise ValueError(f"{path.name}: it has to begin with the lines between two ---")
    p = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in m.group(1).split("\n") if ":" in ln)}
    if missing := [k for k in ("title", "slug", "description", "date") if not p.get(k)]:
        raise ValueError(f"{path.name}: {', '.join(missing)} missing at the top")
    if p["slug"] != path.stem:
        raise ValueError(f"{path.name}: the slug is {p['slug']}. The file and the address have the same name")
    body, _, asked = re.sub(r"\n##\s+Frequently asked questions\s*\n", "\n\0", "\n" + m.group(2), count=1, flags=re.I).partition("\0")
    p["body"] = markdown(body.strip())
    # an answer sits inside one <p> on the page: more paragraphs or a list close it and open the next
    p["faq"] = [(inline(q.strip()), re.sub(r"^<p>|</p>$", "", markdown(a.strip()).replace("</p>\n<p>", "</p> <p>")), "")
                for q, a in re.findall(r"###\s+(.+?)\n(.*?)(?=\n###\s+|\Z)", asked, re.S)]
    p["modified"] = p.get("modified") or p["date"]
    p["topic"] = p.get("topic") or "Guide"
    if p.get("image") and not (K.ROOT / f"img/{p['image']}.webp").is_file():
        raise ValueError(f"{path.name}: there is no picture img/{p['image']}.webp")
    return p


def _picture(p: dict, lazy: bool = True) -> str:
    return f'<img src="img/{p["image"]}.webp" alt=""{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>' if p.get("image") else ""


def _reading(p: dict) -> str:
    return f'{p["read_time"]} min read' if p.get("read_time") else ""


def write_post(p: dict, others: list) -> None:
    page = f'blog/{p["slug"]}'
    url, org = K.SITE + page, K.SITE + "#org"
    meta = [f'Published {day(p["date"])}'] + ([f'Updated {day(p["modified"])}'] if p["modified"] != p["date"] else []) + [x for x in (_reading(p), "By " + BY) if x]
    side = (f'<div class="blog-side"><p><b>NPS Essentials</b><br>{F.MONTHLY_LINE}</p><p><b>NPS Solo</b><br>{F.SOLO_MONTHLY_LINE}</p>'
            f'{K.link(F.COMPARE_LABEL, F.PRICING_URL)}{K.demo(p["slug"] + "-side", always=True)}</div>')
    text = K.article(K.esc(p["title"]), p["body"], kind=K.esc(p["topic"]), meta=meta, side=side)
    if p.get("image"):
        text = text.replace("</div></div></section>", f'</div>{_picture(p, lazy=False)}</div></section>', 1).replace("sub art-top", "sub art-top blog-top", 1)
    if p["faq"]:
        text = text.replace("</ol></details>", '<li><a href="#faq">Frequently asked questions</a></li></ol></details>', 1)
    ask = K.questions(p["faq"], "Frequently asked questions", tone="grey") if p["faq"] else ""
    more = K.section("More guides", K.cards([(o.get("image", ""), K.esc(o["title"]), _reading(o), f'blog/{o["slug"]}.html', "Read it") for o in others], "blog-more"), id="more") if others else ""
    last = K.close(p.get("cta_title") or "See it on <em>a job like yours</em>",
                   (f'{K.esc(p["cta_lead"])}</p><p class="blog-offer">' if p.get("cta_lead") else "") + OFFER, p["slug"] + "-close", img="hvac" if p.get("image") != "site/hvac" else "electrician",
                   more=(f'<p class="small">{K.esc(p["cta_small"])}</p>' if p.get("cta_small") else "") + K.link("All guides", "blog/"))
    post = {"@type": "BlogPosting", "@id": url + "#post", "headline": p["title"], "description": p["description"], "url": url,
            "datePublished": p["date"], "dateModified": p["modified"], "author": {"@type": "Organization", "name": F.BRAND, "url": K.SITE},
            "publisher": {"@type": "Organization", "@id": org, "name": F.BRAND, "logo": {"@type": "ImageObject", "url": K.SITE + "favicon.png"}},
            "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "image": {"@type": "ImageObject", "url": K.SITE + "img/og-image.jpg", "width": 1200, "height": 630},
            "articleSection": p.get("category", "Articles"), "keywords": p.get("keyword", ""), "inLanguage": "en-CA"}
    main = "\n".join(["", text, ask, more, last, ""]).replace("<p></p>", "")
    K.write(page, f'{p.get("title_tag") or p["title"]} | {F.BRAND}', p["description"], main, ld=[post], faq=p["faq"], kind="article",
            crumbs=[("Guides", "blog/"), (p["title"], page)])


def blog_index(posts: list) -> None:
    desc = "Plain guides for owners who still do the work: missed calls, quotes that go quiet, Google Maps and websites."
    top = K.page_top("Short reads, <em>for the lunch break.</em>", "Missed calls, quotes that go quiet, Google Maps and websites. Written for the owner who still does the work.",
                     kind=f"Guides · {BY}", photo="site/contractor", pos="60% 50%").replace('<section class="sub', '<section class="blog-head sub', 1)

    def info(p):
        return " · ".join(x for x in (day(p["date"]), _reading(p)) if x)

    first = next((p for p in posts if p.get("feature", "").lower() == "true"), posts[0])
    big = (f'<article class="blog-first">{_picture(first, lazy=False)}<div><p class="blog-topic">{K.esc(first["topic"])}</p><h2><a href="blog/{first["slug"]}.html">{K.esc(first["title"])}</a></h2>'
           f'<p>{K.esc(first["description"])}</p><p class="small">{info(first)}</p></div></article>')
    rows = "".join(f'<li>{_picture(p)}<div><p class="blog-topic">{K.esc(p["topic"])}</p><h2><a href="blog/{p["slug"]}.html">{K.esc(p["title"])}</a></h2>'
                   f'<p>{K.esc(p["description"])}</p><p class="small">{info(p)}</p></div></li>' for p in posts if p is not first)
    listed = f'<section class="sec grey" aria-label="Guides"><div class="wrap">{big}<ul class="blog-list">{rows}</ul></div></section>'
    also = K.section("Plain answers, no sales talk.", '<ul class="names blog-also">' + "".join(
        f'<li><h3><a href="{u}">{n}</a></h3><p>{w}</p></li>' for n, w, u in K.GUIDES_MENU if u != "blog/") + "</ul>", id="also")
    last = K.close("Off your lunch break? <em>See it on a job like yours.</em>", OFFER, "guides-close", img="electrician")
    blog = {"@type": "Blog", "@id": K.SITE + "blog/#blog", "url": K.SITE + "blog/", "name": f"{F.BRAND} Blog", "description": desc,
            "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f'{K.SITE}blog/{p["slug"]}', "datePublished": p["date"]} for p in posts]}
    K.write("blog/index", K.with_name("Guides for Trades: Calls, Quotes and Websites"), desc, "\n".join(["", top, listed, also, last, ""]), ld=[blog], crumbs=[("Guides", "blog/")])
