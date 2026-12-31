from lib import *
from pages_course import PRICE

# ---------- Education overview ----------
e = head('Learn | AI Education for Beginners | LearnTAV',
         'AI education from LearnTAV. Start with Vibe Coding 101, a free video course on Claude, ChatGPT and Gemini.',
         'education/', 1)
e += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <h1 class="page-title">Learn to build real things with AI.</h1>
                <p class="page-description">Short, practical videos for beginners. No coding experience required.</p>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="programs-title">
        <div class="container">
            <div class="section-head">
                <h2 class="h2" id="programs-title">Vibe Coding 101</h2>
                <p class="lead">A free video course. Watch the intro, choose Claude, ChatGPT or Gemini, and learn to use it for three things.</p>
            </div>
            <ol class="curriculum">
                <li class="session"><div class="session-n">Skill<strong>1</strong></div><div><h3 class="h3">Coding</h3><p>Build a small app or web page, test it, and fix what breaks.</p></div></li>
                <li class="session"><div class="session-n">Skill<strong>2</strong></div><div><h3 class="h3">Social media</h3><p>Plan and write posts that sound like you.</p></div></li>
                <li class="session"><div class="session-n">Skill<strong>3</strong></div><div><h3 class="h3">Content</h3><p>Make scripts, newsletters, images and short videos.</p></div></li>
            </ol>
            <div class="btn-row" style="margin-top: var(--space-6)"><a class="btn btn-primary btn-lg" href="vibe-coding-101/index.html">Go to the course</a></div>
        </div>
    </section>

    <section class="section section-sunken" aria-labelledby="stories-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="stories-title">What learners build.</h2></div>
            <div>
                <a class="card card-link" href="../resources/blog/secondserve-tie-bootcamp/index.html">
                    <span class="pill pill-brand" style="align-self:flex-start; margin-bottom: var(--space-4)">Student story</span>
                    <h3 class="h3">Fixing food waste in a summer: building SecondServe at TiE</h3>
                    <p>Four high school students went to TiE&rsquo;s summer entrepreneurship bootcamp and came out with a working prototype that turns unsold bakery and restaurant food into cheap, fresh meals. Built with AI tools, by people with no engineering background.</p>
                    <span class="link-arrow">Read the story {ICON['arrow']}</span>
                </a>
            </div>
        </div>
    </section>

    <section class="section" aria-labelledby="why-title">
        <div class="container">
            <div class="section-head"><h2 class="h2" id="why-title">Learning takes a village.</h2></div>
            <div class="grid-4">
                <div class="card"><h3 class="h3">Build as you watch</h3><p>Every path video ends with something small to make.</p></div>
                <div class="card"><h3 class="h3">Beginner first</h3><p>Plain language, no assumed experience.</p></div>
                <div class="card"><h3 class="h3">Responsible AI</h3><p>We talk honestly about what AI gets wrong and what it costs.</p></div>
                <div class="card"><h3 class="h3">Free to watch</h3><p>No account needed. The certificate is {PRICE}, if you want it.</p></div>
            </div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Ready to start?</h2>
                <p class="cta-description">Vibe Coding 101 is free, and you can go at your own pace.</p>
                <div class="cta-actions"><a class="btn btn-white btn-lg" href="vibe-coding-101/index.html">Go to the course</a></div>
            </div>
        </div>
    </section>
'''
e += foot(1)
write('education/index.html', e)

# ---------- Case studies -> honest examples page ----------
c = head('Examples | Custom Builds & Consulting | LearnTAV',
         'Examples of what LearnTAV builds. We publish only work we can stand behind and have permission to share.',
         'consulting/case-studies/', 2)
c += f'''
    <section class="page-header">
        <div class="container">
            <div class="page-header-content">
                <h1 class="page-title">Work we can stand behind.</h1>
                <p class="page-description">We publish stories only when they are real and we have permission to share them. Client case studies will appear here as that happens.</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="proof">
                <a class="card card-link" href="../../resources/blog/secondserve-tie-bootcamp/index.html">
                    <span class="pill pill-brand" style="align-self:flex-start; margin-bottom: var(--space-4)">Student story</span>
                    <h2 class="h3">SecondServe: a food-waste prototype built at TiE</h2>
                    <p>A working prototype from four high school students, built with AI tools at a summer entrepreneurship bootcamp.</p>
                    <span class="link-arrow">Read the story {ICON['arrow']}</span>
                </a>
                <div class="card placeholder-card">
                    <h2 class="h3">Client case studies</h2>
                    <p>None published yet. We&rsquo;d rather show nothing than invent results.</p>
                    <a class="btn btn-outline" href="../app-builds/index.html">Request a Quote</a>
                </div>
            </div>
        </div>
    </section>

    <section class="cta">
        <div class="container">
            <div class="cta-content cta-band">
                <h2 class="cta-title">Have a project in mind?</h2>
                <p class="cta-description">Tell us about it and we&rsquo;ll scope it with you. Custom builds and consulting are quoted individually.</p>
                <div class="cta-actions"><a class="btn btn-white btn-lg" href="../../contact/index.html">Discuss your project</a></div>
            </div>
        </div>
    </section>
'''
c += foot(2)
write('consulting/case-studies/index.html', c)
print('ok')
