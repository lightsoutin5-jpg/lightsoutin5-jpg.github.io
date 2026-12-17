#!/usr/bin/env python3
"""Build the guide pages from the video cards on index.html.

  python3 build.py

index.html is the source of truth for videos: each <article> card has an <h3> title and either a
"Watch on YouTube" link (live) or COMING SOON. The VideoObject data for live videos comes from
index.html's JSON-LD (matched by YouTube URL). Run this after every change to index.html, then commit.
Writes: <guide-slug>/index.html for each guide, sitemap.xml, and the Guides block in llms.txt.
"""
import html, json, os, re, datetime

SITE = "https://lightsoutin5-jpg.github.io/"
YT = "https://www.youtube.com/@LightsOutIn5"
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()

# ---------- read the videos from index.html ----------
videos = []
for a in re.findall(r"<article>(.*?)</article>", src, re.S):
    title = html.unescape(re.search(r"<h3>(.*?)</h3>", a).group(1))
    img = re.search(r'<img src="([^"]+)"', a).group(1)
    alt = re.search(r'alt="([^"]*)"', a).group(1)
    meta = html.unescape(re.search(r'<div class="meta">(.*?)</div>', a).group(1))
    blurb = html.unescape(re.search(r"<p>(.*?)</p>", a, re.S).group(1))
    w = re.search(r'<a class="watch" href="([^"]+)"', a)
    videos.append(dict(title=title, img=img, alt=alt, meta=meta, blurb=blurb, url=w.group(1) if w else None))
ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', src, re.S).group(1))
vobj = {g["url"]: g for g in ld["@graph"] if g.get("@type") == "VideoObject"}
V = {v["title"]: v for v in videos}

# ---------- the guides ----------
GUIDES = [
  dict(slug="black-screen-sleep-videos",
       title="Black Screen Sleep Videos: Sleep Sounds Without the Bright Screen",
       h1="Black screen sleep videos",
       desc="Why a black screen helps when you fall asleep to YouTube: 5 minutes of a cozy scene, then the screen goes dark while real rain, thunder, wind or fire sounds play for 8 hours.",
       keywords="black screen sleep videos, sleep sounds black screen, sleeping videos that make you go to sleep, sleep sounds to help you fall asleep, best sleep sounds to fall asleep to",
       videos=None,  # all
       intro=[
         "Lots of people fall asleep to a video: rain on a window, a crackling fire, a storm far away. The sound helps. The screen usually doesn't. A bright phone or TV lights up the room for hours after you've drifted off, and bright light in a dark bedroom is one of the things that can make it harder to fall asleep and stay asleep.",
         "Black screen sleep videos fix that. The sound plays all night, but the picture goes dark, so your screen gives off almost no light while you sleep.",
       ],
       body=[
         ("How Lights Out in Five videos work", [
           "Every video follows the same pattern, so you always know what you're getting:",
           "<ul><li><b>0:00 to 5:00: a cozy scene.</b> Rain running down a cottage window, a fire on a snowy night, a tent by a misty lake. Five minutes to get comfortable and settle in.</li><li><b>4:50 to 5:00: the lights dim.</b> The picture fades out slowly, so nothing changes suddenly.</li><li><b>5:00 to 8 hours: black screen, real sound.</b> The screen stays dark and the sound keeps going all night at a steady, gentle level.</li></ul>",
           "There's no music, and on videos marked <i>No Ads</i>, no mid-roll ads, so nothing interrupts the sound once you're asleep.",
         ]),
         ("Tips for falling asleep with a sleep video", [
           "<ul><li><b>Turn the brightness down</b> before you start, even though the screen goes black at 5:00.</li><li><b>Keep the volume low.</b> Sleep sounds work best just loud enough to cover other noises, not louder.</li><li><b>Use the full 8 hours</b> rather than a short clip that stops and leaves the room suddenly silent.</li><li><b>Pick a sound you find calm, not interesting.</b> Steady rain or a low fire works better for most people than something with sudden changes.</li></ul>",
         ]),
       ],
       faq=[
         ("Do black screen videos really help you sleep?", "They remove the light. The sound is what helps you relax and covers background noise; the black screen just means your phone or TV isn't lighting up the room for hours while you sleep."),
         ("Why not a black screen from the start?", "A few minutes of a calm scene helps you settle in, like reading a page before you turn off the lamp. Then the lights go out at 5:00."),
         ("Can I use these on a TV?", "Yes. On a TV the black screen matters even more, because a big bright screen lights up a whole bedroom."),
       ]),
  dict(slug="rain-sounds-for-sleeping",
       title="Rain Sounds for Sleeping with a Black Screen (8 Hours, No Music)",
       h1="Rain sounds for sleeping",
       desc="8-hour rain sounds for sleeping with a black screen: rain on a cottage window, on a car roof and on a tent. Real recordings, no music, and the screen goes dark after 5 minutes.",
       keywords="rain sounds for sleeping, rain sounds for sleeping black screen, rain sounds for deep sleep, rain on window sounds, rain on tent sounds, black screen rain sounds",
       videos=["Rain on the Window", "Rain and Thunder in a Car", "Rain on a Tent", "Thunderstorm in a Cozy Attic"],
       intro=[
         "Rain is the most popular sleep sound for a reason: it's steady, it has no rhythm to follow, and it covers traffic, neighbours and a snoring partner without being loud itself.",
         "Each of these videos gives you 5 minutes of a cozy rainy scene, then the screen fades to black at 5:00 and the rain carries on for 8 hours. No music, nothing bright.",
       ],
       body=[
         ("Which rain sound is right for you?", [
           "<ul><li><b>Rain on a window:</b> soft and even, the classic choice if you're not sure.</li><li><b>Rain on a car roof:</b> closer and more drumming, with distant thunder now and then. Cozy if you like feeling tucked in.</li><li><b>Rain on a tent:</b> a deeper patter on canvas. Good if you like a fuller, warmer sound.</li><li><b>Rain with thunder:</b> heavier rain and rolling thunder, softened so it never cracks or startles.</li></ul>",
         ]),
         ("Real recordings, steady level", [
           "The rain in every video is a real recording, not a synthetic loop, and the level is evened out so it doesn't suddenly get louder in the night. Sound credits are in each video's description.",
         ]),
       ],
       faq=[
         ("Are these rain sounds good for deep sleep?", "They're made for it: steady rain, no music, no sudden jumps in volume, and a black screen after 5 minutes so the room stays dark."),
         ("How long do the rain videos last?", "8 hours each. There's also a 24/7 live stream of Rain on the Window."),
         ("Is there thunder?", "Only in the thunder videos. Rain on the Window and Rain on a Tent are rain only."),
       ]),
  dict(slug="rain-and-thunder-sounds-for-sleeping",
       title="Rain and Thunder Sounds for Sleeping, Black Screen, 8 Hours",
       h1="Rain and thunder sounds for sleeping",
       desc="Thunderstorm sounds for sleeping with a black screen: heavy rain and soft rolling thunder for 8 hours, with no sharp cracks, no music, and the screen dark after 5 minutes.",
       keywords="rain and thunder sounds for sleeping, thunderstorm sounds for sleeping, thunderstorm black screen, rain and thunder black screen, thunder sounds for sleeping",
       videos=["Thunderstorm in a Cozy Attic", "Rain and Thunder in a Car"],
       intro=[
         "A storm outside while you're warm in bed is one of the coziest feelings there is. The problem with most thunderstorm videos is the thunder itself: a sudden crack can wake you right up.",
         "In these videos the thunder rolls rather than cracks. The sharpest peaks are softened so the storm stays a low, distant rumble under steady rain, and after 5 minutes the screen fades to black for the rest of the night.",
       ],
       body=[
         ("Two kinds of storm", [
           "<ul><li><b>Thunderstorm in a Cozy Attic:</b> a full storm with heavy rain on an old arched window and thunder about once a minute, rolling over the hills.</li><li><b>Rain and Thunder in a Car:</b> mostly rain on the roof, with thunder far away every few minutes. Gentler, if you want just a hint of a storm.</li></ul>",
         ]),
       ],
       faq=[
         ("Will the thunder wake me up?", "It's designed not to. The loudest cracks are softened so the thunder rolls in gently, and the overall level is kept steady."),
         ("Is there lightning on screen?", "Only during the first 5 minutes, as soft flashes in the distance. After that the screen is black."),
         ("Is there music?", "No, only rain and thunder."),
       ]),
  dict(slug="fireplace-sounds-for-sleeping",
       title="Crackling Fireplace Sounds for Sleeping, Black Screen, 8 Hours",
       h1="Fireplace sounds for sleeping",
       desc="Crackling fireplace sounds for sleeping with a black screen: 5 minutes of a cozy fire, then the screen goes dark while the fire crackles for 8 hours. Real recordings, no music.",
       keywords="fireplace sounds for sleeping, crackling fireplace black screen, christmas fireplace sounds, fireplace ambience for sleep, crackling fire sounds",
       videos=["Cozy Christmas Fireplace", "Blizzard Cabin"],
       intro=[
         "A crackling fire is warm, slow and unpredictable in a gentle way: soft pops and hisses with no beat to follow. It's a favourite for winter nights and for anyone who finds rain a little too cold.",
         "These videos show a cozy fire for 5 minutes, then the lights go out and the screen stays black while the fire keeps crackling for 8 hours.",
       ],
       body=[
         ("Choose your fire", [
           "<ul><li><b>Cozy Christmas Fireplace:</b> a stone fireplace in a Christmas cottage, snow falling outside. Fire only.</li><li><b>Blizzard Cabin:</b> a low fire in a log cabin with a blizzard howling outside, for wind and fire together.</li></ul>",
         ]),
       ],
       faq=[
         ("Is the fire sound real?", "Yes. Every fire is a real recording of a fireplace, evened out so the pops never get too loud."),
         ("Is the Christmas fireplace only for Christmas?", "It looks festive, but after 5 minutes the screen is black, so the sound works on any winter night."),
         ("Is there music?", "No. Many fireplace videos add Christmas music; these are fire sounds only."),
       ]),
  dict(slug="blizzard-sounds-for-sleeping",
       title="Blizzard Sounds for Sleeping: Wind and Fire in a Cabin, Black Screen",
       h1="Blizzard sounds for sleeping",
       desc="Blizzard sounds for sleeping with a black screen: howling wind outside a log cabin and a low crackling fire inside, for 8 hours. Real recordings, no music.",
       keywords="blizzard sounds for sleeping, snowstorm sounds for sleeping, howling wind sounds for sleeping, winter storm sounds, cozy cabin blizzard",
       videos=["Blizzard Cabin", "Cozy Christmas Fireplace"],
       intro=[
         "Wind is a deep, steady sound that blocks out a lot of noise, and a storm you can hear but can't feel makes a warm bed feel even warmer.",
         "Blizzard Cabin pairs wind recorded from inside a mountain hut with a low fireplace crackle, so it sounds like you're indoors listening to the storm. After 5 minutes the screen fades to black for the rest of the night.",
       ],
       body=[
         ("Why wind from indoors?", [
           "Wind recorded outdoors can whistle and gust. Wind heard from inside a building is softer and more even, which is what you want for sleep. The level is also smoothed so gusts don't jump out in the night.",
         ]),
       ],
       faq=[
         ("Is it loud?", "No. It's set at the same gentle level as all the channel's videos, with sudden gusts evened out."),
         ("Is there a fire too?", "Yes, a low crackling fire sits under the wind the whole night."),
       ]),
]

# ---------- page template ----------
CSS = open(os.path.join(HERE, "index.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += """
  .crumbs { font-size:14px; color:var(--muted); padding-top:28px; } .crumbs a { color:var(--muted); }
  header.g { padding:28px 24px 8px; text-align:left; } header.g h1 { font-size:clamp(38px,6vw,64px); }
  .lead p { font-size:18px; margin-top:14px; max-width:760px; }
  .prose p, .prose li { font-size:16px; max-width:760px; } .prose ul { margin:10px 0 0 22px; } .prose li { margin-top:8px; }
  .guides { display:flex; flex-wrap:wrap; gap:10px; } .guides a { border:1px solid var(--gold); border-radius:20px; padding:6px 14px; text-decoration:none; font-size:14px; }
"""

def card(v, rel):
    link = (f'<a class="watch" href="{v["url"]}">Watch on YouTube →</a>' if v["url"]
            else '<span class="soon">COMING SOON</span>')
    return f'''      <article>
        <img src="{rel}{v["img"]}" alt="{html.escape(v["alt"])}" width="1280" height="720" loading="lazy">
        <div class="body">
          <h3>{html.escape(v["title"])}</h3>
          <div class="meta">{html.escape(v["meta"])}</div>
          <p>{html.escape(v["blurb"])}</p>
          {link}
        </div>
      </article>'''

def page(g):
    url = SITE + g["slug"] + "/"
    vs = videos if g["videos"] is None else [V[t] for t in g["videos"] if t in V]
    live = [v for v in vs if v["url"]]
    graph = [
      {"@type": "WebPage", "@id": url, "url": url, "name": g["title"], "description": g["desc"],
       "keywords": g["keywords"], "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#channel"},
       "dateModified": datetime.date.today().isoformat(), "inLanguage": "en"},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Lights Out in Five", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": g["h1"], "item": url}]},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
    ]
    if live:
        graph.append({"@type": "ItemList", "name": g["h1"], "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "item": vobj[v["url"]]} if v["url"] in vobj else
          {"@type": "ListItem", "position": i + 1, "url": v["url"], "name": v["title"]}
          for i, v in enumerate(live)]})
    body = "".join(f"<section class=\"prose\"><h2>{h}</h2>" + "".join(p if p.startswith("<") else f"<p>{p}</p>" for p in ps) + "</section>\n"
                   for h, ps in g["body"])
    others = " ".join(f'<a href="../{o["slug"]}/">{html.escape(o["h1"])}</a>' for o in GUIDES if o is not g)
    faq = "".join(f"<dt>{html.escape(q)}</dt><dd>{html.escape(a)}</dd>" for q, a in g["faq"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(g["title"])} | Lights Out in Five</title>
<meta name="description" content="{html.escape(g["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(g["title"])}">
<meta property="og:description" content="{html.escape(g["desc"])}">
<meta property="og:image" content="{SITE}{vs[0]["img"]}">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)}
</script>
</head>
<body>
<div class="wrap crumbs"><a href="../">Lights Out in Five</a> › {html.escape(g["h1"])}</div>
<header class="wrap g">
  <h1>{html.escape(g["h1"][0].upper() + g["h1"][1:])}</h1>
  <div class="lead">{"".join(f"<p>{p}</p>" for p in g["intro"])}</div>
  <div class="timeline" aria-label="Each video: scenery from 0:00, black screen from 5:00 to 8 hours">
    <div class="lit"><b>0:00</b><span>SCENERY</span></div><div class="fade"></div><div class="dark"><b>5:00 → 8 HOURS</b><span>BLACK + SOUND</span></div>
  </div>
</header>
<main class="wrap">
  <section>
    <h2>The videos</h2>
    <div class="videos">
{chr(10).join(card(v, "../") for v in vs)}
    </div>
  </section>
{body}  <section class="faq">
    <h2>Questions</h2>
    <dl>{faq}</dl>
  </section>
  <section>
    <h2>More sleep sounds</h2>
    <div class="guides">{others}</div>
    <a class="cta" href="{YT}">All videos on YouTube</a>
  </section>
</main>
<footer class="wrap">
  <a href="../">Lights Out in Five</a> · <a href="{YT}">youtube.com/@LightsOutIn5</a><br>
  Sound credits are listed in each video's description.
</footer>
</body>
</html>
'''

for g in GUIDES:
    os.makedirs(os.path.join(HERE, g["slug"]), exist_ok=True)
    open(os.path.join(HERE, g["slug"], "index.html"), "w", encoding="utf-8").write(page(g))

today = datetime.date.today().isoformat()
urls = [SITE] + [SITE + g["slug"] + "/" for g in GUIDES]
open(os.path.join(HERE, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")

llms = open(os.path.join(HERE, "llms.txt"), encoding="utf-8").read()
block = "## Guides\n" + "".join(f"- {g['h1'][0].upper() + g['h1'][1:]}: {g['desc']} {SITE}{g['slug']}/\n" for g in GUIDES)
llms = re.sub(r"## Guides\n(?:- .*\n)*", "", llms).rstrip("\n") + "\n\n" + block
open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write(llms)
print("built", len(GUIDES), "guides:", ", ".join(g["slug"] for g in GUIDES))
