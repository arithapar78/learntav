"""Vibe Coding 101 progress page: a village where every course completion lights a window.
The numbers come from Supabase (course_progress in scripts/supabase/course-counts.sql)."""
from lib import *

PATHS = [('claude', 'Claude'), ('chatgpt', 'ChatGPT'), ('gemini', 'Gemini')]
rows = ''.join(f'''
                <li class="vp-row vp-{k}"><span class="vp-name">{n} path</span><span class="vp-track"><span class="vp-bar" data-bar="{k}"></span></span><strong data-path="{k}">&ndash;</strong></li>''' for k, n in PATHS)

h = head('Course Progress | Vibe Coding 101 | LearnTAV',
         'See how many people have completed Vibe Coding 101. Every completion lights a window in the village.',
         'education/vibe-coding-101/progress/', 3, None, '\n    <link rel="stylesheet" href="../../../assets/css/course-progress.css?v=202701012">')
h += f'''
    <section class="village" aria-labelledby="village-title">
        <div class="container village-top">
            <div>
                <h1 id="village-title">It takes a village</h1>
                <p class="village-lead">Each time someone completes Vibe Coding 101, a window lights up.</p>
            </div>
            <p class="village-count"><span class="village-number" id="total">&ndash;</span><span id="totalLabel">completions</span></p>
        </div>
        <svg id="scene" role="img" aria-label="A village at night"></svg>
    </section>

    <section class="section village-below" aria-labelledby="paths-title">
        <div class="container">
            <p class="village-caption" id="caption" aria-live="polite">Loading the numbers&hellip;</p>
            <noscript><p>This page needs JavaScript to load the numbers.</p></noscript>
            <div class="vp-grid">
                <div>
                    <h2 class="h2" id="paths-title">Paths completed</h2>
                    <ul class="vp-rows">{rows}
                    </ul>
                </div>
                <div class="vp-start">
                    <h2 class="h2">Started the course</h2>
                    <p class="vp-started" id="started">&ndash;</p>
                    <p>The course is free, and each video is under two minutes.</p>
                    <a class="btn btn-primary btn-lg" href="../index.html">Light your window</a>
                </div>
            </div>
            <p class="small muted vp-note">A completion is the two intro videos, all three videos in one path, and the final video. Someone who completes two paths lights two windows. We count browsers, not people, so these numbers are close but not exact. Counting began on January 1, 2027, and we never collect names. <a class="text-link" href="../../../legal/privacy/index.html">How we count</a></p>
        </div>
    </section>
'''
h += foot(3, '\n    <script src="../../../assets/js/course-progress.js?v=202701012" defer></script>')
write('education/vibe-coding-101/progress/index.html', h)
print('progress ok')
