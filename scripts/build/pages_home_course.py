from lib import *

SESS = [
 ('Prompting Fundamentals', 'How to describe what you want so an AI assistant gives you useful results: clear goals, context, and follow-up questions.'),
 ('AI Coding Tools Setup', 'Install and configure an AI coding environment, such as Claude, Cursor or VS Code with an AI assistant, and learn to steer it.'),
 ('Direct AI to Build', 'Guide an AI assistant to build your project, then review, test and refine what it produces.'),
 ('Debug &amp; Deploy', 'Use AI to find and fix problems, and learn the fundamentals of getting a project online.'),
]

def curriculum(up_unused=None, detailed=False):
    out = []
    for i, (t, s) in enumerate(SESS, 1):
        out.append(f'''<li class="session">
                    <div class="session-n">Session<strong>{i}</strong></div>
                    <div><h3 class="h3">{t}</h3><p>{s}</p></div>
                </li>''')
    return '\n                '.join(out)

def faq(items):
    return '\n'.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in items)

FAQ_COMMON = [
 ('How big are group classes?', '<p>Group classes have a maximum of <strong>5 students</strong>. Private classes are one-on-one.</p>'),
 ('Do I need coding experience?', '<p>No. Vibe Coding 101 is designed for beginners. You learn to describe what you want, review what the AI produces, and guide it toward a working result.</p>'),
 ('How much does it cost?', '<p>The group course is <strong>$99 per person</strong> and the private course is <strong>$199 per person</strong>, each for the full four-session, four-hour course. Third-party AI subscriptions, API credits, hosting and domains are not included.</p>'),
 ('Is enrolling the same as booking?', '<p>No. Submitting the form is an enrollment inquiry. We&rsquo;ll email you to confirm scheduling and share payment details. Nothing is charged through this website.</p>'),
 ('Will I finish a deployed app?', f'<p>{COMPLETION}</p>'),
 ('Can I talk to someone first?', '<p>Yes. We offer a free, optional 15-minute introductory conversation. It&rsquo;s never required to enrol.</p>'),
]

# ======================= HOME =======================
def plant(name, line, attrs='', bug=False):
    return (f'<label class="plant{" bug" if bug else ""}"><input type="checkbox" {attrs}>'
            f'<span>{name}<small>{line}</small></span></label>')

STEPS = [
 ('Prompt', 'I want a simple app to track when I water my plants.',
  'Let&rsquo;s start small: a plant list, a last-watered date and a &ldquo;due today&rdquo; view.',
  '<div class="app app-sketch"><p class="app-title">My plants</p><p class="app-note">The plan, before any code</p>'
  '<div class="app-list">' + ''.join(f'<div class="plant"><i></i><span>{t}</span></div>' for t in ('Plant name', 'Last watered', 'Due today?')) + '</div></div>'),
 ('Set up', 'I&rsquo;ve installed the tools. Where does my app live?',
  'In a folder on your computer. I made three files. You can open any of them.',
  '<div class="app app-files"><p class="app-title">my-plants</p><p class="app-note">Your project folder</p>'
  '<ul class="app-list"><li><b>index.html</b>What&rsquo;s on the page</li><li><b>style.css</b>How it looks</li><li><b>app.js</b>What it does</li></ul></div>'),
 ('Build', 'Build it. Wait, why is the cactus due in minus 6 days?',
  'Good catch. I subtracted the dates the wrong way round. Let&rsquo;s fix that next.',
  '<div class="app" data-live><p class="app-title">My plants</p><p class="app-note" aria-live="polite">2 to water today</p><div class="app-list">'
  + plant('Basil', 'Due today', 'data-today') + plant('Fern', 'Due today', 'data-today') + plant('Cactus', 'Due in -6 days', 'data-bug', True) + '</div></div>'),
 ('Debug and deploy', 'Fix the dates, then help me put it online.',
  'Fixed, and it&rsquo;s online. Try it: tick a plant when you&rsquo;ve watered it.',
  '<div class="app" data-live><p class="app-title">My plants</p><p class="app-note" aria-live="polite">2 to water today</p><div class="app-list">'
  + plant('Basil', 'Due today', 'data-today') + plant('Fern', 'Due today', 'data-today') + plant('Cactus', 'Due in 6 days') + '</div></div>'),
]

def builder():
    last = len(STEPS)
    tabs = ''.join(
        f'<button type="button" role="tab" id="bt{n}" aria-controls="bp{n}" aria-selected="{"true" if n == last else "false"}" tabindex="{0 if n == last else -1}">'
        f'<small>Session {n}</small>{t}</button>' for n, (t, *_) in enumerate(STEPS, 1))
    panels = ''.join(f'''
                        <div class="builder-panel" role="tabpanel" id="bp{n}" aria-labelledby="bt{n}"{"" if n == last else " hidden"}>
                            <div class="builder-chat"><p class="say say-you"><b>You</b>{you}</p><p class="say say-ai"><b>AI assistant</b>{ai}</p></div>
                            {app}
                        </div>''' for n, (_, you, ai, app) in enumerate(STEPS, 1))
    return f'''<div class="builder" id="builder">
                <div class="builder-stage">
                <svg class="builder-orbit" viewBox="0 0 700 560" preserveAspectRatio="none" fill="none" aria-hidden="true" focusable="false"><path d="M452 26C590-6 694 38 690 150C686 262 600 390 470 470C566 372 632 258 628 168C624 78 556 34 452 26Z" fill="#2BE3CE"/><path d="M66 320C10 384-8 468 26 516C40 536 62 540 84 536C62 500 52 420 66 320Z" fill="#2BE3CE"/></svg>
                <div class="builder-window">
                    <div class="builder-steps" role="tablist" aria-label="How an idea becomes an app over four sessions">{tabs}</div>
                    <div class="builder-panels">{panels}
                    </div>
                </div>
                </div>
                <p class="builder-caption">An example we made up, to show how the sessions build on each other. Not a student project.</p>
            </div>'''

ld_home = '''{
      "@context": "https://schema.org",
      "@type": "EducationalOrganization",
      "name": "LearnTAV",
      "alternateName": "Learning Takes a Village",
      "description": "Practical, hands-on AI education: learn to build real things with AI.",
      "url": "https://learntav.com",
      "logo": "https://learntav.com/assets/images/logo.png",
      "sameAs": [
        "https://www.instagram.com/learntav_llc/",
        "https://www.facebook.com/profile.php?id=61593091894765",
        "https://www.youtube.com/channel/UC9ksUX7uSH0yPYjETWThdGA"
      ]
    }'''

home = head('LearnTAV | Learn to Build Real Things With AI',
            'Hands-on AI education for beginners. Vibe Coding 101 is four live one-hour sessions: $99 group or $199 private for the full course. No coding experience required.',
            '', 0, ld_home)
home += f'''
    <section class="home-hero" aria-labelledby="hero-title">
        <div class="container home-hero-grid">
            <div>
                <h1 id="hero-title">Build something real with AI.</h1>
                <p class="lead">Go from an idea to a working application with live, hands-on teaching. No coding experience required.</p>
                <div class="btn-row">
                    <a class="btn btn-on-navy btn-lg" href="education/vibe-coding-101/index.html">Explore Vibe Coding 101</a>
                    <a class="btn btn-outline btn-lg" href="#how-it-works">See how it works</a>
                </div>
                <p class="hero-fact">Four live one-hour sessions, from <strong data-cfg="pricing.group.total">$99</strong> for the full course. <span data-cfg="pricing.group.size">Up to 5 students</span> per group.</p>
            </div>
            {builder()}
        </div>
    </section>

    <section class="section" aria-labelledby="course-title" id="course">
        <div class="container course-grid">
            <div>
                <div class="section-head">
                    <h2 class="h2" id="course-title">Vibe Coding 101: four sessions, four hours</h2>
                    <p class="lead">You describe what you want, review what the AI makes, and guide it until it works. Each live hour builds on the last.</p>
                </div>
                <ol class="curriculum">
                    {curriculum()}
                </ol>
                <p class="small muted">{COMPLETION}</p>
            </div>
            <aside class="course-prices" aria-label="Course prices">
                {offer('group')}
                {offer('private')}
                <p class="small muted">Prices are per person for all four sessions. AI subscriptions, API credits, hosting and domains are extra, and some have free tiers. <a class="text-link" href="pricing/index.html">Full pricing details</a></p>
            </aside>
        </div>
    </section>

    <section class="section section-sunken" id="how-it-works" aria-labelledby="how-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="how-title">How to start</h2></div>
            <ol class="steps">
                <li class="step"><div class="step-num" aria-hidden="true">1</div><h3 class="h3">Tell us your idea</h3><p>Send an enrollment inquiry. Pick group or private and tell us what you&rsquo;d like to build. A rough idea is plenty.</p></li>
                <li class="step"><div class="step-num" aria-hidden="true">2</div><h3 class="h3">We confirm the details</h3><p>We email you to agree on times and share payment details. Nothing is charged through the website.</p></li>
                <li class="step"><div class="step-num" aria-hidden="true">3</div><h3 class="h3">Build in four live sessions</h3><p>Learn to prompt, set up your tools, direct AI to build, then debug and deploy.</p></li>
            </ol>
        </div>
    </section>

    <section class="section" aria-labelledby="products-title" id="products">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="products-title">We build with AI too</h2>
                <p class="lead">Two products of ours that you can use today.</p>
            </div>
            <div class="products">
                {product_cards('')}
            </div>
        </div>
    </section>

    <section class="section story" aria-labelledby="proof-title">
        <div class="container story-grid">
            <div>
                <h2 class="h2" id="proof-title">Four high school students built SecondServe at a summer bootcamp</h2>
                <p class="lead">They came out of TiE with a working prototype that turns unsold bakery and restaurant food into cheap, fresh meals. They built it with AI tools, without an engineering background.</p>
                <a class="btn btn-primary btn-lg" href="resources/blog/secondserve-tie-bootcamp/index.html">Read their story</a>
            </div>
            <div>
                <h3 class="h3">Your project could be next</h3>
                <p>Vibe Coding 101 is built around a hands-on project of your own. If you&rsquo;d like to share it, we can feature it here.</p>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="paths-title">
        <div class="container split">
            <h2 class="h2" id="paths-title">Other ways to start</h2>
            <ul class="rows">
                <li><a href="education/index.html"><strong>Learning programs</strong><span>Hands-on, beginner-friendly AI education led by real people.</span>{ICON['arrow']}</a></li>
                <li><a href="consulting/app-builds/index.html"><strong>Custom builds</strong><span>Need a prototype? We build it with you. Request a quote.</span>{ICON['arrow']}</a></li>
                <li><a href="resources/guides/index.html"><strong>Free guides</strong><span>Plain-language guides on getting started with AI, prompting and responsible use.</span>{ICON['arrow']}</a></li>
                <li><a href="resources/tools/index.html"><strong>Tool directory</strong><span>A curated look at AI tools for conversation, building apps, design and content.</span>{ICON['arrow']}</a></li>
            </ul>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="faq-title">
        <div class="container split">
            <h2 class="h2" id="faq-title">Questions, answered</h2>
            <div class="faq">
                {faq(FAQ_COMMON)}
            </div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Ready to build something real?</h2>
                <p class="cta-description">Send an enrollment inquiry in about two minutes. We&rsquo;ll follow up by email with scheduling and payment details.</p>
                <div class="cta-actions">
                    <a class="btn btn-white btn-lg" href="enroll/index.html">Start learning</a>
                    <a class="btn btn-outline btn-lg" href="education/vibe-coding-101/index.html">Explore Vibe Coding 101</a>
                </div>
                <p class="cta-email">Questions first? Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>. A free 15-minute intro conversation is available.</p>
            </div>
        </div>
    </section>
'''
home += foot(0, '\n    <script src="assets/js/builder.js?v=20261229"></script>')
write('index.html', home)

# ======================= COURSE =======================
ld_course = '''{
      "@context": "https://schema.org",
      "@type": "Course",
      "name": "Vibe Coding 101",
      "description": "Four live one-hour sessions teaching beginners to direct AI tools to build a real project.",
      "provider": {"@type": "Organization", "name": "LearnTAV", "sameAs": "https://learntav.com"},
      "timeRequired": "PT4H",
      "offers": [
        {"@type": "Offer", "name": "Group course", "price": "99", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Private course", "price": "199", "priceCurrency": "USD"}
      ]
    }'''
course = head('Vibe Coding 101 | Learn to Build With AI | LearnTAV',
              'Vibe Coding 101: four live one-hour sessions to learn prompting, AI coding tools, building and debugging. $99 group or $199 private. No coding experience required.',
              'education/vibe-coding-101/', 2, ld_course)
course += f'''
    <section class="hero-split hero-dark" aria-labelledby="course-title">
        <div class="container hero-split-grid">
            <div>
                <h1 id="course-title">Vibe Coding 101</h1>
                <p class="lead">Learn to direct AI tools to build a real project, even if you&rsquo;ve never written a line of code. Four live one-hour sessions, built around a hands-on project.</p>
                <div class="btn-row">
                    <a class="btn btn-white btn-lg" href="../../enroll/index.html">Request a spot</a>
                    <a class="btn btn-outline btn-lg" href="#pricing">See pricing</a>
                </div>
                <ul class="hero-pills" aria-label="Course facts">
                    <li class="pill">4 live sessions</li>
                    <li class="pill">1 hour each</li>
                    <li class="pill">Group <strong data-cfg="pricing.group.total">$99</strong> · <span data-cfg="pricing.group.size">Up to 5 students</span></li>
                    <li class="pill">Private <strong data-cfg="pricing.private.total">$199</strong></li>
                </ul>
                <p class="small" style="margin-top: var(--space-3)">Prices are per person for the full course. Free optional 15-minute intro conversation available.</p>
            </div>
            <div>
                <div class="card" style="background: rgba(255,255,255,.1); border-color: transparent">
                    <h2 class="h3" style="color:#fff; margin-bottom: var(--space-4)">The course at a glance</h2>
                    <ul class="tick-list" style="color:#fff">
                        <li style="color:#fff">4 live one-hour sessions (4 hours total)</li>
                        <li style="color:#fff">Setup guidance for your AI coding tools</li>
                        <li style="color:#fff">Prompting fundamentals</li>
                        <li style="color:#fff">Building with AI, plus debugging and deployment fundamentals</li>
                        <li style="color:#fff">A hands-on project of your own</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="who-title">
        <div class="container">
            <div class="grid-2" style="align-items:start">
                <div class="stack">
                    <h2 class="h2" id="who-title">Curious beginners who want to make something.</h2>
                    <p class="lead">&ldquo;Vibe coding&rdquo; means describing what you want in plain language, reviewing what an AI assistant produces, and guiding it until it works. You make the decisions; the AI does the typing.</p>
                    <p>It&rsquo;s a fit for students, adults changing careers, entrepreneurs, professionals and small teams, with no coding background needed.</p>
                </div>
                <div class="card">
                    <h3 class="h3">What to realistically expect</h3>
                    <ul class="tick-list">
                        <li>You&rsquo;ll understand how to prompt and steer an AI coding assistant.</li>
                        <li>You&rsquo;ll work on a real project of your own, scoped to fit four hours.</li>
                        <li>You&rsquo;ll learn how to debug with AI and the basics of deployment.</li>
                        <li>You won&rsquo;t become a professional engineer in four hours. This is a strong foundation.</li>
                    </ul>
                    <p class="small muted" style="margin-top: var(--space-4)">{COMPLETION}</p>
                </div>
            </div>
        </div>
    </section>

    <section class="section section-sunken" id="curriculum" aria-labelledby="curr-title">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="curr-title">Four live sessions, one hour each.</h2>
            </div>
            <ol class="curriculum">
                {curriculum()}
            </ol>
        </div>
    </section>

    <section class="section" id="pricing" aria-labelledby="price-title">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="price-title">Group or private. Per person, full course.</h2>
                <p class="section-description">Choose what fits how you like to learn. Prices cover all four sessions.</p>
            </div>
            <div class="price-grid">
                {price_card('group', '../../')}
                {price_card('private', '../../')}
            </div>
            <div class="table-wrap" style="margin-top: var(--space-10)">
                <table class="compare">
                    <caption class="visually-hidden">Group versus private course comparison</caption>
                    <thead><tr><th scope="col">&nbsp;</th><th scope="col">Group</th><th scope="col">Private</th></tr></thead>
                    <tbody>
                        <tr><th scope="row">Full-course price</th><td><strong data-cfg="pricing.group.total">$99</strong> per person</td><td><strong data-cfg="pricing.private.total">$199</strong> per person</td></tr>
                        <tr><th scope="row">Live sessions</th><td>4 × 1 hour</td><td>4 × 1 hour</td></tr>
                        <tr><th scope="row">Pacing</th><td>Shared with the group</td><td>Personalized, one-on-one</td></tr>
                        <tr><th scope="row">Project guidance</th><td>Hands-on project</td><td>Hands-on project with guidance tailored to you</td></tr>
                        <tr><th scope="row">Group size</th><td data-cfg="pricing.group.size">Up to 5 students</td><td>Just you</td></tr>
                    </tbody>
                </table>
            </div>
            <div style="margin-top: var(--space-8)">{COST_NOTICE}</div>
        </div>
    </section>

    <section class="section section-sunken" id="requirements" aria-labelledby="prep-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="prep-title">What you&rsquo;ll need.</h2></div>
            <div class="grid-2">
                <div class="card"><h3 class="h3">Your computer &amp; setup</h3>
                    <ul class="tick-list">
                        <li>A Mac, Windows or Chromebook computer</li>
                        <li>A reliable internet connection</li>
                        <li>An up-to-date web browser, preferably Chrome</li>
                        <li>Access to VS Code and an AI coding assistant, where supported on your device</li>
                        <li><strong>No previous coding experience required</strong></li>
                    </ul>
                </div>
                <div class="stack">
                    <div class="notice" role="note">{ICON['info']}<p><strong>About Chromebooks:</strong> Chromebooks can have compatibility limitations with desktop coding tools, and we can&rsquo;t promise every device supports the same setup. If you plan to use a Chromebook, tell us in your enrollment inquiry so we can talk through your options before you commit.</p></div>
                    <div class="notice warn" role="note">{ICON['info']}<p><strong>Accounts and costs:</strong> some AI tools require an account or paid API credits. These are <strong>not included</strong> in the course price.</p></div>
                </div>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="faq-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="faq-title">Questions about Vibe Coding 101.</h2></div>
            <div class="faq">
                {faq(FAQ_COMMON + [
                  ('Can I use a Chromebook?', '<p>Possibly, but Chromebooks may have compatibility limitations with desktop coding tools such as VS Code. We can&rsquo;t promise every device supports the same setup, so please mention your device in your inquiry.</p>'),
                  ('What tools will I use?', '<p>We work with AI coding assistants such as Claude, Cursor, and VS Code with AI extensions. Exactly which tools you use depends on your project and budget.</p>'),
                  ('What if I can&rsquo;t attend a session?', '<p>Tell us when you submit your inquiry and we&rsquo;ll talk through scheduling when we reach out.</p>'),
                ])}
            </div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Ready to build your first project?</h2>
                <p class="cta-description">Send an enrollment inquiry. It&rsquo;s not a booking or a payment. We&rsquo;ll follow up with scheduling and payment details.</p>
                <div class="cta-actions">
                    <a class="btn btn-white btn-lg" href="../../enroll/index.html?plan=group">Group · <span data-cfg="pricing.group.total">$99</span></a>
                    <a class="btn btn-outline btn-lg" href="../../enroll/index.html?plan=private">Private · <span data-cfg="pricing.private.total">$199</span></a>
                </div>
            </div>
        </div>
    </section>
'''
course += foot(2)
write('education/vibe-coding-101/index.html', course)
print('ok')
