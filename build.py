#!/usr/bin/env python3
"""Build the guide pages from the video cards on index.html.

  python3 build.py

index.html is the source of truth for videos: each <article> card has an <h3> title and either a
"Watch on YouTube" link (live) or COMING SOON. The VideoObject data for live videos comes from
index.html's JSON-LD (matched by YouTube URL). Run this after every change to index.html, then commit.
Writes: <guide-slug>/index.html for each guide, sitemap.xml, the Guides block in llms.txt, the homepage guide links,
img/pins/<video>.jpg (1000x1500 Pinterest images, via node pins/render_pins.js) and feed.xml (live videos, linking to YouTube).
Commit with `git add -A` so new pin images are included.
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
ORG = next(n for n in ld["@graph"] if n.get("@type") == "Organization")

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
  dict(slug="christmas-sleep-sounds",
       title="Christmas Sleep Sounds: Fireplace and Snowy Night Ambience, Black Screen",
       h1="Christmas sleep sounds",
       desc="Christmas sleep sounds with a black screen: 5 minutes of a cozy Christmas fireplace or a snowy cabin, then the screen goes dark while the fire crackles for 8 hours. No Christmas music, just real sound.",
       keywords="christmas sleep sounds, christmas ambience for sleeping, christmas fireplace for sleep, snowy night sounds, cozy christmas ambience black screen",
       videos=["Cozy Christmas Fireplace", "Blizzard Cabin"],
       intro=[
         "Christmas Eve can be the hardest night of the year to fall asleep: excitement, a busy day, a house full of people. A crackling fire and snow outside the window is about as calm as Christmas gets.",
         "These videos give you 5 minutes of a Christmas scene to settle into, then the lights go out and the screen stays black while the sound carries on all night.",
       ],
       body=[
         ("Why no Christmas music?", [
           "Most Christmas ambience videos play carols over the fire. Music is lovely while you're awake, but a melody gives your brain something to follow, and a song changing can wake you. These videos are fire and weather only, so there's nothing to listen out for.",
         ]),
         ("Which one to choose", [
           "<ul><li><b>Cozy Christmas Fireplace:</b> a stone fireplace in a decorated cottage, stockings and a tree, snow falling outside. A steady, gentle crackle.</li><li><b>Blizzard Cabin:</b> a log cabin in a snowstorm, with wind outside and a low fire inside. Deeper and fuller, good if the house is noisy.</li></ul>",
         ]),
         ("Good for", [
           "<ul><li>Christmas Eve, when everyone needs to get to sleep.</li><li>Guests sleeping in an unfamiliar room.</li><li>A quiet, festive background while wrapping presents. You can watch the first 5 minutes, and the sound keeps going after the lights go out.</li></ul>",
         ]),
       ],
       faq=[
         ("Can I use these after Christmas?", "Yes. After 5 minutes the screen is black, so what you hear is a fire, and that works on any winter night."),
         ("Is there any music or bells?", "No. Only a crackling fire, and on Blizzard Cabin, wind."),
         ("How long do they last?", "8 hours, so they won't stop in the middle of the night."),
       ]),
  dict(slug="cozy-ambience-for-sleeping",
       title="Cozy Ambience for Sleeping: Cottage, Cabin and Attic Scenes, Black Screen",
       h1="Cozy ambience for sleeping",
       desc="Cozy ambience videos for sleeping: a cottage window in the rain, a Christmas fireplace, a log cabin in a blizzard, an attic in a thunderstorm. 5 minutes of the scene, then a black screen with real sound for 8 hours.",
       keywords="cozy ambience for sleeping, cozy cottage ambience, cozy cabin ambience, cozy room rain ambience, cozy attic thunderstorm, cozy sleep video",
       videos=["Rain on the Window", "Cozy Christmas Fireplace", "Blizzard Cabin", "Thunderstorm in a Cozy Attic", "Rain on a Tent"],
       intro=[
         "Part of what makes a sound relaxing is where you imagine yourself. Rain sounds different when you picture yourself warm in bed under a cottage window than out in the open.",
         "Every Lights Out in Five video starts with 5 minutes of a cozy room: lamplight, blankets and the weather on the other side of the glass. That gives you the picture. Then the lights go out, the screen goes black, and you keep the feeling while the sound plays all night.",
       ],
       body=[
         ("The rooms", [
           "<ul><li><b>Cottage bedroom:</b> rain running down an old window, a lamp glowing. <i>Rain on the Window.</i></li><li><b>Christmas living room:</b> a stone fireplace, a tree and snow outside. <i>Cozy Christmas Fireplace.</i></li><li><b>Log cabin:</b> a blizzard outside, a low fire inside. <i>Blizzard Cabin.</i></li><li><b>Attic under the roof:</b> a thunderstorm over the hills, rain on an arched window, candles lit. <i>Thunderstorm in a Cozy Attic.</i></li><li><b>Tent by a lake:</b> rain drumming on canvas, a lantern glowing. <i>Rain on a Tent.</i></li></ul>",
         ]),
         ("Why the scene only lasts 5 minutes", [
           "A cozy scene is the best part of an ambience video while you're awake, and the worst part once you're asleep, because it keeps lighting up the room. Five minutes is enough to settle in. After that the screen fades to black so it doesn't keep you up.",
         ]),
       ],
       faq=[
         ("Are the rooms real?", "The scenes are AI-generated and animated: rain moving on the glass, flames flickering, lightning in the clouds. The sounds are real recordings."),
         ("Which is the coziest?", "For most people, the fire: Cozy Christmas Fireplace, or Blizzard Cabin if you like wind too. For rain lovers, Rain on the Window."),
         ("Do the scenes come back during the night?", "Not on the 8-hour videos: once the lights go out at 5:00 the screen stays black. On the 24/7 live stream the scene comes back for 5 minutes once an hour."),
       ]),
  dict(slug="sleep-sounds-for-adults",
       title="Sleep Sounds for Adults: Calm, Music-Free Sleep Videos with a Black Screen",
       h1="Sleep sounds for adults",
       desc="Sleep videos made for adults: no lullabies and no music, just real rain, thunder, wind or fire sounds for 8 hours, with the screen going black after 5 minutes so it won't light up the bedroom.",
       keywords="sleep sounds for adults, sleep videos for adults, sleep music for adults no music, relaxing sounds for adults to sleep, fall asleep fast adults",
       videos=None,
       intro=[
         "Search for sleep videos and a lot of what comes up is made for babies: lullabies, mobiles, bright cartoons. Adults trying to switch off after a long day want something else: a calm sound, nothing to follow, and nothing bright on the screen.",
         "Lights Out in Five videos are made for that. Each one gives you 5 minutes of a cozy scene, then the screen fades to black and real weather or fire sounds play for 8 hours.",
       ],
       body=[
         ("Made with adult sleep in mind", [
           "<ul><li><b>No music.</b> No melody to follow, no songs changing in the night.</li><li><b>A dark screen.</b> Lots of adults fall asleep with a phone or TV on. Here the picture goes black at 5:00, so the room stays dark.</li><li><b>Steady, gentle level.</b> Thunder is softened and gusts are smoothed out, so nothing jumps out at 3 a.m.</li><li><b>8 hours long.</b> Long enough for a full night, so the room doesn't go suddenly silent.</li></ul>",
         ]),
         ("If your mind won't switch off", [
           "A steady background sound gives your attention somewhere easy to rest, and covers small noises that would otherwise catch it. Pick the sound you find calmest, not the most interesting. For many people that's steady rain or a low fire.",
         ]),
       ],
       faq=[
         ("Are these suitable for children too?", "They're made for adults, but there's nothing in them except rain, thunder, wind or fire sounds and a dark screen."),
         ("Do they help with insomnia?", "They're not a treatment. Many people find a steady sound and a dark room make it easier to relax. If sleep problems go on for weeks, it's worth talking to a doctor."),
         ("Which sound is best?", "Steady rain suits most people. If you like a deeper sound that covers more noise, try a thunderstorm or the blizzard."),
       ]),
  dict(slug="sounds-to-block-out-noise-while-sleeping",
       title="Sounds to Block Out Noise While Sleeping: Snoring, Traffic, Neighbours",
       h1="Sounds to block out noise while sleeping",
       desc="Natural sounds that help mask snoring, traffic and noisy neighbours at night: steady rain, deep thunder, howling wind and crackling fire, 8 hours each, with a black screen after 5 minutes.",
       keywords="sounds to block out noise while sleeping, sounds to drown out snoring, block out traffic noise sleep, noise masking sounds for sleep, sleep sounds for noisy neighbours",
       videos=["Thunderstorm in a Cozy Attic", "Blizzard Cabin", "Rain and Thunder in a Car", "Rain on the Window", "Rain on a Tent", "Cozy Christmas Fireplace"],
       intro=[
         "It's often not the noise itself that wakes you: it's the change. A car going past, a door, a partner snoring after a quiet minute. A steady background sound makes those changes stand out less, so fewer of them reach you.",
         "That's called sound masking, and natural sounds like rain and wind are good at it because they cover a wide range of pitches without being harsh.",
       ],
       body=[
         ("Which sound for which noise", [
           "<ul><li><b>Snoring and low rumbles</b> (traffic, a neighbour's music): deeper sounds work best. Try <i>Thunderstorm in a Cozy Attic</i> or <i>Blizzard Cabin</i>.</li><li><b>Voices and TV through the wall:</b> heavier rain covers speech well. Try <i>Rain and Thunder in a Car</i> or <i>Rain on a Tent</i>.</li><li><b>Sudden small sounds</b> (doors, footsteps, a creaky house): steady rain like <i>Rain on the Window</i>.</li><li><b>A quiet house where silence feels loud:</b> a gentle fire, <i>Cozy Christmas Fireplace</i>.</li></ul>",
         ]),
         ("Tips", [
           "<ul><li>Set the volume just loud enough to cover the noise, and no louder.</li><li>Put the speaker between you and the noise, e.g. near the wall or the window.</li><li>Use the full 8 hours, so the masking doesn't stop at 2 a.m. and leave you exposed.</li><li>The screen goes black at 5:00, so you can leave a TV or phone playing without the light.</li></ul>",
         ]),
       ],
       faq=[
         ("Is this the same as white noise?", "It works the same way, but with natural sounds instead of a hiss. Many people find rain or wind easier to listen to for a whole night."),
         ("Will the thunder wake me?", "The thunder is softened so it rolls rather than cracks, and the overall level is evened out."),
         ("Do I need headphones?", "No. A speaker or the TV works. If you share the room, sleep headphones keep it to you."),
       ]),
  dict(slug="fall-asleep-with-the-tv-on",
       title="Fall Asleep with the TV On, Without the Light: Black Screen Sleep Videos",
       h1="Fall asleep with the TV on, without the light",
       desc="If you need the TV on to fall asleep, these videos keep the sound without the glow: 5 minutes of a calm scene, then a black screen with rain, thunder, wind or fire sounds for 8 hours.",
       keywords="fall asleep with tv on, sleep with tv on black screen, tv sleep sounds, need tv to fall asleep, sleep timer alternative",
       videos=None,
       intro=[
         "Lots of people can't fall asleep in silence and leave the TV on. The trouble is that the TV keeps flashing and changing brightness all night, and the next programme can be louder than the last.",
         "A black screen sleep video keeps what helps (sound in the room) and removes what doesn't. You get 5 minutes of a calm scene, then the screen fades to black and stays there while the sound plays at a steady level for 8 hours.",
       ],
       body=[
         ("How to set it up on a TV", [
           "<ul><li>Open YouTube on the TV and search <b>Lights Out in Five</b>, or cast from your phone.</li><li>Pick an 8-hour video and turn the volume down low.</li><li>Leave it playing. At 5:00 the picture goes black. The TV is still on, but the screen gives off very little light.</li><li>If your TV has a <b>picture off</b> or <b>screen off</b> mode in its sound settings, you can use that too for a completely dark room.</li></ul>",
         ]),
         ("Why not just use a sleep timer?", [
           "A sleep timer cuts the sound when it turns the TV off, and that sudden silence can wake you. A long video with a black screen keeps the sound going all night without the light.",
         ]),
       ],
       faq=[
         ("Does a black screen save power?", "On OLED TVs and phones, black pixels are switched off, so yes. On other TVs the backlight still uses some power, but the room stays much darker."),
         ("Are there ads?", "Videos marked No Ads have no mid-roll ads, so nothing loud breaks in during the night."),
         ("Is there a version that never ends?", "Yes, the 24/7 live stream. The scene comes back for 5 minutes once an hour, then it's dark again."),
       ]),
  dict(slug="natural-sleep-sounds-no-music",
       title="Natural Sleep Sounds, No Music: Real Rain, Thunder, Wind and Fire Recordings",
       h1="Natural sleep sounds, no music",
       desc="Real recordings of rain, thunder, wind and fire for sleeping, with no music, no voices and no synthetic loops. 8 hours each, with a black screen after 5 minutes.",
       keywords="natural sleep sounds, sleep sounds no music, nature sounds for sleeping, real rain recording for sleep, relaxing sounds without music",
       videos=None,
       intro=[
         "A lot of \"sleep sounds\" online are synthetic: generated rain, or music with a little rain mixed in underneath. They can sound fine for a minute and then start to feel artificial, especially when the same few seconds repeat.",
         "Every Lights Out in Five video uses real field recordings of weather and fire, credited in the video's description. There's no music and no voices.",
       ],
       body=[
         ("How the sounds are made", [
           "<ul><li><b>Real recordings,</b> from recordists who share their work under Creative Commons licences. Every recording is credited.</li><li><b>Two or more recordings blended</b> in each video, so the sound is fuller and doesn't repeat in an obvious pattern.</li><li><b>Evened out for sleep:</b> sharp thunder cracks and sudden gusts are softened, and the level is kept steady all night.</li><li><b>Long, smooth loops:</b> recordings are joined with gentle crossfades so you never hear a join.</li></ul>",
         ]),
         ("The sounds", [
           "Rain on a window, heavy rain and thunder on a car roof, a thunderstorm over an attic, rain drumming on a tent, a blizzard outside a log cabin and a crackling fireplace.",
         ]),
       ],
       faq=[
         ("Why no music?", "Music gives your mind something to follow and can wake you when it changes. Natural sound is steady and has nothing to follow."),
         ("Are the pictures real too?", "The 5-minute scenes are AI-generated animations. The sounds are real recordings."),
         ("Where can I see who recorded the sounds?", "In each video's description on YouTube, at the bottom."),
       ]),
]

# ---------- sources (checked) and per-guide extras: quick answer, example, research ----------
AUTHOR = "Lights Out in Five"
PUBLISHED = "2026-12-17"
SOURCES = {
  "light_sleep": ("Mason et al., <i>Light exposure during sleep impairs cardiometabolic function</i>, PNAS, 2022",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC8944904/",
    "In a 2022 Northwestern University study, 20 healthy adults slept one night with moderate room light (100 lux). Compared with a dim room, their heart rate stayed higher through the night and their insulin resistance was higher the next morning. It was a small, one-night study, but the researchers' advice was simple: keep the bedroom dark."),
  "tv_light": ("NIH, <i>Sleeping with artificial light at night associated with weight gain in women</i>, 2019",
    "https://www.nih.gov/news-events/news-releases/sleeping-artificial-light-night-associated-weight-gain-women",
    "A 2019 NIH study of 43,722 women found that sleeping with a TV or a light on in the room was linked to a 17% higher risk of gaining 5 kg or more. A small nightlight showed no link. It's an observational study, so it shows an association, not proof that the light caused it."),
  "blue": ("Harvard Health Publishing, <i>Blue light has a dark side</i>",
    "https://www.health.harvard.edu/staying-healthy/blue-light-has-a-dark-side",
    "Light at night suppresses melatonin, the hormone that tells your body it's time to sleep. Harvard Health notes that even 8 lux, dimmer than most table lamps, can have an effect, and that blue light, the kind screens give off, has the strongest effect."),
  "masking": ("Stanchina et al., <i>The influence of white noise on sleep in subjects exposed to ICU noise</i>, Sleep Medicine, 2005",
    "https://pubmed.ncbi.nlm.nih.gov/16139772/",
    "In a 2005 sleep-lab study, recorded hospital noise raised sleepers' arousals to about 48 an hour. When steady background noise was played as well, arousals stayed close to normal, about 16 an hour against 13 on a quiet night. The researchers found that what woke people was the jump in sound above the background, not how loud the noise was. The study was small (4 people), so treat it as a clue rather than a final answer."),
  "night_noise": ("World Health Organization, <i>Night noise guidelines for Europe</i>, 2009",
    "https://www.who.int/europe/publications/i/item/9789289041737",
    "The World Health Organization recommends that average night-time noise outside homes stays below 40 dB, because sleep starts to be disturbed around that level; its evidence put the threshold for being woken at about 42 dB."),
  "sleep_need": ("CDC, <i>FastStats: Sleep in Adults</i>",
    "https://www.cdc.gov/sleep/data-and-statistics/adults.html",
    "The CDC recommends that adults get at least 7 hours of sleep a night, which is why every Lights Out in Five video runs for 8 hours rather than stopping partway through the night."),
  "hearing": ("WHO and ITU, <i>Safe listening devices and systems</i> standard",
    "https://www.who.int/publications/i/item/9789241515276",
    "The WHO and ITU safe-listening standard puts the limit for adults at about 80 dB for 40 hours a week, and much less time at higher volumes. Sleep sounds should sit far below that: quiet enough that you could talk over them easily."),
}
EXTRA = {
  "black-screen-sleep-videos": dict(
    answer="A <b>black screen sleep video</b> is a long sleep video whose picture goes dark so that only the sound keeps playing. On Lights Out in Five, the screen fades to black at 5:00 and real rain, thunder, wind or fire sounds play for 8 hours.",
    example="For example, if you fall asleep to rain on your phone at 11 p.m., a normal video keeps the screen lit until 7 a.m. A black screen video stops lighting the room at 11:05, while the rain keeps playing.",
    research=["light_sleep", "tv_light", "blue"]),
  "rain-sounds-for-sleeping": dict(
    answer="<b>Rain sounds for sleeping</b> are long recordings of steady rainfall played at a low volume to help you relax and to cover background noise. They work because rain is even and has no rhythm or melody to follow.",
    example="For example, if a car door outside usually wakes you, steady rain playing at a low level makes that door a smaller jump above the background, so it's less likely to reach you.",
    research=["masking", "night_noise", "sleep_need"]),
  "rain-and-thunder-sounds-for-sleeping": dict(
    answer="<b>Rain and thunder sounds for sleeping</b> are storm recordings where steady rain carries the night and thunder rolls in now and then. For sleep, the thunder needs to be soft and distant, because a sudden crack is a jump in sound that can wake you.",
    example="For example, in Thunderstorm in a Cozy Attic a roll of thunder builds over a few seconds rather than cracking, so it stays a low rumble under the rain.",
    research=["masking", "night_noise"]),
  "fireplace-sounds-for-sleeping": dict(
    answer="<b>Fireplace sounds for sleeping</b> are recordings of a crackling wood fire, with soft pops and hisses and no beat or melody. They suit people who find rain too cold or too busy.",
    example="For example, if your bedroom is very quiet and every creak of the house catches your attention, a low fire gives the room a gentle, steady background instead.",
    research=["masking", "sleep_need"]),
  "blizzard-sounds-for-sleeping": dict(
    answer="<b>Blizzard sounds for sleeping</b> are recordings of strong winter wind, ideally heard from indoors so the gusts are softened. Wind is deep and steady, which makes it good at covering low noises like traffic.",
    example="For example, if you live on a busy road, the low roar of Blizzard Cabin sits in the same range as passing traffic and makes it much less noticeable.",
    research=["masking", "night_noise"]),
  "christmas-sleep-sounds": dict(
    answer="<b>Christmas sleep sounds</b> are festive ambience videos (a crackling fire, snow outside the window) made for falling asleep. Lights Out in Five's versions have no Christmas music, so there's no melody to keep you listening.",
    example="For example, on Christmas Eve you can put Cozy Christmas Fireplace on the TV in a guest room: five minutes of the decorated cottage, then the screen goes dark and only the fire carries on.",
    research=["blue", "sleep_need"]),
  "cozy-ambience-for-sleeping": dict(
    answer="<b>Cozy ambience for sleeping</b> means videos that combine a warm, comforting scene (a cottage, a cabin, an attic) with steady natural sound. On Lights Out in Five you see the scene for 5 minutes, then the screen goes dark so it doesn't keep lighting the room.",
    example="For example, picture yourself under the attic roof while the storm rolls over the hills, then close your eyes at 5:00 when the lights go out, and keep the picture in your head.",
    research=["light_sleep", "blue"]),
  "sleep-sounds-for-adults": dict(
    answer="<b>Sleep sounds for adults</b> are calm, music-free recordings of things like rain, wind and fire, rather than the lullabies and cartoons made for babies. They give a busy mind something easy to rest on without anything to follow.",
    example="For example, if you lie awake replaying the day, a steady rain recording gives your attention somewhere neutral to settle instead of the next thought.",
    research=["sleep_need", "light_sleep", "masking"]),
  "sounds-to-block-out-noise-while-sleeping": dict(
    answer="<b>Sound masking</b> is playing a steady background sound so that sudden noises stand out less. It doesn't cancel the noise; it raises the background so the jump from quiet to noise is smaller.",
    example="For example, a partner's snoring that starts after a silent minute is a big jump; with heavy rain playing at a low level the same snore is a much smaller change, so it's less likely to wake you.",
    research=["masking", "night_noise", "hearing"]),
  "fall-asleep-with-the-tv-on": dict(
    answer="<b>Falling asleep with the TV on</b> is a common habit, but the light and the changing volume can keep disturbing you. A black screen sleep video keeps the sound and removes the light.",
    example="For example, instead of leaving a TV series on (bright scenes, loud adverts, autoplay into the next episode), you play an 8-hour Lights Out in Five video: the picture goes dark at 5:00 and the sound stays level all night.",
    research=["tv_light", "light_sleep", "blue"]),
  "natural-sleep-sounds-no-music": dict(
    answer="<b>Natural sleep sounds</b> are real recordings of nature, such as rain, wind, thunder and fire, rather than music or computer-generated noise. With no melody, there's nothing for your mind to follow.",
    example="For example, the thunderstorm in Thunderstorm in a Cozy Attic blends two real storm recordings, so the rumbles fall at natural, uneven times instead of repeating every few seconds.",
    research=["masking", "sleep_need"]),
}

# ---------- articles (same template; sleep advice related to the videos and the shop) ----------
GEAR_NOTE = '<p class="note">Links to our <a href="../sleep-gear/">sleep gear page</a> go to products we list there; it uses Amazon affiliate links, so we may earn a small commission at no extra cost to you. We haven\'t lab-tested these products: this is a guide to what to look for.</p>'
GUIDES += [
  dict(slug="sleep-headphones-vs-speaker",
       title="Sleep Headphones vs a Speaker for Sleep Sounds: Which Should You Use?",
       h1="Sleep headphones vs a speaker",
       desc="Should you play sleep sounds through a speaker or sleep headphones? When each one makes sense, what to look for in sleep headphones, and how loud is too loud.",
       keywords="sleep headphones vs speaker, best way to play sleep sounds, sleep headphones for side sleepers, headband headphones for sleeping, sleep sounds volume",
       videos=["Rain on the Window", "Thunderstorm in a Cozy Attic", "Rain on a Tent"],
       intro=[
         "If you fall asleep to rain or a crackling fire, the sound has to come from somewhere: a phone on the bedside table, a speaker, the TV, or headphones made for sleeping in.",
         "There isn't one right answer. It mostly depends on whether you share the room and how you sleep.",
       ],
       body=[
         ("Use a speaker if you sleep alone", [
           "A speaker is the simplest option: nothing on your head, nothing to charge overnight, and the sound fills the room evenly. A phone speaker works, but a small bedside speaker sounds fuller at low volume, which matters for rain and wind.",
           "<ul><li>Put it a few feet away rather than right next to your head.</li><li>Place it between you and the noise you want to cover, such as near the window or the shared wall.</li><li>Keep the volume low: just enough to soften the noises you'd otherwise hear.</li></ul>",
         ]),
         ("Use sleep headphones if you share the room", [
           "If your partner can't sleep with rain playing, or you need to cover their snoring, sleep headphones keep the sound to you. Sleep headphones are usually a soft headband or eye mask with thin, flat speakers inside, so they don't press into your ear when you lie on your side.",
           "<ul><li><b>Flat speakers:</b> regular earbuds dig in when you lie on your side; thin padded speakers don't.</li><li><b>Battery that lasts the night:</b> look for at least 8 hours, so the sound doesn't cut out at 3 a.m.</li><li><b>Washable fabric:</b> you'll wear it every night.</li><li><b>A mask version</b> if you also want to block light, which is handy in summer or when a partner reads late.</li></ul>",
           GEAR_NOTE,
         ]),
         ("How loud should sleep sounds be?", [
           "Quieter than most people think. Sleep sounds should sit in the background, low enough that you could easily talk over them. The goal is to smooth out sudden noises, not to drown everything out. With headphones especially, start at the lowest volume you can hear and only nudge it up if needed.",
         ]),
       ],
       faq=[
         ("Can I sleep with regular earbuds in?", "Many people do, but hard earbuds can be uncomfortable on your side and fall out. Soft headband-style sleep headphones are made for lying down."),
         ("Is a phone speaker good enough?", "Yes, to start. A small speaker sounds fuller at low volume, which makes rain and wind sound more natural."),
         ("Does the black screen matter with headphones?", "Yes. Even with headphones, a phone lighting up beside your bed adds light to the room. Lights Out in Five videos go black at 5:00."),
       ]),
  dict(slug="white-noise-vs-rain-sounds",
       title="White Noise vs Rain Sounds for Sleep: What's the Difference?",
       h1="White noise vs rain sounds",
       desc="White, pink and brown noise compared with natural rain, wind and fire sounds for sleep: what each one is, how they cover noise, and how to choose.",
       keywords="white noise vs rain sounds, pink noise vs white noise sleep, brown noise for sleep, is rain white noise, best noise color for sleep",
       videos=["Rain on the Window", "Blizzard Cabin", "Thunderstorm in a Cozy Attic", "Cozy Christmas Fireplace"],
       intro=[
         "White noise, pink noise, brown noise, rain: they're all steady sounds people play to sleep. They work in a similar way, but they don't sound the same, and the one you'll like depends on how bright or deep you want the sound to be.",
       ],
       body=[
         ("The noise colours, in plain words", [
           "<ul><li><b>White noise</b> is a hiss with equal energy at every pitch, like an untuned radio. It's very good at covering noise, but many people find it harsh and bright.</li><li><b>Pink noise</b> is softer: it has less energy at the high end, so it sounds more like a steady waterfall or heavy rain.</li><li><b>Brown noise</b> is deeper still, a low rumble like strong wind or distant thunder.</li></ul>",
         ]),
         ("Where rain, wind and fire fit", [
           "Natural sounds aren't perfectly even like generated noise, but they behave in a similar way. Steady rain sits close to pink noise, a deep wind or thunderstorm leans towards brown noise, and a crackling fire is quieter and sparser, better for a quiet room than a noisy one.",
           "<ul><li><b>Want maximum masking, don't mind a hiss?</b> White noise.</li><li><b>Want something steady but softer?</b> Rain, such as Rain on the Window.</li><li><b>Want a deep sound for traffic or snoring?</b> Wind or a storm, such as Blizzard Cabin or Thunderstorm in a Cozy Attic.</li><li><b>Room already quiet, just don't like silence?</b> A low fire, such as Cozy Christmas Fireplace.</li></ul>",
         ]),
         ("Why some people prefer natural sounds", [
           "Generated noise is identical all night, which some people love and others find artificial. Real recordings have small, natural variations, which many find easier to listen to for hours. The trade-off is that natural sounds need to be evened out, so a gust or crack doesn't jump out. That's why Lights Out in Five softens thunder peaks and smooths the level.",
         ]),
       ],
       faq=[
         ("Is rain white noise?", "Not exactly. Steady rain has less high-frequency hiss than white noise, so it's closer to pink noise."),
         ("Which is best for snoring?", "Deeper sounds usually work better for low noises like snoring: brown noise, wind or a storm."),
         ("Is it OK to play noise all night?", "At a low volume, many people do. Keep it quiet enough to talk over."),
       ]),
  dict(slug="how-to-make-your-bedroom-darker",
       title="How to Make Your Bedroom Darker for Better Sleep: 8 Simple Fixes",
       h1="How to make your bedroom darker",
       desc="Simple ways to make your bedroom darker at night: blackout curtains, covering standby lights, a sleep mask, a warm dim lamp before bed, and sleep sounds with a black screen.",
       keywords="how to make bedroom darker, dark bedroom for sleep, blackout bedroom tips, light in bedroom at night, sleeping with light on",
       videos=["Rain on the Window", "Cozy Christmas Fireplace"],
       intro=[
         "Most bedrooms aren't as dark as they seem. Street lights round the curtains, standby lights on a TV, a phone lighting up with notifications, a hall light under the door: it adds up.",
         "Here are simple fixes, cheapest first.",
       ],
       body=[
         ("8 ways to get the room darker", [
           "<ol><li><b>Check the room at night.</b> Lie in bed with the lights off for a minute and notice every light you can see.</li><li><b>Cover standby lights.</b> A small piece of dark tape over TV, charger and router lights works.</li><li><b>Turn your phone face down,</b> or turn on do-not-disturb so notifications don't light the screen.</li><li><b>Use a black screen if you fall asleep to a video.</b> Lights Out in Five videos fade to black at 5:00, so the sound plays on without the glow.</li><li><b>Block the gap under the door</b> with a draught excluder.</li><li><b>Blackout curtains or blinds</b> for street lights and early summer mornings.</li><li><b>A sleep mask</b> if you can't control the room, such as when travelling or when a partner reads late.</li><li><b>Swap bright overhead light for a dim, warm lamp</b> in the hour before bed, and turn it off when you sleep.</li></ol>",
           GEAR_NOTE,
         ]),
         ("If you need some light", [
           "Not everyone likes complete darkness. If you need a little light to get up in the night, a small, warm-coloured nightlight placed low down is a better choice than a lamp or the TV.",
         ]),
       ],
       faq=[
         ("Is a nightlight OK?", "A small, dim, warm nightlight is very different from a lamp or TV. In the NIH study below, a small nightlight wasn't linked to the weight gain seen with a TV or light on."),
         ("Do I need blackout curtains?", "Only if outside light gets in. Start with the free fixes: standby lights, your phone and the TV."),
         ("Does a black screen on the TV really help?", "It removes the changing, bright picture. On OLED TVs and phones black pixels are switched off, so the screen gives off almost no light."),
       ]),
]
EXTRA.update({
  "sleep-headphones-vs-speaker": dict(
    answer="<b>Sleep headphones</b> are soft headbands or eye masks with thin, flat speakers inside, made to wear lying down. Use a speaker if you sleep alone; use sleep headphones if you share the room or need to cover a partner's snoring.",
    example="For example, if your partner wants silence but you need rain to fall asleep, a headband with flat speakers lets you play Rain on the Window without disturbing them.",
    research=["hearing", "masking"]),
  "white-noise-vs-rain-sounds": dict(
    answer="<b>White noise</b> is a steady hiss with equal energy at every pitch; <b>pink noise</b> is softer and closer to steady rain; <b>brown noise</b> is a deep rumble like wind or distant thunder. All of them work by making sudden sounds stand out less.",
    example="For example, if a neighbour's TV comes through the wall, steady rain covers voices well; if it's lorries on the road outside, a deeper wind or storm sound covers the rumble better.",
    research=["masking", "night_noise"]),
  "how-to-make-your-bedroom-darker": dict(
    answer="<b>A dark bedroom</b> is one where you can't make out the light sources once your eyes adjust: no standby lights, no screen glow, no street light round the curtains. The free fixes (covering standby lights, the phone face down, a black screen video) usually make the biggest difference.",
    example="For example, a TV left on all night can light a whole bedroom; the same TV playing an 8-hour Lights Out in Five video goes dark at 5:00 while the sound carries on.",
    research=["light_sleep", "tv_light", "blue"]),
})

# ---------- page template ----------
CSS = open(os.path.join(HERE, "index.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += """
  .crumbs { font-size:14px; color:var(--muted); padding-top:28px; } .crumbs a { color:var(--muted); }
  header.g { padding:28px 24px 8px; text-align:left; } header.g h1 { font-size:clamp(38px,6vw,64px); }
  .lead p { font-size:18px; margin-top:14px; max-width:760px; }
  .prose p, .prose li { font-size:16px; max-width:760px; } .prose ul { margin:10px 0 0 22px; } .prose li { margin-top:8px; }
  .prose p + p { margin-top:14px; } .prose ol { margin:10px 0 0 22px; } .note { font-size:14px; color:var(--muted); margin-top:14px; }
  .byline { font-size:14px; color:var(--muted); margin-top:10px; } .byline a { color:var(--muted); }
  .answer { border-left:3px solid var(--gold); background:rgba(255,255,255,.04); padding:14px 18px; margin-top:22px; max-width:760px; border-radius:0 8px 8px 0; }
  .answer h2 { font-size:13px; letter-spacing:.12em; text-transform:uppercase; margin:0 0 6px; font-family:Montserrat,sans-serif; color:var(--gold); }
  .answer p { margin:0; font-size:17px; }
  .sources ol { margin:10px 0 0 22px; } .sources li { font-size:14px; margin-top:6px; max-width:760px; } .sources a { word-break:break-word; }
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
    ex = EXTRA.get(g["slug"], {})
    graph = [
      {"@type": "WebPage", "@id": url, "url": url, "name": g["title"], "description": g["desc"],
       "keywords": g["keywords"], "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#channel"},
       "dateModified": datetime.date.today().isoformat(), "inLanguage": "en"},
      {"@type": "Article", "@id": url + "#article", "headline": g["title"][:110], "description": g["desc"],
       "image": SITE + vs[0]["img"], "author": {"@id": SITE + "#channel"}, "publisher": {"@id": SITE + "#channel"},
       "datePublished": PUBLISHED, "dateModified": datetime.date.today().isoformat(), "mainEntityOfPage": {"@id": url},
       "inLanguage": "en", "citation": [SOURCES[k][1] for k in ex.get("research", [])]},
      ORG,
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
    if ex.get("research"):
        body += ("<section class=\"prose\"><h2>What the research says</h2>"
                 + "".join(f'<p>{SOURCES[k][2]} <a href="{SOURCES[k][1]}" rel="noopener">[{i + 1}]</a></p>' for i, k in enumerate(ex["research"]))
                 + "</section>\n")
    if ex.get("example"):
        body = f'<section class="prose"><h2>A real-life example</h2><p>{ex["example"]}</p></section>\n' + body
    sources = ("" if not ex.get("research") else '  <section class="sources"><h2>Sources</h2><ol>'
               + "".join(f'<li>{SOURCES[k][0]}. <a href="{SOURCES[k][1]}" rel="noopener">{SOURCES[k][1]}</a></li>' for k in ex["research"])
               + "</ol></section>\n")
    answer = f'<div class="answer"><h2>Quick answer</h2><p>{ex["answer"]}</p></div>' if ex.get("answer") else ""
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
  <div class="byline">By <a href="{YT}">{AUTHOR}</a> · Updated {datetime.date.today().strftime("%-d %B %Y")}</div>
  {answer}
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
{sources}  <section>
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
# homepage "Sleep sound guides" links, kept in step with GUIDES
idx = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
links = '      <a href="sleep-gear/">Sleep gear</a>\n' + "".join(f'      <a href="{g["slug"]}/">{html.escape(g["h1"][0].upper() + g["h1"][1:])}</a>\n' for g in GUIDES)
idx = re.sub(r'(<div class="guides">\n).*?(    </div>)', lambda m: m.group(1) + links + m.group(2), idx, count=1, flags=re.S)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(idx)
# ---------- one page per live video (Pinterest pins link here; the video plays embedded, with a YouTube button) ----------
def vslug(v): return os.path.splitext(os.path.basename(v["img"]))[0]
def video_page(v):
    vid = re.search(r"v=([\w-]+)", v["url"]).group(1)
    url = SITE + "videos/" + vslug(v) + "/"
    vo = vobj.get(v["url"], {})
    name = vo.get("name", v["title"])
    gs = [g for g in GUIDES if g["videos"] is None or v["title"] in g["videos"]]
    graph = [{"@type": "WebPage", "@id": url, "url": url, "name": name, "isPartOf": {"@id": SITE + "#website"},
              "about": {"@id": SITE + "#channel"}, "inLanguage": "en"},
             {"@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Lights Out in Five", "item": SITE},
               {"@type": "ListItem", "position": 2, "name": v["title"], "item": url}]}]
    if vo: graph.append(vo)
    links = " ".join(f'<a href="../../{g["slug"]}/">{html.escape(g["h1"][0].upper() + g["h1"][1:])}</a>' for g in gs)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(v["title"])}: 8 Hours, Black Screen | Lights Out in Five</title>
<meta name="description" content="{html.escape(v["blurb"])} 5 minutes of a cozy scene, then a black screen with real sound for 8 hours. No music.">
<link rel="canonical" href="{url}">
<meta property="og:type" content="video.other">
<meta property="og:title" content="{html.escape(name)}">
<meta property="og:image" content="{SITE}{v["img"]}">
<meta property="og:url" content="{url}">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}
  .player {{ position:relative; width:100%; aspect-ratio:16/9; border-radius:14px; overflow:hidden; border:1px solid var(--gold); margin-top:22px; }}
  .player iframe {{ position:absolute; inset:0; width:100%; height:100%; border:0; }}
  .big {{ display:inline-block; margin-top:22px; font-size:20px; }}
</style>
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)}
</script>
</head>
<body>
<div class="wrap crumbs"><a href="../../">Lights Out in Five</a> › {html.escape(v["title"])}</div>
<header class="wrap g">
  <h1>{html.escape(v["title"])}</h1>
  <div class="lead"><p>{html.escape(v["blurb"])}</p><p>{html.escape(v["meta"])}. Five minutes to settle in, then the lights go out.</p></div>
</header>
<main class="wrap">
  <div class="player"><iframe src="https://www.youtube.com/embed/{vid}" title="{html.escape(name)}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" loading="lazy"></iframe></div>
  <a class="cta big" href="{v["url"]}">▶ Watch the full 8 hours on YouTube</a>
  <section>
    <h2>More like this</h2>
    <div class="guides">{links}</div>
  </section>
</main>
<footer class="wrap">
  <a href="../../">Lights Out in Five</a> · <a href="{YT}">youtube.com/@LightsOutIn5</a><br>
  Sound credits are listed in the video's description on YouTube.
</footer>
</body>
</html>
'''
live_videos = [v for v in videos if v["url"]]
for v in live_videos:
    d = os.path.join(HERE, "videos", vslug(v)); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(video_page(v))
open(os.path.join(HERE, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n"
              for u in urls + [SITE + "videos/" + vslug(v) + "/" for v in live_videos]) + "</urlset>\n")

# ---------- sleep gear page (Amazon affiliate links from products.json) ----------
ICONS = {
 "blanket": '<path d="M10 22h44v26a6 6 0 0 1-6 6H16a6 6 0 0 1-6-6z"/><path d="M10 32h44M10 42h44"/>',
 "headphones": '<path d="M12 38v-6a20 20 0 0 1 40 0v6"/><rect x="10" y="38" width="10" height="14" rx="3"/><rect x="44" y="38" width="10" height="14" rx="3"/>',
 "mask": '<path d="M8 28c8-6 40-6 48 0v8c-4 8-16 8-24 2-8 6-20 6-24-2z"/>',
 "speaker": '<rect x="18" y="10" width="28" height="44" rx="5"/><circle cx="32" cy="38" r="8"/><circle cx="32" cy="20" r="3"/>',
 "light": '<path d="M20 30h24l-6-16H26z"/><path d="M32 30v16M22 50h20"/>',
 "pillow": '<path d="M10 24c8-6 36-6 44 0v16c-8 6-36 6-44 0z"/>',
}
def gear_page():
    pj = json.load(open(os.path.join(HERE, "products.json"), encoding="utf-8"))
    url = SITE + "sleep-gear/"
    cats = [c for c in pj["categories"] if any(p["category"] == c["id"] for p in pj["products"])]
    cname = {c["id"]: c["name"] for c in pj["categories"]}
    chips = '<button class="chip on" data-c="all">All</button>' + "".join(
        f'<button class="chip" data-c="{c["id"]}">{html.escape(c["name"])}</button>' for c in cats)
    cards, items = "", []
    for p in pj["products"]:
        pic = (p["embed_html"] if p.get("embed_html") else
               f'<img src="{html.escape(p["image"])}" alt="{html.escape(p["name"])}" loading="lazy">' if p.get("image")
               else f'<svg viewBox="0 0 64 64" aria-hidden="true">{ICONS.get(p.get("icon"), ICONS["pillow"])}</svg>')
        badge = f'<span class="badge">{html.escape(p["badge"])}</span>' if p.get("badge") else ""
        bullets = "".join(f"<li>{html.escape(b)}</li>" for b in p.get("bullets", []))
        cap = f'<div class="cap">{html.escape(p["image_caption"])}</div>' if p.get("image_caption") else ""
        cards += f'''      <div class="prod" data-c="{p["category"]}">
        <a class="img" href="{html.escape(p["link"])}" rel="sponsored nofollow noopener" target="_blank">{pic}{badge}</a>
        <div class="info">
          <div class="cat">{html.escape(cname.get(p["category"], ""))}</div>
          <h3>{html.escape(p["name"])}</h3>
          <p>{html.escape(p["why"])}</p>
          <ul>{bullets}</ul>
          <a class="buy" href="{html.escape(p["link"])}" rel="sponsored nofollow noopener" target="_blank">View on Amazon</a>
          <div class="fine">Price and delivery shown on Amazon</div>
          {cap}
        </div>
      </div>
'''
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": p["name"], "url": p["link"]})
    graph = [{"@type": "WebPage", "@id": url, "url": url, "name": "The Lights Out Shop: sleep gear for sleep sounds",
              "isPartOf": {"@id": SITE + "#website"}, "inLanguage": "en"},
             {"@type": "ItemList", "name": "Recommended sleep gear", "itemListElement": items}]
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Lights Out Shop: Sleep Gear for Sleep Sounds | Lights Out in Five</title>
<meta name="description" content="Cozy blankets, sleep headphones and more, picked to go with Lights Out in Five sleep sounds.">
<link rel="canonical" href="{url}">
<meta property="og:image" content="{SITE}img/shop-hero.jpg">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}
  .nav {{ display:flex; justify-content:space-between; align-items:center; padding:18px 24px; max-width:1180px; margin:0 auto; }}
  .nav .brand {{ font-family:'Cormorant Garamond',serif; font-size:24px; font-weight:700; color:var(--cream); text-decoration:none; }}
  .nav .links a {{ margin-left:22px; font-size:14px; text-decoration:none; color:var(--muted); }} .nav .links a:hover {{ color:var(--cream); }}
  .hero {{ position:relative; max-width:1180px; margin:0 auto; min-height:360px; border-radius:20px; overflow:hidden;
           background:linear-gradient(90deg,rgba(11,11,13,.92) 0%,rgba(11,11,13,.55) 55%,rgba(11,11,13,.15) 100%),url(../img/shop-hero.jpg) center/cover;
           display:flex; flex-direction:column; justify-content:center; padding:48px; }}
  .hero .kick {{ font-size:13px; letter-spacing:4px; font-weight:600; color:var(--gold); }}
  .hero h1 {{ font-size:clamp(42px,6vw,72px); margin-top:10px; text-align:left; }}
  .hero p {{ max-width:480px; font-size:18px; margin-top:12px; }}
  .disclose {{ font-size:12px; color:var(--muted); margin-top:18px; max-width:480px; }}
  .trust {{ max-width:1180px; margin:26px auto 0; padding:0 24px; display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:14px; }}
  .trust div {{ display:flex; gap:12px; align-items:center; background:var(--card); border:1px solid #2a241b; border-radius:12px; padding:14px 16px; font-size:14px; }}
  .trust b {{ color:var(--gold); font-size:20px; }}
  .shop {{ max-width:1180px; margin:0 auto; padding:40px 24px 10px; }}
  .bar {{ display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:14px; margin-bottom:22px; }}
  .bar h2 {{ margin:0; }}
  .chips {{ display:flex; gap:8px; flex-wrap:wrap; }}
  .chip {{ background:none; border:1px solid #3a3226; color:var(--cream); border-radius:20px; padding:8px 16px; font:500 14px Montserrat,sans-serif; cursor:pointer; }}
  .chip.on, .chip:hover {{ background:var(--gold); color:#1a120a; border-color:var(--gold); }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:26px; }}
  .prod {{ background:var(--card); border:1px solid #2a241b; border-radius:16px; overflow:hidden; display:flex; flex-direction:column; transition:transform .2s, border-color .2s, box-shadow .2s; }}
  .prod:hover {{ transform:translateY(-4px); border-color:var(--gold); box-shadow:0 14px 40px rgba(0,0,0,.5); }}
  .prod .img {{ position:relative; display:flex; align-items:center; justify-content:center; aspect-ratio:1/1; background:#1d1810; overflow:hidden; }}
  .prod .img img {{ width:100%; height:100%; object-fit:cover; transition:transform .4s; }} .prod:hover .img img {{ transform:scale(1.04); }}
  .prod .img svg {{ width:96px; height:96px; fill:none; stroke:var(--gold); stroke-width:2.5; stroke-linecap:round; stroke-linejoin:round; }}
  .badge {{ position:absolute; top:14px; left:14px; background:var(--gold); color:#1a120a; font-size:12px; font-weight:700; letter-spacing:1px; padding:6px 12px; border-radius:20px; }}
  .info {{ padding:20px 22px 22px; display:flex; flex-direction:column; flex:1; }}
  .cat {{ font-size:11px; letter-spacing:2.5px; font-weight:600; color:var(--gold); text-transform:uppercase; }}
  .info h3 {{ font-size:20px; font-weight:600; margin:6px 0 8px; line-height:1.3; }}
  .info p {{ font-size:14.5px; color:#e4d8c0; }}
  .info ul {{ list-style:none; margin:12px 0 0; font-size:14px; }} .info li {{ padding-left:22px; position:relative; margin-top:6px; }}
  .info li::before {{ content:"✓"; position:absolute; left:0; color:var(--gold); font-weight:700; }}
  .buy {{ margin-top:auto; display:block; text-align:center; background:var(--gold); color:#1a120a; font-weight:700; text-decoration:none; padding:13px; border-radius:30px; }}
  .info ul + .buy, .info p + .buy {{ margin-top:20px; }}
  .buy:hover {{ background:#f3dfb6; }}
  .fine {{ font-size:12px; color:var(--muted); text-align:center; margin-top:8px; }}
  .cap {{ font-size:11px; color:var(--muted); text-align:center; margin-top:6px; font-style:italic; }}
  .more {{ max-width:1180px; margin:0 auto; padding:30px 24px; }}
  .grid.one {{ grid-template-columns:1fr; max-width:920px; }}
  .grid.one .prod {{ flex-direction:row; }} .grid.one .img {{ flex:0 0 46%; aspect-ratio:auto; min-height:420px; }}
  .grid.one .info {{ padding:34px 36px; }} .grid.one h3 {{ font-size:26px; }}
  @media (max-width:640px) {{ .grid.one .prod {{ flex-direction:column; }} .grid.one .img {{ min-height:0; aspect-ratio:1/1; }} .grid.one .info {{ padding:20px 22px 22px; }} .hero {{ margin:0 16px; padding:32px 24px; min-height:300px; }} .nav .links a {{ margin-left:14px; }} .grid {{ grid-template-columns:1fr; }} }}
</style>
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)}
</script>
</head>
<body>
<nav class="nav"><a class="brand" href="../">Lights Out in Five</a><div class="links"><a href="../">Home</a><a href="../black-screen-sleep-videos/">Guides</a><a href="{YT}">YouTube</a></div></nav>
<div class="hero">
  <div class="kick">THE LIGHTS OUT SHOP</div>
  <h1>Sleep gear</h1>
  <p>Cozy things for the nights you fall asleep to rain, thunder or a crackling fire.</p>
  <div class="disclose">As an Amazon Associate I earn from qualifying purchases, at no extra cost to you.</div>
</div>
<div class="trust">
  <div><b>✦</b>Picked to go with the sleep videos</div>
  <div><b>☾</b>Things that help you settle in</div>
  <div><b>↗</b>Buy safely through Amazon</div>
</div>
<main class="shop">
  <div class="bar"><h2>Shop the picks</h2><div class="chips">{chips}</div></div>
  <div class="grid{' one' if len(pj['products']) == 1 else ''}">
{cards}  </div>
</main>
<section class="more">
  <h2>Then press play</h2>
  <div class="guides"><a href="../black-screen-sleep-videos/">Black screen sleep videos</a> <a href="../cozy-ambience-for-sleeping/">Cozy ambience for sleeping</a> <a href="../sounds-to-block-out-noise-while-sleeping/">Sounds to block out noise</a></div>
  <a class="cta" href="{YT}">All videos on YouTube</a>
</section>
<footer class="wrap">
  <a href="../">Lights Out in Five</a> · <a href="{YT}">youtube.com/@LightsOutIn5</a><br>
  Product links are Amazon affiliate links. Prices and availability are shown on Amazon.
</footer>
<script>
document.querySelectorAll('.chip').forEach(b => b.onclick = () => {{
  document.querySelectorAll('.chip').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('.prod').forEach(p => p.style.display = (b.dataset.c === 'all' || p.dataset.c === b.dataset.c) ? '' : 'none');
}});
</script>
</body>
</html>
'''

if os.path.exists(os.path.join(HERE, "products.json")):
    os.makedirs(os.path.join(HERE, "sleep-gear"), exist_ok=True)
    open(os.path.join(HERE, "sleep-gear", "index.html"), "w", encoding="utf-8").write(gear_page())
    sm = open(os.path.join(HERE, "sitemap.xml")).read()
    if "sleep-gear/" not in sm:
        sm = sm.replace("</urlset>", f"  <url><loc>{SITE}sleep-gear/</loc><lastmod>{today}</lastmod></url>\n</urlset>")
        open(os.path.join(HERE, "sitemap.xml"), "w").write(sm)

# ---------- Pinterest: a tall pin image per video, and feed.xml (live videos only, linking to each video page, which embeds the YouTube video) ----------
import subprocess, email.utils
os.makedirs(os.path.join(HERE, "img", "pins"), exist_ok=True)
jobs = []
for v in videos:
    v["pin"] = "img/pins/" + os.path.splitext(os.path.basename(v["img"]))[0] + ".jpg"
    src_img, out = os.path.join(HERE, v["img"]), os.path.join(HERE, v["pin"])
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src_img):
        sound = v["meta"].split("·")[-1].strip()
        jobs.append(dict(img=src_img, out=out, title=v["title"], kick="SLEEP SOUNDS · BLACK SCREEN",
                         sub=f"8 hours of {sound} · no music"))
if jobs:
    jf = os.path.join(HERE, "pins", ".jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", os.path.join(HERE, "pins", "render_pins.js"), jf], check=True); os.remove(jf)

def rfc822(iso):
    try: return email.utils.format_datetime(datetime.datetime.fromisoformat(iso))
    except Exception: return email.utils.format_datetime(datetime.datetime.now(datetime.timezone.utc))
items = []
for v in videos:
    if not v["url"]: continue          # coming soon: no pin until it's public on YouTube
    vo = vobj.get(v["url"], {})
    name = vo.get("name", v["title"] + " | Lights Out in Five")
    desc = (f"{v['blurb']} Five minutes of a cozy scene, then the screen fades to black while the sound plays for 8 hours. "
            "Real recordings, no music. Watch the full video on YouTube.")
    pin = SITE + v["pin"]
    items.append((vo.get("uploadDate", ""), f"""  <item>
    <title>{html.escape(name)}</title>
    <link>{SITE}videos/{vslug(v)}/</link>
    <guid isPermaLink="false">{html.escape(v["url"])}</guid>
    <pubDate>{rfc822(vo.get("uploadDate", ""))}</pubDate>
    <description><![CDATA[<img src="{pin}" alt="{html.escape(v['alt'])}"><p>{html.escape(desc)}</p>]]></description>
    <enclosure url="{pin}" type="image/jpeg" length="{os.path.getsize(os.path.join(HERE, v['pin']))}"/>
    <media:content url="{pin}" medium="image" type="image/jpeg" width="1000" height="1500"/>
  </item>
"""))
# ---------- PINS2: three full-bleed pins per video (scene / lights out / quote), released a few per day ----------
PINS2 = json.load(open(os.path.join(HERE, "pins", "pins2_videos.json")))
KW = {  # Pinterest is a search engine: title + description carry the phrases people search
 "rain-on-a-tent": ("Rain on a Tent Sounds for Sleeping", "cozy rainy night aesthetic, camping in the rain, tent rain sounds, rain sounds for sleeping"),
 "thunderstorm-attic": ("Thunderstorm Sounds for Sleeping in a Cozy Attic", "cozy attic bedroom aesthetic, rainy night window, thunderstorm sounds, rain and thunder for sleep"),
 "rain-and-thunder-car": ("Rain on a Car Sounds for Sleeping", "car camping aesthetic, cozy car bed, rain on car roof sounds, rainy night"),
 "blizzard-cabin": ("Blizzard Sounds for Sleeping in a Cozy Cabin", "cozy winter cabin aesthetic, log cabin fireplace, snowstorm sounds, winter night"),
 "winter-lamppost": ("Snowy Winter Forest Sounds for Sleeping", "winter wonderland aesthetic, snowy forest at night, Narnia inspired, winter ambience"),
 "night-train": ("Sleeper Train Sounds for Sleeping", "night train aesthetic, cozy train cabin, train ride sounds, snowy night journey"),
 "christmas-eve": ("Christmas Eve Fireplace Sounds for Sleeping", "cozy Christmas aesthetic, Christmas fireplace, Christmas tree lights, snowy Christmas night"),
}
VNAME = {"scene": "", "out": " | Lights Out at 5:00", "quote": " | Cozy Sleep Sounds"}
START = datetime.date(2026, 12, 22)
pubs = {vslug(v): v for v in videos if v["url"]}
queue = [(row, var) for var in ("scene", "out", "quote") for row in PINS2]
today_d = datetime.date.fromisoformat(os.environ["PIN_TODAY"]) if os.environ.get("PIN_TODAY") else datetime.datetime.now(datetime.timezone.utc).date()
for slot, (row, var) in enumerate(queue):  # fixed slot per pin, so a released pin never moves
    s = row[0]
    v = pubs.get(s)
    if not v: continue                       # not public on YouTube yet
    vo = vobj.get(v["url"], {})
    live = datetime.date.fromisoformat(vo["uploadDate"][:10]) if vo.get("uploadDate") else START
    rel = max(START + datetime.timedelta(days=slot // 3), live + datetime.timedelta(days={"scene": 0, "out": 2, "quote": 4}[var]))
    if rel > today_d: continue               # released later: the daily build adds it on its day
    img = f"img/pins2/{s}-{var}.jpg"
    if not os.path.exists(os.path.join(HERE, img)): continue
    t1, kw = KW.get(s, (v["title"], ""))
    name = (t1 + VNAME[var] + " | 8 Hours Black Screen")[:100]
    desc = (f"{v['blurb']} Five minutes of a cozy scene, then the lights go out and the screen fades to black while the sound plays for 8 hours. "
            f"Real recordings, no music. {kw}. Watch the full video on YouTube.")[:490]
    when = datetime.datetime.combine(rel, datetime.time(14 + 3 * (slot % 3), 0), datetime.timezone.utc).isoformat()
    url = SITE + img
    items.append((when, f"""  <item>
    <title>{html.escape(name)}</title>
    <link>{SITE}videos/{vslug(v)}/</link>
    <guid isPermaLink="false">{html.escape(v["url"])}#pin2-{var}</guid>
    <pubDate>{rfc822(when)}</pubDate>
    <description><![CDATA[<img src="{url}" alt="{html.escape(v['alt'])}"><p>{html.escape(desc)}</p>]]></description>
    <enclosure url="{url}" type="image/jpeg" length="{os.path.getsize(os.path.join(HERE, img))}"/>
    <media:content url="{url}" medium="image" type="image/jpeg" width="1000" height="1500"/>
  </item>
"""))
items.sort(key=lambda x: x[0], reverse=True)
open(os.path.join(HERE, "feed.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
    f'  <title>Lights Out in Five: sleep sounds with a black screen</title>\n  <link>{SITE}</link>\n'
    f'  <atom:link href="{SITE}feed.xml" rel="self" type="application/rss+xml"/>\n'
    '  <description>8-hour sleep videos: 5 minutes of a cozy scene, then the lights go out while real rain, thunder, wind or fire sounds play all night.</description>\n'
    f'  <language>en</language>\n  <lastBuildDate>{email.utils.format_datetime(datetime.datetime.now(datetime.timezone.utc))}</lastBuildDate>\n'
    + "".join(i for _, i in items) + "</channel>\n</rss>\n")
print("built", len(GUIDES), "guides:", ", ".join(g["slug"] for g in GUIDES))
