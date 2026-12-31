from lib import *
from pages_course import PRICE
x = head('Learning Paths | LearnTAV','Where to start with AI. Vibe Coding 101 is a free video course with a path each for Claude, ChatGPT and Gemini.','education/paths/',2)
x += f'''
    <section class="page-header"><div class="container"><div class="page-header-content">
        <h1 class="page-title">Learning paths</h1>
        <p class="page-description">Where to start, and what&rsquo;s next.</p>
    </div></div></section>

    <section class="section"><div class="container">
        <div class="section-head"><h2 class="h2">Vibe Coding 101</h2>
        <p class="lead">Start with the two intro videos, then choose the AI tool you want to learn. Every path covers coding, social media and content.</p></div>
        <ul class="rows">
            <li><a href="../vibe-coding-101/index.html#start"><strong>Intro</strong><span>What vibe coding is, and how to ask an AI for what you want.</span>{ICON['arrow']}</a></li>
            <li><a href="../vibe-coding-101/index.html#path-claude"><strong>Claude path</strong><span>Three videos.</span>{ICON['arrow']}</a></li>
            <li><a href="../vibe-coding-101/index.html#path-chatgpt"><strong>ChatGPT path</strong><span>Three videos.</span>{ICON['arrow']}</a></li>
            <li><a href="../vibe-coding-101/index.html#path-gemini"><strong>Gemini path</strong><span>Three videos.</span>{ICON['arrow']}</a></li>
            <li><a href="../vibe-coding-101/index.html#finish"><strong>Finish</strong><span>One last video, and an optional certificate for {PRICE}.</span>{ICON['arrow']}</a></li>
        </ul>
    </div></section>
'''
x += foot(2)
write('education/paths/index.html', x)
