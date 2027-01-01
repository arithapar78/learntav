/* Vibe Coding 101 progress page. Draws a village with one window per completion,
   up to the next goal. Past 100, each window stands for several completions. */
(function () {
    'use strict';
    var PATHS = ['claude', 'chatgpt', 'gemini'];
    var GOALS = [10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 25000, 50000, 100000];
    var course = window.LearnTAVConfig.course;
    var $ = function (id) { return document.getElementById(id); };
    var fmt = function (n) { return n.toLocaleString('en-US'); };
    var scene = $('scene'), narrow = matchMedia('(max-width: 760px)'), shown = null;

    function svg(tag, attrs, className) {
        var n = document.createElementNS('http://www.w3.org/2000/svg', tag);
        Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
        if (className) n.setAttribute('class', className);
        scene.appendChild(n);
        return n;
    }
    // Same "random" number for the same seed, so the village never rearranges itself.
    function rand(seed) { var x = Math.sin(seed * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); }
    function goalFor(total) { return GOALS.filter(function (g) { return g > total; })[0] || Math.ceil((total + 1) / 1e5) * 1e5; }

    // Which path's color each lit window gets, mixed so no street is one color.
    function lights(t, windows, each) {
        var left = PATHS.map(function (p) { return { path: p, n: t[p], of: t[p] }; }), out = [];
        var count = t.total ? Math.max(1, Math.min(windows, Math.floor(t.total / each))) : 0;
        while (out.length < count) {
            left.sort(function (a, b) { return (b.of ? b.n / b.of : 0) - (a.of ? a.n / a.of : 0) || b.of - a.of; });
            left[0].n -= each;
            out.push(left[0].path);
        }
        return out;
    }

    function draw(t) {
        scene.innerHTML = '<defs>' + PATHS.map(function (p) {
            return '<radialGradient id="glow-' + p + '" class="v-glow-' + p + '"><stop offset=".2" stop-opacity=".55"/><stop offset="1" stop-opacity="0"/></radialGradient>';
        }).join('') + '</defs>';
        var goal = goalFor(t.total), windows = Math.min(goal, 100), lit = lights(t, windows, goal / windows);
        var W = narrow.matches ? 390 : 1280, perRow = narrow.matches ? 4 : 10;
        var houses = windows <= 10 ? 10 : windows <= 25 ? 14 : 20;
        var rows = Math.ceil(houses / perRow), floors = Math.ceil(windows / houses / 2);
        var pitch = 92 + floors * 26, sky = narrow.matches ? 50 : 70, H = sky + rows * pitch + 46;
        scene.setAttribute('viewBox', '0 0 ' + W + ' ' + H);

        for (var s = 0; s < (narrow.matches ? 16 : 46); s++) svg('circle', { cx: rand(s) * W, cy: rand(s + 90) * sky * 1.3, r: .8 + rand(s + 50) * 1.3 }, 'v-star');
        svg('circle', { cx: W * .56, cy: 30, r: 17 }, 'v-moon');

        var w = 0, order = [];   // order: windows in a shuffled order, so lights spread out
        for (var i = 0; i < windows; i++) order.push(i);
        order.sort(function (a, b) { return rand(a + 3) - rand(b + 3); });
        var colorOf = {};
        lit.forEach(function (path, n) { colorOf[order[n]] = { path: path, n: n }; });

        for (var r = 0; r < rows; r++) {
            var base = sky + (r + 1) * pitch, last = r === rows - 1;
            var inRow = Math.min(perRow, houses - r * perRow), slot = W / inRow;
            for (var h = 0; h < inRow; h++) {
                var id = r * perRow + h, mine = Math.floor(windows / houses) + (id < windows % houses ? 1 : 0);
                var wide = 62 + rand(id) * 14, tall = 34 + Math.ceil(mine / 2) * 26 + rand(id + 20) * 8;
                var x = slot * (h + .5) + (rand(id + 40) - .5) * (slot - wide) * .5 - wide / 2, top = base - tall;
                if (rand(id + 70) > .45) svg('ellipse', { cx: x + wide + 13, cy: base - 16, rx: 9, ry: 19 }, 'v-tree');
                if (rand(id + 60) > .5) svg('rect', { x: x + wide * .68, y: top - 25, width: 8, height: 22 }, 'v-roof');
                svg('rect', { x: x, y: top, width: wide, height: tall + 4 }, 'v-house ' + 'abc'[id % 3]);
                svg('path', { d: 'M' + (x - 5) + ' ' + top + 'L' + (x + wide / 2) + ' ' + (top - 26) + 'L' + (x + wide + 5) + ' ' + top + 'Z' }, 'v-roof');
                svg('path', { d: 'M' + (x + wide / 2 - 7) + ' ' + (base + 2) + 'v-15a7 7 0 0 1 14 0v15z' }, 'v-door');
                for (var k = 0; k < mine; k++, w++) {
                    var alone = k === mine - 1 && mine % 2, wx = alone ? x + wide / 2 - 7 : x + wide * (k % 2 ? .72 : .28) - 7, wy = top + 9 + Math.floor(k / 2) * 26;
                    var on = colorOf[w];
                    if (on) svg('circle', { cx: wx + 7, cy: wy + 8, r: 26, fill: 'url(#glow-' + on.path + ')', style: '--i:' + on.n / lit.length }, 'v-glow');
                    svg('rect', { x: wx, y: wy, width: 14, height: 16, rx: 1.5 }, 'v-win');
                    if (on) svg('rect', { x: wx, y: wy, width: 14, height: 16, rx: 1.5, style: '--i:' + on.n / lit.length }, 'v-lit ' + on.path);
                }
            }
            // The street. The last one is the page itself, so the village stands on it.
            var y = base - 2, g = svg('path', { d: 'M0 ' + (y + 5) + 'Q' + W * .25 + ' ' + (y - 5) + ' ' + W * .5 + ' ' + (y + 3) + 'T' + W + ' ' + y + 'V' + (last ? H : y + 16) + 'Q' + W * .5 + ' ' + (last ? H : y + 8) + ' 0 ' + (last ? H : y + 16) + 'Z' }, last ? 'v-ground' : 'v-hill');
            g.setAttribute('aria-hidden', 'true');
        }

        scene.setAttribute('aria-label', 'A village at night with ' + lit.length + ' of ' + windows + ' windows lit');
        return { goal: goal, windows: windows };
    }

    function finishedHere() {
        try {
            var counted = (JSON.parse(localStorage.getItem('vc101')) || {}).counted || {};
            return PATHS.some(function (p) { return counted['completed-' + p]; });
        } catch (e) { return false; }
    }

    function countUp(node, to) {
        if (!to || document.hidden || matchMedia('(prefers-reduced-motion: reduce)').matches) { node.textContent = fmt(to); return; }
        var start = performance.now();
        (function step(now) {
            var p = Math.min(Math.max((now - start) / 900, 0), 1);
            node.textContent = fmt(Math.round(to * (1 - Math.pow(1 - p, 3))));
            if (p < 1) requestAnimationFrame(step);
        })(start);
    }

    function render(t) {
        ['started'].concat(PATHS).forEach(function (k) { if (typeof t[k] !== 'number' || !(t[k] >= 0)) throw new Error('unexpected answer'); });
        t.total = t.claude + t.chatgpt + t.gemini;
        shown = t;
        var v = draw(t), most = Math.max(t.claude, t.chatgpt, t.gemini, 1);
        countUp($('total'), t.total);
        $('totalLabel').textContent = t.total === 1 ? 'completion' : 'completions';
        $('started').textContent = fmt(t.started);
        PATHS.forEach(function (p) {
            document.querySelector('[data-path="' + p + '"]').textContent = fmt(t[p]);
            document.querySelector('[data-bar="' + p + '"]').style.width = t[p] / most * 100 + '%';
        });
        $('caption').textContent = !t.total ? 'Every window is dark. The first one could be yours.' :
            (finishedHere() ? 'One of these lights is yours. ' : '') + (v.goal - t.total === 1 ? 'One more completion' : fmt(v.goal - t.total) + ' more completions') + ' and the village grows.' +
            (v.goal > v.windows ? ' Each window is ' + fmt(v.goal / v.windows) + ' completions.' : '');
    }

    draw({ total: 0, claude: 0, chatgpt: 0, gemini: 0 });
    narrow.addEventListener('change', function () { draw(shown || { total: 0, claude: 0, chatgpt: 0, gemini: 0 }); });
    fetch(course.counter.url + '/rest/v1/rpc/course_progress', {
        method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer',
        headers: { 'Content-Type': 'application/json', apikey: course.counter.key },
        body: JSON.stringify({ p_course: course.slug })
    }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(render).catch(function () {
        $('caption').textContent = 'We couldn’t load the numbers. Please try again in a minute.';
    });
})();
