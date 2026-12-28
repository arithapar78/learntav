"""Products index and Kleos product page.

Add a third product: add an entry to data/products.json, copy
kleos() below as a template for its detail page, and
re-run scripts/build/build_all.py. The home page and /products/ pick the
new card up automatically.
"""
from lib import *

INSTALL_URL = 'https://trophy-case-trophy-case.vercel.app'   # live app (QR + install steps encode this)
IMG = 'assets/images/kleos/'

SVG = {
 'share': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 15V3M8 7l4-4 4 4"/><path d="M7 11H6a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-6a2 2 0 0 0-2-2h-1"/></svg>',
 'plus': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>',
 'dots': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12l5 5L20 7"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>',
 'compass': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="10"/><path d="M16 8l-2.5 5.5L8 16l2.5-5.5z"/></svg>',
 'chrome': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/><path d="M12 8h9M8.5 14l-4.5 7.8M15.5 14L11 21.8"/></svg>',
 'qr': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v1M14 20h1M18 18h3v3h-3z"/></svg>',
}

def phone(src, alt, cls='', w=780, h=1560, eager=False):
    load = 'eager' if eager else 'lazy'
    prio = ' fetchpriority="high"' if eager else ''
    return (f'<div class="phone {cls}"><img src="{{up}}{IMG}{src}" alt="{alt}" width="{w}" height="{h}" '
            f'loading="{load}" decoding="async"{prio}></div>')

STEPS = [
 ('Capture Your Wins', 'Snap a photo of a certificate, medal, program, or other achievement. Add the details manually or use AI to help fill them in.'),
 ('Discover What Matters', 'Set a goal, and let AI help rank your achievements by relevance and suggest three next steps.'),
 ('Keep Growing', 'Use Scout, your AI achievement coach, to explore opportunities, review accomplishments, and plan your next move.'),
]

FEATURES = [
 ('Achievements', 'achievements.webp', 'Kleos Achievements tab with saved achievements, search and category filters',
  'Save, organize, search, edit, and revisit achievements.',
  ['Up to five photos per achievement', 'Category filters and search', 'Works offline'], None),
 ('Scout', 'scout.webp', 'Kleos Scout tab with a chat box and a Ranked switch',
  'Chat with an AI coach that knows your goal and achievements. Switch to Ranked to see what matters most for that goal, with three suggested next steps.',
  ['Attach photos, PDFs, or text files', 'Nothing is saved or changed until you confirm'], 'AI feature: needs a Google sign-in.'),
 ('Me', 'me.webp', 'Kleos Me tab with a r\u00e9sum\u00e9 card, export button and profile checklist',
  'Your profile and r\u00e9sum\u00e9, built from what you saved.',
  ['Export a r\u00e9sum\u00e9 as a PDF', 'Polish the wording with AI, and approve every change', 'Save a profile card as an image'], 'Polish and the summary need a Google sign-in.'),
 ('Helper (beta)', 'helper.webp', 'Kleos High School Helper tab asking a few quick questions',
  'A college survey and planning help for high school students.',
  ['A college list with honest ranges, not promises', 'SAT, ACT and AP information', 'Essay feedback'], 'For ages 13 and up. Free while in beta.'),
]

BUDDY_STEPS = [
 ('Look', 'Tap &ldquo;Look for my STEAM Buddy.&rdquo; Scout reads your achievements, r\u00e9sum\u00e9 details, goal and college survey on your own phone.'),
 ('Match', 'It finds an approved buddy who likes the same things. College buddies come only from the colleges on your list.'),
 ('Talk', 'Send a message in the app and pick any wins you want to show. An adult reads every message before it is delivered.'),
]
BUDDY_PLANS = [
 ('Free', '$0', 'Scout shows you who you match with.'),
 ('Buddy', '$20/month', 'Scout finds your high school STEAM Buddy and opens a DM with them.'),
 ('College Buddy', '$50/month', 'Everything in Buddy, plus a DM with a student at a college on your list.'),
]
BUDDY_SAFETY = [
 'An adult approves every buddy before anyone can match with them.',
 'Messages with emails, phone numbers, links or usernames are blocked.',
 'Buddies never see a student&rsquo;s name, email or school.',
 'Either side can report or end a chat at any time.',
 'For ages 13 and up, and a parent has to say yes first.',
]

def buddies_section(up):
    steps = ''.join(f'<li class="step reveal"><div class="step-num" aria-hidden="true">{i}</div><h3 class="h3">{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(BUDDY_STEPS, 1))
    plans = ''.join(f'<li class="reveal"><strong>{n} <span class="plan-price">{p}</span></strong>{d}</li>' for n, p, d in BUDDY_PLANS)
    safety = ''.join(f'<li>{x}</li>' for x in BUDDY_SAFETY)
    return f'''
    <section class="section section-sunken" id="steam-buddies" aria-labelledby="buddy-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">New &middot; Opening soon</p><h2 class="h2" id="buddy-title">Meet your STEAM Buddy.</h2><p class="section-description">A STEAM Buddy is an older student who likes what you like: science, tech, engineering, art or math. They were where you are a few years ago, and can tell you what they would do next.</p></div>
            <ol class="steps">{steps}</ol>
            <div class="buddy-split">
                <figure class="hero-phone reveal">
                    {phone('match.webp', 'Kleos showing two matches: Priya, a high school student, and Theo, a college student', 'phone-lg')}
                    <figcaption class="phone-cap">Real screenshot. Priya and Theo are made-up examples.</figcaption>
                </figure>
                <div class="stack">
                    <h3 class="h3">Three plans</h3>
                    <ul class="facts facts-one">{plans}</ul>
                    <p class="small muted">These are planned prices. Paying isn&rsquo;t set up yet, and nobody is charged today.</p>
                    <h3 class="h3">How we keep it safe</h3>
                    <ul class="tick-list">{safety}</ul>
                    <h3 class="h3">Want to be one?</h3>
                    <p>High school students from grade 9 and college students can apply in the app once it opens: Buddies tab, then &ldquo;Enroll as a STEAM Buddy.&rdquo;</p>
                </div>
            </div>
        </div>
    </section>
'''

PRIVACY = [
 ('Stored on your device', 'Achievements and photos are stored locally in your browser using IndexedDB.'),
 ('No automatic cloud sync', 'There is no automatic cloud synchronization of achievements. An account stores who you are, not your achievement library.'),
 ('Photos are cleaned on save', 'Photos are resized and re-encoded when saved, which removes the original EXIF metadata (such as location).'),
 ('Back up, restore, export', 'You can back up and restore your data, and export it.'),
 ('You can delete it', 'You can delete your account, and separately delete your data stored on the device.'),
 ('AI uses a server', 'AI features are processed on a server. When you use them, the relevant information is sent for that request, for example your goal and the text of your achievements. Not everything always stays on your device.'),
 ('STEAM Buddies chats', 'What you write to a buddy is kept on our server and read by an adult. It is deleted 90 days after the last message, or sooner if you delete the chat.'),
 ('Sign-in only when needed', 'AI features and STEAM Buddies need a Google sign-in. Everything else works signed out.'),
 ('Ages 13 and up', 'People under 13 can&rsquo;t sign in.'),
]

def faq_items():
    return [
     ('What happened to Trophy Case?', '<p>It is now Kleos. Same app, same address, new name and logo. If you already use it, everything you saved is still there.</p>'),
     ('Is Kleos free?', '<p>Yes, Kleos is currently free to use. There is no subscription or checkout in the app today. The STEAM Buddies prices above are planned.</p>'),
     ('Do I need to download it from an App Store?', '<p>No. Kleos is an installable web app (a progressive web app), not an App Store or Google Play app. You open it in your phone&rsquo;s browser and add it to your Home Screen. Follow the steps above.</p>'),
     ('Does it work offline?', '<p>Core features that use your saved achievements can work without a connection once the app has loaded on your device. AI features (photo reading, Ranked, Scout and the profile summary) need an internet connection.</p>'),
     ('Where are my achievements stored?', '<p>On your device, in your browser&rsquo;s storage (IndexedDB). Our servers don&rsquo;t keep your achievement library or photos, and nothing syncs to the cloud automatically. The one exception is what you choose to write to a STEAM Buddy.</p>'),
     ('Can parents use it?', '<p>Yes. Kleos is built for students aged 13&ndash;18 and for parents who want to record a young person&rsquo;s wins. The app works without an account. AI features need a Google sign-in, and people under 13 can&rsquo;t sign in.</p>'),
     ('Do I need an account?', '<p>Not for saving, searching and organizing achievements. An account (Google sign-in) is needed only for the AI features and STEAM Buddies.</p>'),
     ('Can I export or back up my achievements?', '<p>Yes. You can create a backup file and restore it later, and export your data. The Me tab can also save a shareable profile card as an image.</p>'),
     ('What happens if I clear my browser data or change phones?', '<p>Because achievements are stored only on your device, clearing site data, uninstalling, or losing or replacing the device can erase them <strong>unless you have a backup</strong>. Make a backup file regularly, and restore it on your new phone.</p>'),
    ]

def faq_html(items):
    return '\n'.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items)

def install_panel(kind, up):
    if kind == 'iphone':
        steps = [
         ('qr', f'Scan the QR code or open <small>{INSTALL_URL}</small> in <strong>Safari</strong>.'),
         ('share', 'Tap the <strong>Share</strong> button (the square with an upward arrow).'),
         ('plus', 'Scroll down and select <strong>&ldquo;Add to Home Screen&rdquo;</strong>.'),
         ('check', 'Tap <strong>&ldquo;Add&rdquo;</strong>.'),
         ('phone', 'Open Kleos from the new Home Screen icon.'),
        ]
    else:
        steps = [
         ('chrome', f'Open <small>{INSTALL_URL}</small> in <strong>Chrome</strong>.'),
         ('dots', 'Tap the <strong>three-dot menu</strong> in the top-right corner.'),
         ('plus', 'Select <strong>&ldquo;Install app&rdquo;</strong> or <strong>&ldquo;Add to Home screen&rdquo;</strong>, depending on your device.'),
         ('check', 'Confirm by tapping <strong>&ldquo;Install&rdquo;</strong> or <strong>&ldquo;Add&rdquo;</strong>.'),
         ('phone', 'Open Kleos from your Home Screen.'),
        ]
    items = ''.join(f'<li class="install-step"><span class="n" aria-hidden="true">{i}</span><p>{t}</p><span class="ico">{SVG[ic]}</span></li>'
                    for i, (ic, t) in enumerate(steps, 1))
    note = ('<p class="small muted install-note">Menu names and icons can differ between devices and browser versions. If you don&rsquo;t see these exact labels, look for an option that adds the page to your Home Screen.</p>' if kind == 'android' else
            '<p class="small muted install-note">Use Safari for these steps. Button positions can vary slightly between iOS versions.</p>')
    label = 'iPhone' if kind == 'iphone' else 'Android'
    return (f'<div class="install-panel" role="tabpanel" id="panel-{kind}" aria-labelledby="tab-{kind}"{" hidden" if kind == "android" else ""}>'
            f'<h3 class="visually-hidden">{label} instructions</h3><ol class="install-steps">{items}</ol>{note}</div>')


def kleos():
    up = '../../'
    ld = f'''{{
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": "Kleos",
      "description": "A phone-first achievement tracker and AI-powered coach for students ages 13 to 18 and their parents.",
      "url": "https://learntav.com/products/kleos/",
      "applicationCategory": "EducationalApplication",
      "operatingSystem": "Any modern web browser (installable web app)",
      "offers": {{"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
      "publisher": {{"@type": "Organization", "name": "LearnTAV", "url": "https://learntav.com"}}
    }}'''
    h = head('Kleos | AI-Powered Achievement Tracker | LearnTAV',
             'Save your achievements, track your progress, and discover your next steps with Kleos, the AI-powered achievement tracker for students.',
             'products/kleos/', 2, ld,
             body_attrs=' class="page-product"')
    h += f'''
    <section class="hero-split" aria-labelledby="kleos-title">
        <div class="hero-bg"><div class="hero-gradient"></div><div class="hero-grid"></div></div>
        <div class="container hero-split-grid">
            <div>
                <span class="pill pill-brand" style="margin-bottom: var(--space-4)">Live Product · Installable web app</span>
                <h1 id="kleos-title">Kleos</h1>
                <p class="name-meaning name-meaning-lg"><strong lang="el">κλέος</strong> (KLEH-os) is Greek for glory you earn by what you do. In Homer&rsquo;s poems it is what heroes win with their deeds, and what people go on saying about them.</p>
                <p class="kleos-line">Every achievement. One place.</p>
                <p class="lead">From your first certificate to your biggest milestone, Kleos helps you save what you&rsquo;ve accomplished, understand what matters, and plan what comes next.</p>
                <div class="btn-row">
                    <a class="btn btn-cta btn-lg" href="#get">Get Kleos {ICON['arrow']}</a>
                    <a class="btn btn-outline btn-lg" href="#how-it-works">See How It Works</a>
                </div>
                <p class="small muted" style="margin-top: var(--space-4)">For students ages 13&ndash;18 and their parents. No App Store needed. Kleos used to be called Trophy Case. <a class="link-arrow" style="min-height:0;display:inline" href="#install">Add it to your Home Screen</a>.</p>
            </div>
            <figure class="hero-phone reveal">
                {phone('achievements.webp', 'Screenshot of the Kleos achievements timeline with saved achievements', 'phone-lg', eager=True)}
                <figcaption class="phone-cap">Real screenshot of the live app. Sample entries added for illustration.</figcaption>
            </figure>
        </div>
    </section>

    <div id="features">
    <section class="section section-sunken" id="how-it-works" aria-labelledby="how-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">How it works</p><h2 class="h2" id="how-title">Capture. Discover. Keep growing.</h2></div>
            <ol class="steps">
                {''.join(f'<li class="step reveal"><div class="step-num" aria-hidden="true">{i}</div><h3 class="h3">{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(STEPS,1))}
            </ol>
        </div>
    </section>

    <section class="section" aria-labelledby="feat-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">Four core features</p><h2 class="h2" id="feat-title">Save it, then use it.</h2><p class="section-description">Four tabs for your record. The fifth, Buddies, has its own section below.</p></div>
            <div class="grid-2">
                {''.join(f"""<article class="card feature-tile reveal"><div><span class="pill pill-brand tag">{n}</span><h3 class="h3">{d}</h3><ul class="tick-list">{''.join(f'<li>{x}</li>' for x in bullets)}</ul>{f'<p class="small muted" style="margin-top: var(--space-3)">{ai}</p>' if ai else ''}</div>{phone(img, alt, w=780, h=1560).replace('{up}', up)}</article>""" for (n, img, alt, d, bullets, ai) in FEATURES)}
            </div>
            <p class="small muted" style="text-align:center; margin-top: var(--space-6)">Screenshots are real captures of the app with sample entries.</p>
        </div>
    </section>
    </div>

{buddies_section(up)}
    <section class="section" id="privacy" aria-labelledby="priv-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">Privacy-first design</p><h2 class="h2" id="priv-title">Your achievements belong to you.</h2><p class="section-description">Here is how Kleos handles your information, in plain terms.</p></div>
            <ul class="facts">
                {''.join(f'<li class="reveal"><strong>{t}</strong>{d}</li>' for t, d in PRIVACY)}
            </ul>
            <p class="small muted" style="max-width: 760px; margin: var(--space-6) auto 0; text-align:center">No app can promise perfect privacy or security. Read the full <a class="link-arrow" style="min-height:0;display:inline" href="https://trophy-case-trophy-case.vercel.app/privacy.html" target="_blank" rel="noopener noreferrer">Kleos privacy policy</a> for details.</p>
        </div>
    </section>

    <section class="section section-sunken" id="get" aria-labelledby="get-title">
        <div class="container">
            <div class="card get-card reveal">
                <div class="stack">
                    <p class="eyebrow">Get Kleos</p>
                    <h2 class="h2" id="get-title">Your Kleos Is Ready.</h2>
                    <p class="lead">No App Store required. Add Kleos directly to your Home Screen and open it like an app.</p>
                    <div><a class="btn btn-cta btn-xl" href="{INSTALL_URL}" target="_blank" rel="noopener noreferrer">Open Kleos {ICON['arrow']}</a></div>
                    <div class="copy-row">
                        <code id="tcLink">{INSTALL_URL}</code>
                        <button type="button" class="btn btn-outline" id="copyLinkBtn" data-copy="{INSTALL_URL}">Copy link</button>
                        <span id="copyStatus" class="small muted" role="status" aria-live="polite"></span>
                    </div>
                </div>
                <div class="qr only-desktop">
                    <img src="{up}{IMG}install-qr.svg" alt="QR code that opens {INSTALL_URL} on your phone" width="200" height="200" loading="lazy">
                    <p>On a computer? Scan with your phone&rsquo;s camera.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="section" id="install" aria-labelledby="install-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">Install</p><h2 class="h2" id="install-title">Put It on Your Home Screen</h2><p class="section-description">Takes about 30 seconds. Then it opens like a normal app.</p></div>
            <div style="text-align:center">
                <div class="seg-tabs" role="tablist" aria-label="Choose your phone" id="installTabs">
                    <button type="button" role="tab" id="tab-iphone" aria-controls="panel-iphone" aria-selected="true">iPhone</button>
                    <button type="button" role="tab" id="tab-android" aria-controls="panel-android" aria-selected="false" tabindex="-1">Android</button>
                </div>
            </div>
            <div id="installPanels" style="text-align:left">
                {install_panel('iphone', up)}
                {install_panel('android', up)}
            </div>
            <div style="text-align:center; margin-top: var(--space-8)"><a class="btn btn-cta btn-lg" href="{INSTALL_URL}" target="_blank" rel="noopener noreferrer">Open Kleos</a></div>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="faq-title">
        <div class="container">
            <div class="section-head reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="faq-title">Questions about Kleos.</h2></div>
            <div class="faq">{faq_html(faq_items())}</div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Start Collecting Your Wins.</h2>
                <p class="cta-description">Built by LearnTAV, alongside <a href="{up}ai-tools/power-tracker/index.html" style="color:#fff; text-decoration:underline">EcoPrompt</a>. Real products, built with AI.</p>
                <div class="cta-actions"><a class="btn btn-white btn-lg" href="#get">Get Kleos {ICON['arrow']}</a></div>
            </div>
        </div>
    </section>
'''
    h = h.replace('{up}', up)
    h += foot(2, '\n    <script src="../../assets/js/product-page.js" defer></script>')
    write('products/kleos/index.html', h)


def old_address():
    """The page lived at /products/trophy-case/ until December 2026. Links to it keep working."""
    write('products/trophy-case/index.html', '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Trophy Case is now Kleos | LearnTAV</title>
    <meta http-equiv="refresh" content="0; url=../kleos/">
    <link rel="canonical" href="https://learntav.com/products/kleos/">
</head>
<body>
    <script>window.location.replace("../kleos/" + window.location.hash);</script>
    <p>Trophy Case is now Kleos. <a href="../kleos/">Go to the Kleos page</a>.</p>
</body>
</html>
''')


def products_index():
    up = '../'
    h = head('Products | Kleos and EcoPrompt | LearnTAV',
             'LearnTAV\'s two live products: Kleos, an AI-powered achievement tracker for students, and EcoPrompt, a Chrome extension and Mac and Windows app for AI energy awareness.',
             'products/', 1)
    h += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <span class="section-tag">Products</span>
                <h1 class="page-title">Meet What We&rsquo;ve Built</h1>
                <p class="page-description">Real products. Real problems. Built with AI.</p>
            </div>
        </div>
    </section>
    <section class="section">
        <div class="container">
            <div class="pcard-grid">
                {product_cards(up)}
            </div>
            <p class="small muted" style="text-align:center; margin-top: var(--space-8)">Want something built for you? <a class="link-arrow" style="min-height:0;display:inline" href="{up}consulting/app-builds/index.html">Request a quote</a>. Want to learn to build your own? <a class="link-arrow" style="min-height:0;display:inline" href="{up}education/vibe-coding-101/index.html">Try Vibe Coding 101</a>.</p>
        </div>
    </section>
'''
    h += foot(1)
    write('products/index.html', h)


if __name__ == '__main__':
    kleos()
    old_address()
    products_index()
    print('products ok')
