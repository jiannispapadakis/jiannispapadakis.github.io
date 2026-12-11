#!/usr/bin/env python3
"""Generates the static site. Run: python3 build.py"""
import os, html, shutil
from urllib.parse import quote

OUT = os.path.dirname(os.path.abspath(__file__))
W = "https://static.wixstatic.com/media/"

# local filename -> original Wix file
IMAGES = {
 "home.jpg": "0ca9e1_1393f49a214b4d03b44c55de2e6ab859f000.jpg",
 "logo.jpg": "0ca9e1_5b58129847754033835959a877ea7d54~mv2.jpg",
}

# slug, menu label, page title
PROJECTS = [
 ("xenakis-performance-marathon", "XNPM22", "XENAKIS PERFORMANCE MARATHON"),
 ("transmedia-labworks", "GNO TRANSMEDIA LABWORKS", "CLEOPATRA’S BOREDOM"),
 ("kein-stuhl-musik", "KEIN STUHL MUSIK", "KEIN STUHL MUSIK"),
 ("63", "#63", "#63"),
 ("olla-via", "OLLA/VIA", "OLLA/VIA"),
 ("the-habit-of-being-alone", "THE HABIT OF BEING ALONE", "THE HABIT"),
 ("air-guitar", "AIR GUITAR", "AIR GUITAR"),
 ("am-fm-feedback-loop-antennas", "AM/FM FEEDBACK LOOP ANTENNAS", "AM/FM FEEDBACK LOOP ANTENNAS"),
 ("rave-upon-rave", "raveUpon RAVE", "raveUpon Rave"),
 ("it-is-what-it-is", "It is what it is", "It is what it is"),
 ("kasa", "KASA", "'ΚΑΣΑ' for 8 speakers"),
]
E = html.escape
SITE = "jiannispapadakis.github.io"

def page(path, title, body, depth, extra_class=""):
    root = "../" * depth
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="aka OLLA/VIA">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="aka OLLA/VIA">
<meta property="og:site_name" content="{SITE}">
<meta property="og:type" content="website">
<link rel="stylesheet" href="{root}style.css">
<script src="{root}site.js" defer></script>
<link rel="icon" type="image/jpeg" href="{root}images/lektikos.jpg">
<link rel="apple-touch-icon" href="{root}images/lektikos.jpg">
</head>
<body class="{extra_class}">
<header class="site-head"><a href="{root}index.html">JIANNISPAPADAKIS/ OLLA/VIA</a></header>
<main>
{body}
</main>
<footer class="site-foot"><a href="{root}index.html">{SITE}</a></footer>
</body>
</html>
"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)

def img(name, alt="", cls=""):
    return f'<img class="{cls}" src="@@ROOT@@images/{quote(name)}" alt="{E(alt)}" loading="lazy" onerror="this.style.display=\'none\'">'

def video(name, title=""):
    return f'<video controls playsinline preload="metadata" title="{E(title)}" src="@@ROOT@@images/{quote(name)}"></video>'

def audio(name):
    return f'<audio controls preload="none" src="@@ROOT@@images/{quote(name)}"></audio>'

def loopvid(name, title=""):
    return f'<video class="loopvid" autoplay loop muted playsinline preload="auto" aria-label="{E(title)}" src="@@ROOT@@images/{quote(name)}"></video>'

def yt(vid, title="YouTube video"):
    return f'<div class="embed"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{E(title)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'

def fix(body, depth):
    return body.replace("@@ROOT@@", "../" * depth)

def proj_nav(current, depth):
    root = "../" * depth
    items = [f'<li><a href="{root}person/index.html"{" class=\"cur\"" if current=="person" else ""}>A/V/SPECIFICS</a></li>']
    for slug, label, _ in PROJECTS:
        cur = ' class="cur" aria-current="page"' if slug == current else ""
        items.append(f'<li><a href="{root}{slug}/index.html"{cur}>{E(label)}</a></li>')
    return '<nav class="proj-nav"><ul>' + "".join(items) + "</ul></nav>"

# ---------- HOME ----------
home = f"""
<h1>JIANNISPAPADAKIS/ OLLA/VIA</h1>
<div class="rule long"></div><div class="rule"></div>
<video class="hero-video" autoplay loop muted playsinline preload="auto" src="@@ROOT@@images/lamarina_gif_edit.mp4"></video>
<nav class="home-nav"><ul>
<li><a href="link/index.html">link/ link</a></li>
<li><a href="a-masterpiece/index.html">a masterpiece</a></li>
<li><a href="person/index.html">person/ selected_works</a></li>
<li><a href="fovos/index.html">Fovos</a></li>
<li><a href="werd/index.html">werd/ wed</a></li>
<li><a href="caps_un/index.html">caps_un</a></li>
<li><a href="datsun11RESAMP/index.html">datsun11RESAMP</a></li>
</ul></nav>
"""
page("", "jiannispapadakis.github.io", fix(home, 0), 0, "home")
# move root index (page("") writes OUT/index.html)

# ---------- link ----------
b = f"""
<h1>JIANNISPAPADAKIS/ OLLA/VIA</h1>
<div class="rule long"></div><div class="rule"></div>
<p class="mono-title">the_stream_of_mimics_as_self-preservation_mode</p>
{video("olla_via_teaser.mp4", "OLLA/VIA teaser")}
"""
page("link", "link/ | jiannispapadakis.github.io", fix(b, 1), 1)

# ---------- a masterpiece ----------
b = f"""
<blockquote class="quote">
<p>"Metapraxis is concerned with breaking through the meaning barrier of a single medium, whatever that medium may be. Whenever that happens, that is music. So that music can be in any medium, providing metapraxis can occur. Music can be silent".</p>
<cite>Jani Christou</cite>
</blockquote>
{video("Grandma_Lillies_Song.mp4", "Grandma Lillie's Song")}
<h2>''Memory Hole channel''</h2>
"""
page("a-masterpiece", "a masterpiece | jiannispapadakis.github.io", fix(b, 1), 1)

# ---------- person ----------
b = f"""
{img("logo.jpg", "", "logo")}
{proj_nav("person", 1)}
<h1>A/V/SPECIFICS</h1>
<h2>Jiannis_Papadakis/ OLLA/VIA</h2>
<p class="tag">_av/noise</p>
<div class="bio">
<div>
<p>Electronic experimental musician, A/V and conceptual artist based in Athens. The core of his works is influenced by the philosophy of noise, music technology and sound research, while his main creative interest is in site-specific art. As a musician he has been active for the last 20 years having performed live in various venues with names such as Cut Hands, Sam Shackleton, A place to bury strangers. He is also a frequent participant in underground venues in and outside of Athens. He has been involved through the projects of Contemporary Music Research Center (ΚΣΥΜΕ-CMRC) of the Athens Conservatory, having attended the annual courses in electroacoustic composition and music technology. He has also taken part in various concerts and sound performances at the Conservatory's venues with his latest participation in the 'Xenakis Networked Performance Marathon 2022'. His sonic research additionally includes his involvement with the construction and configuration (hacking/mods) of electronic devices (circuit bending).</p>
<p>Finally, he is the manager of 'Π6'artspace where he organizes and supervises the artistic events of the space and he is a member of the physical theatre group 'Kosmoi apo gala', participating as a performer, sound-designer and implementing the sound installations of the group's theatrical productions. 'LARGACTIL' and ' I alepou tha ksanarthei ' are the group's most recent works which were performed at the 'ΨNA Dromokaiteio' in 2023 and 'ΨΝΑ Dafni' in 2024.</p>
</div>
{img("person.jpg", "Jiannis Papadakis", "portrait")}
</div>
"""
page("person", "person | jiannispapadakis.github.io", fix(b, 1), 1)

# ---------- fovos (empty on the original) ----------
page("fovos", "Fovos | jiannispapadakis.github.io", fix(video("Fovos.mp4", "Fovos"), 1), 1)

# ---------- werd ----------
page("werd", "werd/ wed | jiannispapadakis.github.io", fix('<figure class="werd-fig">' + loopvid("dromokaiteio_kalwdia.mp4", "dromokaiteio, ag.isidoros") + '<figcaption>dromokaiteio, ag.isidoros</figcaption></figure>', 1), 1)

# ---------- caps_un ----------
capsun = (loopvid("caps_un.mp4", "caps_un") +
 '''
<blockquote class="quote"><p>"We are not merely those who look at images/ we find ourselves within a symbolic and imaginary realm where the image “looks” at us/ categorizes us/ and incorporates us into mechanisms of desire and recognition"</p><cite>Lacan</cite></blockquote>
''' + audio("caps_un.mp3"))
page("caps_un", "caps_un | jiannispapadakis.github.io", fix(capsun, 1), 1)

# ---------- datsun11RESAMP ----------
datsun = (img("datsun11RESAMP.jpg", "datsun11RESAMP") +
 '''
<div class="small-text">
<p>The <a href="https://datsuns.co.uk/?p=403" target="_blank" rel="noopener">1979 Datsun 140J Violet</a> (A10 series) is a compact rear-wheel-drive sedan powered by a 1.4-liter inline-four engine producing 63 hp (64 PS / 47 kW) and paired with a 4-speed manual transmission.</p>
<p class="lab">Engine &amp; Performance</p>
<ul>
<li>Engine: Nissan A14 1.4L (1,397 cc) inline-4, OHV, carburetor</li>
<li>Power: 63 hp / 64 PS / 47 kW @ 5,600 rpm</li>
<li>Torque: 75 lb-ft / 102 Nm @ 3,500 rpm</li>
<li>0–100 km/h (0–62 mph): ~14.9 seconds (0–60 mph in ~13.9 seconds)</li>
</ul>
</div>
''' + audio("datsun11RESAMP.mp3"))
page("datsun11RESAMP", "datsun11RESAMP | jiannispapadakis.github.io", fix(datsun, 1), 1)

# ---------- projects ----------
def proj(slug, title_tag, heading, content):
    body = f"{proj_nav(slug,1)}\n<h1>{heading}</h1>\n{content}"
    page(slug, f"{title_tag} | {SITE}", fix(body, 1), 1)

proj("kasa", "KASA", "'ΚΑΣΑ' for 8 speakers",
 loopvid("KASA.mp4", "'ΚΑΣΑ' for 8 speakers") + "\n" + audio("KASA.mp3"))

proj("xenakis-performance-marathon", "XENAKIS PERFORMANCE MARATHON",
 "XENAKIS NETWORKED PERFORMANCE MARATHON 2022 | Feedback Loop Expansion",
 """<p>The project as an experiment is part of research into a generalized feedback-based model for structuring variably stable or unstable soundscapes and pieces of performative sonic art. The Synthi100 in the studio of the CMRC (ΚΣΥΜΕ) at the Athens Conservatory will be patched for a generative behavior, the network including a microphone feeding back with the studio speakers. A PureData patch in the studio will manage the Synth output and generate real-time analysis data. In the performance space, there will be a laptop with a local feedback network made in PD, incorporating analysis of the sound of the speakers over a microphone. Audio and data will be transmitted over the internet between the two stations, using OSC and Sonobus. The whole feedback system will be tuned to respond to microphone input - position in space, in both physical areas, as a performative action. Settling down with no input, getting denser and more complex as it is being exited. The idea is to create, between the studio and the performance venue, an intuitively tunable and reactive organic soundscape piece with grains and drones, noise, and harmonic relationships.</p>
<p>Jiannis Papadakis - Stelios Giannoulakis</p>
<p class="kw">keywords: Synthi100, CMRC, PD, feedback loop, remote, microphone, OSC, grain, drone.</p>
<h2>Feedback Loop Expansion</h2>\n"""+video("XENAKIS_NETWORKED_PERFORMANCE_MARATHON.mp4","Xenakis Networked Performance Marathon 2022 - Feedback Loop Expansion"))

proj("transmedia-labworks", "CLEOPATRA’S BOREDOM",
 "CLEOPATRA’S BOREDOM<br><small>INTERACTIVE AUDIOVISUAL INSTALLATION<br>TRANSMEDIA LABWORKS | GNO 2019</small>",
 """<p>The starting point is the lyric song, specifically the aria "V'adoro, pupille" by Georg Friedrich Händel (1685-1759) from the opera Julius Caesar (1724). The action on stage will not be treated as a reproduction of narrative sequences, which the audience perceives as an external observer, but as a spatial interactive experience that places the voice and lyrical song at its center, while at the same time being shaped by the active participation of the audience.</p>
""" + yt("UWy-5svjrQM","Cleopatra's Boredom"))

proj("kein-stuhl-musik", "KEIN STUHL MUSIK", "KEIN STUHL MUSIK",
 f"""<p>Manifesto on the coercive political correctness through digestible but ephemeral headlines in the media system. Who is the least guilty in being moral? Performance and sound improvisation in PD</p>
{audio("bach_now.mp3")}
{img("kein_stuhl_musik.jpg", "KEIN STUHL MUSIK")}""")

proj("63", "#63", "#63 Presentation at KSYME",
 "<p>#63 is an audio project designed in Pure Data for real-time stereo audio manipulation, focusing on mid-side processing and phase manipulation of the audio signal. The algorithmically designed Pd patch produces 8 FM drums with mutual Frequency &amp; Amplitude Modulation capability.</p>" + video("KSYME23Nov2024.mp4","#63 Presentation at KSYME"))

OLLA_VIDEOS = [
 ("olla_via_raw_takes_phase_three.mp4", "raw takes phase three"),
 ("petroleum.mp4", "petroleum"),
 ("audioperformances4.mp4", "audio performances 4"),
 ("authorized_chaos_ergastirio.mp4", "authorized chaos ergastirio"),
 ("benjolinv2_foleys.mp4", "benjolin v2 foleys"),
 ("dot_wip.mp4", "dot wip"),
 ("Jiann_ket_480-.mp4", "ΚΕΤ"),
 ("mpetoniera.mp4", "mpetoniera"),
]
def grid():
    cells = "".join(
        f'<figure class="cell"><div class="frame"><video controls playsinline preload="metadata" src="@@ROOT@@images/{quote(f)}" title="{E(c)}"></video>'
        f'<button type="button" class="expand" aria-label="Enlarge {E(c)}" title="Enlarge">&#x2922;</button></div><figcaption>{E(c)}</figcaption></figure>'
        for f, c in OLLA_VIDEOS)
    js = """<script>
(function(){
  var dlg=document.createElement('dialog');dlg.className='lightbox';
  dlg.innerHTML='<button type="button" class="close" aria-label="Close">&times;</button><video controls playsinline autoplay></video>';
  document.body.appendChild(dlg);
  var big=dlg.querySelector('video');
  function size(){
    if(!big.videoWidth) return;
    var a=big.videoWidth/big.videoHeight;
    big.style.aspectRatio=a;
    big.style.height='auto';
    big.style.width=Math.floor(Math.min(window.innerWidth*0.96, window.innerHeight*0.9*a))+'px';
  }
  big.addEventListener('loadedmetadata',size);
  window.addEventListener('resize',size);
  function close(){big.pause();big.removeAttribute('src');big.load();if(dlg.open)dlg.close();}
  dlg.querySelector('.close').addEventListener('click',close);
  dlg.addEventListener('click',function(e){if(e.target===dlg)close();});
  dlg.addEventListener('cancel',function(){big.pause();});
  document.querySelectorAll('.cell .expand').forEach(function(b){
    b.addEventListener('click',function(){
      var v=b.parentNode.querySelector('video');var t=v.currentTime;v.pause();
      big.src=v.getAttribute('src');
      big.addEventListener('loadedmetadata',function f(){big.currentTime=t;big.removeEventListener('loadedmetadata',f);});
      dlg.showModal();big.play&&big.play().catch(function(){});
    });
  });
})();
</script>"""
    return '<div class="grid">' + cells + '</div>' + js

proj("olla-via", "OLLA/VIA", "OLLA/VIA",
 """<p class="tag">audio live, AV act</p>
<ul class="social">
<li><a href="https://www.instagram.com/heretic_yo/" target="_blank" rel="noopener">Instagram</a></li>
<li><a href="https://www.facebook.com/jianniollavia" target="_blank" rel="noopener">Facebook</a></li>
<li><a href="https://www.youtube.com/@JiannisPapadakis" target="_blank" rel="noopener">YouTube</a></li>
</ul>
@@GRID@@
<iframe class="sc" title="OLLA/VIA on SoundCloud" loading="lazy" height="300" src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/olla_via&color=%23888888&visual=false"></iframe>
<ul class="social">
<li><a href="https://soundcloud.com/olla_via" target="_blank" rel="noopener">SoundCloud</a></li>
<li><a href="https://ollavia.bandcamp.com/" target="_blank" rel="noopener">Bandcamp</a></li>
</ul>
<p class="kw">DEVELOPED BY DUMASTAR</p>""".replace("@@GRID@@", grid()))

proj("the-habit-of-being-alone", "THE HABIT", "THE HABIT OF BEING ALONE<br><small>A/V Installation at 15th AudioVisual Arts Festival 2022, Corfu</small>",
 "<p>An interactive video installation using Pure Data/GEM and Arduino tools.</p>" + video("the_habit_of_being_alone.mp4","The Habit of Being Alone"))

proj("air-guitar", "AIR GUITAR", "AIR Guitar A/V Installation 2020",
 "<p>Performative A/V Installation</p>" + video("air_guitar.mp4","AIR Guitar"))

proj("am-fm-feedback-loop-antennas", "AM/FM FEEDBACK LOOP ANTENNAS",
 "AM/FM receivers/transmitters feedback loop antennas installation at Dafni 2025",
 f"""<p>An A/V Installation which was part of "I alepou tha ksanarthei" site specific performance by 'Kosmoi apo gala' theater ensemble</p>
{img("dafni_a8.jpg","AM/FM feedback loop antennas, Dafni")}
{video("av_installation_dafni_wip.mp4","A/V installation at Dafni (work in progress)")}""")

proj("rave-upon-rave", "raveUpon Rave", "raveUpon_Rave 2024",
 f"""<p>"rave_uponRAVE" is an experimental digital sound work that merges the intense energy of rave culture with legendary 'acid-house' basslines, using new electronic sound analysis and transformation tools along with neural network models. This project utilizes the RAVE (Realtime Audio Variational autoEncoder) model developed at IRCAM Paris, trained on a freely licensed audio dataset of 'acid-house' bassline samples. Implemented in Python, the model integrates with Pure Data software, leveraging the 'acids-ircam' [nn_tilde] decoder for real-time sound processing, generation, and dynamic sound coloring. The presentation of 'rave_uponRAVE' involves a Pure Data patch where the [nn_tilde] decoder processes audio signals in real time, generated by modifying random raw files (databending) from the hard disk. The model employs various algorithmic techniques to explore and generate acid-house patterns within latent space. By experimenting with these techniques, the project explores how neural networks can enhance and process audio data. Combining iconic acid-house sounds with neural network technology offers a new interpretation of familiar sonic elements, blending nostalgia with innovative processing techniques.</p>
<p>RAVE: <a href="https://github.com/acids-ircam/RAVE">github.com/acids-ircam/RAVE</a> · <a href="https://forum.ircam.fr/collections/detail/rave/">forum.ircam.fr/collections/detail/rave</a><br>nn_tilde: <a href="https://github.com/acids-ircam/nn_tilde">github.com/acids-ircam/nn_tilde</a></p>
{video("rave_uponRAVE.mp4","raveUpon_Rave")}""")

proj("it-is-what-it-is", "It is what it is", "It is what it is - 2023",
 """<blockquote class="quote"><p>‘The body and its sensory membranes have not simply become a hyper-stimulated field of unconscious seduction and acceptance of messages from the media industry, but vital fields in the ongoing maintenance of the self as a point of circulation.’</p><cite>Howard Slater</cite></blockquote>
<p>A/V work, metalsheet, 10Amps Solinoid, arduino, piezos</p>
@@V@@""".replace("@@V@@", video("lamarina_edit.mp4","It is what it is")))

# ---------- support files ----------
os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
open(os.path.join(OUT, ".nojekyll"), "w").write("")
with open(os.path.join(OUT, "download_images.sh"), "w") as f:
    f.write("#!/usr/bin/env bash\n# Run once on your own computer: downloads the original images from your Wix site.\nset -e\ncd \"$(dirname \"$0\")\"\nmkdir -p images\n")
    for local, wix in IMAGES.items():
        f.write(f'[ -f "images/{local}" ] || curl -fL -o "images/{local}" "{W}{wix}"\n')
    f.write('echo "Done."\n')
os.chmod(os.path.join(OUT, "download_images.sh"), 0o755)
print("built")
