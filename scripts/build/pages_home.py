from lib import *

from pages_course import faq, FAQ, PRICE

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
        f'<small>Step {n}</small>{t}</button>' for n, (t, *_) in enumerate(STEPS, 1))
    panels = ''.join(f'''
                        <div class="builder-panel" role="tabpanel" id="bp{n}" aria-labelledby="bt{n}"{"" if n == last else " hidden"}>
                            <div class="builder-chat"><p class="say say-you"><b>You</b>{you}</p><p class="say say-ai"><b>AI assistant</b>{ai}</p></div>
                            {app}
                        </div>''' for n, (_, you, ai, app) in enumerate(STEPS, 1))
    return f'''<div class="builder" id="builder">
                <div class="builder-stage">
                <svg class="builder-orbit" viewBox="0 0 700 560" preserveAspectRatio="none" fill="none" aria-hidden="true" focusable="false"><path d="M452 26C590-6 694 38 690 150C686 262 600 390 470 470C566 372 632 258 628 168C624 78 556 34 452 26Z" fill="#2BE3CE"/><path d="M66 320C10 384-8 468 26 516C40 536 62 540 84 536C62 500 52 420 66 320Z" fill="#2BE3CE"/></svg>
                <div class="builder-window">
                    <div class="builder-steps" role="tablist" aria-label="How an idea becomes an app in four steps">{tabs}</div>
                    <div class="builder-panels">{panels}
                    </div>
                </div>
                </div>
                <p class="builder-caption">An example we made up, to show how you go from an idea to an app. Not a student project.</p>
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
            'Learn to build with AI. Vibe Coding 101 is a free video course on Claude, ChatGPT and Gemini, for complete beginners.',
            '', 0, ld_home)
home += f'''
    <section class="home-hero" aria-labelledby="hero-title">
        <div class="container home-hero-grid">
            <div>
                <h1 id="hero-title">Build something real with AI.</h1>
                <p class="lead">Learn to use Claude, ChatGPT or Gemini to make apps, posts and videos. Our course is free, and you don&rsquo;t need to know how to code.</p>
                <div class="btn-row">
                    <a class="btn btn-on-navy btn-lg" href="education/vibe-coding-101/index.html">Explore Vibe Coding 101</a>
                    <a class="btn btn-outline btn-lg" href="#how-it-works">See how it works</a>
                </div>
                <p class="hero-fact"><strong>Free</strong> video course. Optional certificate, {PRICE}.</p>
            </div>
            {builder()}
        </div>
    </section>

    <section class="section" aria-labelledby="course-title" id="course">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="course-title">Vibe Coding 101: pick your AI, start building</h2>
                <p class="lead">You describe what you want, check what the AI makes, and ask for changes until it works. Short videos show you how. The first ones are on the way.</p>
            </div>
            <ul class="rows">
                <li><a href="education/vibe-coding-101/index.html#path-claude"><strong>Claude</strong><span>Build an app beside your chat, write posts in your own voice, and use Claude as your editor.</span>{ICON['arrow']}</a></li>
                <li><a href="education/vibe-coding-101/index.html#path-chatgpt"><strong>ChatGPT</strong><span>Make your first web page, plan a month of posts, and create images by asking.</span>{ICON['arrow']}</a></li>
                <li><a href="education/vibe-coding-101/index.html#path-gemini"><strong>Gemini</strong><span>Build in Canvas, save your best instructions, and make images and short video clips.</span>{ICON['arrow']}</a></li>
            </ul>
        </div>
    </section>

    <section class="section section-sunken" id="how-it-works" aria-labelledby="how-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="how-title">How the course works</h2></div>
            <ol class="steps">
                <li class="step"><div class="step-num" aria-hidden="true">1</div><h3 class="h3">Watch the intro</h3><p>Two short videos: what vibe coding is, and how to ask an AI for what you want.</p></li>
                <li class="step"><div class="step-num" aria-hidden="true">2</div><h3 class="h3">Choose a path</h3><p>Claude, ChatGPT or Gemini. Each has a video on coding, social media and content.</p></li>
                <li class="step"><div class="step-num" aria-hidden="true">3</div><h3 class="h3">Finish</h3><p>Plan a project of your own in the final video. If you want one, get a LearnTAV certificate for {PRICE}.</p></li>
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
                <p>The final video helps you plan a project of your own. If you&rsquo;d like to share it, email us and we can feature it here.</p>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="paths-title">
        <div class="container split">
            <h2 class="h2" id="paths-title">Other ways to start</h2>
            <ul class="rows">
                <li><a href="education/index.html"><strong>Learning programs</strong><span>Beginner-friendly videos on using AI for coding, social media and content.</span>{ICON['arrow']}</a></li>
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
                {faq(FAQ)}
            </div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Ready to build something real?</h2>
                <p class="cta-description">Vibe Coding 101 is free. No account, no sign-up.</p>
                <div class="cta-actions">
                    <a class="btn btn-white btn-lg" href="education/vibe-coding-101/index.html">Go to the course</a>
                </div>
                <p class="cta-email">Questions first? Email <a href="mailto:hello@learntav.com">hello@learntav.com</a>.</p>
            </div>
        </div>
    </section>
'''
home += foot(0, '\n    <script src="assets/js/builder.js?v=20261231"></script>')
write('index.html', home)

print('home ok')
