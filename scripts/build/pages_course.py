"""Vibe Coding 101 (free video course), its certificate, Pricing, and the old
/enroll/ address, which now sends people to the course.

Lessons live in data/vibe-coding-101.json. To add a video: put the .mp4, .jpg
(poster) and .vtt (captions) in assets/video/vibe-coding-101/ under the lesson
id, set "video": true and "length": "1:20", then run build_all.py. "links" names the
products the video uses, from LINKS below. When you replace a video, change VIDEO_V."""
from lib import *

with open(os.path.join(ROOT, 'data', 'vibe-coding-101.json')) as f:
    GROUPS = {g['id']: g for g in json.load(f)['groups']}
PATHS = ['claude', 'chatgpt', 'gemini']
PRICE = '$1.99'
VIDEO_V = '?v=2'  # makes browsers fetch replaced videos again
LINKS = {  # product: [(link text, address)]; a '~' is this site's own folder
 'ecoprompt': [('EcoPrompt for Chrome', 'https://chromewebstore.google.com/detail/ecoprompt/plmljdpofjiehkgfchbadaidahedooid'), ('EcoPrompt for Mac, Windows or Linux', '~ai-tools/power-tracker/index.html#download')],
 'kleos': [('Kleos app', 'https://trophy-case-trophy-case.vercel.app')],
 'claude': [('Claude', 'https://claude.ai')],
 'chatgpt': [('ChatGPT', 'https://chatgpt.com')],
 'gemini': [('Gemini', 'https://gemini.google.com')],
}
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M8 5.5v13l11-6.5z"/></svg>'

def faq(items):
    return '\n'.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items)

FAQ = [
 ('Is the course really free?', '<p>Yes. Every video is free, and you don&rsquo;t need an account. The only thing that costs money is the optional certificate.</p>'),
 ('Do I need coding experience?', '<p>No. You describe what you want in plain English, check what the AI makes, and ask for changes.</p>'),
 ('Which path should I pick?', '<p>If you already use Claude, ChatGPT or Gemini, start with that one. The skills carry over, so there&rsquo;s no wrong choice. You can do more than one.</p>'),
 ('How do I get the certificate?', f'<p>Watch the two intro videos, all three videos in one path, and the final video. The certificate is {PRICE}. Payment isn&rsquo;t open yet, so nobody can be charged today.</p>'),
 ('Do I have to pay for the AI tools?', '<p>Claude, ChatGPT and Gemini all have free plans with limits. Some features need a paid plan, and the companies that run them set those prices. We aren&rsquo;t connected with them.</p>'),
 ('Who made the videos?', '<p>LearnTAV made them with AI. The voice you hear is computer-generated, and the videos have captions.</p>'),
 ('Is there an age limit?', '<p>Our videos are for everyone. The AI tools have their own age rules, and Claude is for adults 18 and over. If you&rsquo;re under 18, check with a parent or guardian before you sign up for any of them.</p>'),
]

# ---------- lesson card ----------
def product_links(l, up):
    items = ''.join(f'<li><a class="text-link" href="{a.replace("~", up)}">{t}</a></li>' if a[0] == '~' else
                    f'<li><a class="text-link" href="{a}" target="_blank" rel="noopener noreferrer">{t}</a></li>'
                    for k in l.get('links', []) for t, a in LINKS[k])
    return f'''
                        <div class="lesson-links"><h4>Links to products used in this video</h4><ul>{items}</ul></div>''' if items else ''

def lesson(l, n, group, up):
    lid = l['id']
    base = f'{up}assets/video/vibe-coding-101/{lid}'
    if l.get('video'):
        frame = f'''<video class="lesson-frame" controls preload="none" playsinline poster="{base}.jpg{VIDEO_V}" aria-label="{l['title']}">
                            <source src="{base}.mp4{VIDEO_V}" type="video/mp4">
                            <track kind="captions" src="{base}.vtt{VIDEO_V}" srclang="en" label="English">
                        </video>'''
        foot_ = f'<p class="lesson-meta"><span>{l["length"]}</span><button type="button" class="lesson-done" data-done="{lid}" aria-pressed="false">Mark as watched</button></p>'
    else:
        frame = f'''<div class="lesson-frame lesson-soon"><span class="lesson-num" aria-hidden="true">{"" if group == "final" else n}</span><span class="lesson-play">{PLAY}</span><span class="lesson-label">Video coming soon</span></div>'''
        foot_ = ''
    skill = f'<p class="lesson-skill">{l["skill"]}</p>' if l.get('skill') else ''
    return f'''<li class="lesson lesson-{group}" id="{lid}" data-lesson="{lid}">
                        {frame}
                        {skill}<h3 class="h3">{l['title']}</h3>
                        <p>{l['blurb']}</p>{foot_}{product_links(l, up)}
                    </li>'''

def lessons(group, up, extra=''):
    items = '\n                    '.join(lesson(l, n, group, up) for n, l in enumerate(GROUPS[group]['lessons'], 1))
    return f'<ol class="lessons{extra}">\n                    {items}\n                </ol>'

def path_tabs(up):
    tabs = ''.join(f'<button type="button" role="tab" id="tab-{p}" aria-controls="path-{p}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{GROUPS[p]["name"]}</button>' for i, p in enumerate(PATHS))
    panels = ''.join(f'''
                <section class="path-panel" id="path-{p}" aria-label="{GROUPS[p]['name']} path">
                    <h3 class="h3 path-name">{GROUPS[p]['name']} path</h3>
                    {lessons(p, up)}
                </section>''' for p in PATHS)
    return f'''<div class="paths" id="paths">
                <div class="path-tabs" role="tablist" aria-label="Choose an AI tool" hidden>{tabs}</div>{panels}
            </div>'''

# ---------- certificate ----------
SEAL = '''<svg class="cert-seal" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle cx="60" cy="60" r="58" fill="#001146"/><circle cx="60" cy="60" r="53" fill="none" stroke="#2BE3CE" stroke-width="1.5"/><circle cx="60" cy="60" r="35" fill="none" stroke="#2BE3CE" stroke-width="1"/><path id="sealArc" d="M60 60m-41 0a41 41 0 1 1 82 0a41 41 0 1 1 -82 0" fill="none"/><text fill="#fff" font-family="Gabarito,sans-serif" font-size="9.5" font-weight="700" letter-spacing="1.65"><textPath href="#sealArc" startOffset="1%">VIBE CODING 101 &#183; LEARNTAV &#183; COMPLETED &#183;</textPath></text><path d="M60 36c2.500 15 6.500 20 22 24c-15.500 4-19.500 9-22 24c-2.500-15-6.500-20-22-24c15.500-4 19.500-9 22-24z" fill="#2BE3CE"/></svg>'''

def certificate(up, name='Your Name'):
    return f'''<div class="cert-wrap"><figure class="cert" aria-label="Sample LearnTAV certificate of achievement">
                    <div class="cert-side">
                        <img src="{up}assets/images/logo-symbol-large.png" alt="" width="520" height="357">
                        <p class="cert-brand">Learn<span>TAV</span></p>
                        <p class="cert-motto">Learning Takes a Village</p>
                    </div>
                    <div class="cert-main">
                        <p class="cert-sample">Sample</p>
                        <p class="cert-title">Certificate of Achievement</p>
                        <p class="cert-small">This certificate is awarded to</p>
                        <p class="cert-name" data-cert-name>{name}</p>
                        <p class="cert-text">for completing <strong>Vibe Coding 101</strong>, with the <strong data-cert-path>Claude</strong> path, and learning to use AI for coding, social media and content.</p>
                        <dl class="cert-facts">
                            <div><dt>Date</dt><dd data-cert-date>Date completed</dd></div>
                            <div><dt>Certificate no.</dt><dd>VC101-000000</dd></div>
                            <div><dt>Awarded by</dt><dd>LearnTAV LLC</dd></div>
                        </dl>
                        {SEAL}
                    </div>
                </figure></div>'''

COURSE_CSS = '\n    <link rel="stylesheet" href="../../assets/css/course.css?v=202612313">'

# ======================= COURSE =======================
ld_course = '''{
      "@context": "https://schema.org",
      "@type": "Course",
      "name": "Vibe Coding 101",
      "description": "A free video course on using Claude, ChatGPT and Gemini for coding, social media and content.",
      "provider": {"@type": "Organization", "name": "LearnTAV", "sameAs": "https://learntav.com"},
      "isAccessibleForFree": true,
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online"},
      "offers": {"@type": "Offer", "category": "Free", "price": "0", "priceCurrency": "USD"}
    }'''
c = head('Vibe Coding 101 | Free Video Course | LearnTAV',
         'A free video course for beginners. Pick Claude, ChatGPT or Gemini, and learn to use it for coding, social media and content. Optional certificate for $1.99.',
         'education/vibe-coding-101/', 2, ld_course, COURSE_CSS)
c += f'''
    <section class="hero-split hero-dark course-hero" aria-labelledby="course-title">
        <div class="container hero-split-grid">
            <div>
                <h1 id="course-title">Vibe Coding 101</h1>
                <p class="lead">A free video course for beginners. Pick Claude, ChatGPT or Gemini, and learn to get the most out of it for coding, social media and content.</p>
                <div class="btn-row">
                    <a class="btn btn-white btn-lg" href="#start">Start here</a>
                    <a class="btn btn-outline btn-lg" href="#choose">See the paths</a>
                </div>
            </div>
            <ol class="route" aria-label="How the course works">
                <li><strong>Watch the intro</strong><span>Two short videos</span></li>
                <li><strong>Choose a path</strong><span class="route-tools"><a href="#path-claude">Claude</a><a href="#path-chatgpt">ChatGPT</a><a href="#path-gemini">Gemini</a></span></li>
                <li><strong>Finish with the final video</strong><span>Plan a project of your own</span></li>
                <li><strong>Get your certificate</strong><span>{PRICE}, only if you want it</span></li>
            </ol>
        </div>
    </section>

    <section class="section" id="start" aria-labelledby="start-title">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="start-title">Start here</h2>
                <p class="lead">Watch these two first. They&rsquo;re under two minutes each.</p>
            </div>
            {lessons('intro', '../../', ' lessons-2')}
        </div>
    </section>

    <section class="section section-sunken" id="choose" aria-labelledby="choose-title">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="choose-title">Choose your path</h2>
                <p class="lead">Three videos for each AI tool: coding, social media and content. Do one path, or all three.</p>
            </div>
            {path_tabs('../../')}
        </div>
    </section>

    <section class="section" id="finish" aria-labelledby="finish-title">
        <div class="container finish-grid">
            <div>
                <h2 class="h2" id="finish-title">Finish, and show it</h2>
                {lessons('final', '../../', ' lessons-1')}
            </div>
            <div>
                {certificate('../../')}
                <p class="cert-caption">Finish the intro, one full path and the final video to earn a certificate with your name on it, for {PRICE}.</p>
                <div class="btn-row"><a class="btn btn-primary btn-lg" href="certificate/index.html">See the certificate</a><a class="btn btn-outline btn-lg" href="progress/index.html">See who&rsquo;s finished so far</a></div>
            </div>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="faq-title">
        <div class="container split">
            <h2 class="h2" id="faq-title">Questions, answered</h2>
            <div class="faq">
                {faq(FAQ)}
            </div>
        </div>
    </section>
'''
c += foot(2, '\n    <script src="../../assets/js/course.js?v=202701011" defer></script>')
write('education/vibe-coding-101/index.html', c)

# ======================= CERTIFICATE =======================
t = head('Certificate of Achievement | Vibe Coding 101 | LearnTAV',
         'Finish Vibe Coding 101 and earn a LearnTAV certificate of achievement with your name on it. $1.99, optional.',
         'education/vibe-coding-101/certificate/', 3, None, COURSE_CSS.replace('../../', '../../../'))
t += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <h1 class="page-title">Your certificate</h1>
                <p class="page-description">For everyone who finishes Vibe Coding 101. It&rsquo;s {PRICE}, and it&rsquo;s optional. The course is free either way.</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container cert-grid">
            <div>{certificate('../../../')}</div>
            <div class="cert-form">
                <label for="cert-name">Name on the certificate</label>
                <input type="text" id="cert-name" maxlength="40" autocomplete="name" placeholder="Your Name">
                <p class="small muted">See how it will look. Your name stays in this browser.</p>
                <h2 class="h3">What you need to finish</h2>
                <ul class="need" id="need">
                    <li data-need="intro">Both intro videos</li>
                    <li data-need="path">All three videos in one path</li>
                    <li data-need="final">The final video</li>
                </ul>
                <button type="button" class="btn btn-cta btn-lg" id="payBtn" disabled>Get my certificate: {PRICE}</button>
                <p class="small muted" id="payNote">Payment isn&rsquo;t open yet, so nothing can be charged. Check back soon.</p>
                <p><a class="text-link" href="../index.html">Back to the course</a></p>
            </div>
        </div>
    </section>
'''
t += foot(3, '\n    <script src="../../../assets/js/course.js?v=202701011" defer></script>')
write('education/vibe-coding-101/certificate/index.html', t)

# ======================= PRICING =======================
p = head('Pricing | LearnTAV',
         'Vibe Coding 101 is a free video course. An optional certificate of achievement is $1.99. Custom builds are quoted individually.',
         'pricing/', 1)
p += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <h1 class="page-title">The course is free.</h1>
                <p class="page-description">Watch all of Vibe Coding 101 without paying or signing up. Pay only if you want the certificate.</p>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="plans-title">
        <div class="container">
            <h2 class="visually-hidden" id="plans-title">Course and certificate</h2>
            <div class="price-grid">
                <div class="price-card">
                    <h3 class="h3">Vibe Coding 101</h3>
                    <div class="price-amount"><span class="num">Free</span></div>
                    <p class="price-note">Every video, no account needed.</p>
                    <ul class="tick-list">
                        <li>Two intro videos</li>
                        <li>A path each for Claude, ChatGPT and Gemini</li>
                        <li>Coding, social media and content in every path</li>
                        <li>A final video to plan your own project</li>
                    </ul>
                    <a class="btn btn-primary btn-lg" href="../education/vibe-coding-101/index.html">Go to the course</a>
                </div>
                <div class="price-card">
                    <h3 class="h3">Certificate of achievement</h3>
                    <div class="price-amount"><span class="num">{PRICE}</span><span class="per">one time</span></div>
                    <p class="price-note">Optional. Payment isn&rsquo;t open yet.</p>
                    <ul class="tick-list">
                        <li>Your name and the path you finished</li>
                        <li>Awarded by LearnTAV</li>
                        <li>For learners who finish the intro, one path and the final video</li>
                    </ul>
                    <a class="btn btn-outline btn-lg" href="../education/vibe-coding-101/certificate/index.html">See the certificate</a>
                </div>
            </div>
            <p class="small muted" style="margin-top: var(--space-6)">Claude, ChatGPT and Gemini are run by other companies. They have free plans, and they set their own prices for paid ones.</p>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="custom-title">
        <div class="container">
            <div class="grid-2">
                <div class="card"><h2 class="h3" id="custom-title">Custom builds &amp; consulting</h2><p>Need a prototype or focused guidance on using AI in your work? Every project is different, so we scope it with you first. We don&rsquo;t publish fixed prices for this work.</p><a class="btn btn-outline" href="../consulting/app-builds/index.html">Request a Quote</a></div>
                <div class="card"><h2 class="h3">Free resources</h2><p>Browse our free guides, the tool directory and EcoPrompt, our free <a class="text-link" href="../ai-tools/power-tracker/index.html">Chrome extension</a> and <a class="text-link" href="../ai-tools/power-tracker/index.html">desktop app</a>.</p><a class="btn btn-outline" href="../resources/index.html">Browse free resources</a></div>
            </div>
        </div>
    </section>
'''
p += foot(1)
write('pricing/index.html', p)

# Old address, still linked from outside: send people to the course.
write('enroll/index.html', '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Vibe Coding 101 is now a free video course | LearnTAV</title>
    <meta name="robots" content="noindex">
    <link rel="canonical" href="https://learntav.com/education/vibe-coding-101/">
    <meta http-equiv="refresh" content="0; url=../education/vibe-coding-101/index.html">
</head>
<body>
    <h1>Vibe Coding 101 is now a free video course</h1>
    <p><a href="../education/vibe-coding-101/index.html">Go to the course</a></p>
</body>
</html>
''')
print('course ok')
