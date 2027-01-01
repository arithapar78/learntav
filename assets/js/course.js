/* Vibe Coding 101: path tabs, watched videos, certificate preview.
   Watched videos and the chosen path are saved in this browser only.
   The one thing that leaves it: "someone started", "someone tried the Claude
   path" and "someone finished", once each, with no name or ID. */
(function () {
    'use strict';
    var KEY = 'vc101';
    var PATHS = { claude: 'Claude', chatgpt: 'ChatGPT', gemini: 'Gemini' };
    var SKILLS = ['code', 'social', 'content'];
    var state = { watched: [], path: 'claude', counted: {} };
    try {
        var saved = JSON.parse(localStorage.getItem(KEY)) || {};
        if (Array.isArray(saved.watched)) state.watched = saved.watched;
        if (PATHS[saved.path]) state.path = saved.path;
        if (saved.counted && typeof saved.counted === 'object') state.counted = saved.counted;
    } catch (e) { /* private browsing: progress just isn't kept */ }

    function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* same */ } }
    function has(id) { return state.watched.indexOf(id) > -1; }
    function finishedPath() {
        return [state.path].concat(Object.keys(PATHS)).filter(function (p) {
            return SKILLS.every(function (s) { return has(p + '-' + s); });
        })[0];
    }

    /* ---------- anonymous count (database: scripts/supabase/course-counts.sql) ---------- */
    var counter = (window.LearnTAVConfig && window.LearnTAVConfig.course.counter) || {};
    var counting = counter.url && counter.key && /(^|\.)learntav\.com$/.test(location.hostname);
    var sending = {};
    function count(event, path) {
        var id = path ? event + '-' + path : event;
        if (!counting || state.counted[id] || sending[id]) return;
        sending[id] = true;
        fetch(counter.url + '/rest/v1/rpc/count_course', {
            method: 'POST',
            keepalive: true,
            credentials: 'omit',
            referrerPolicy: 'no-referrer',
            headers: { 'Content-Type': 'application/json', apikey: counter.key },
            body: JSON.stringify({ p_event: event, p_path: path || 'none' })
        }).then(function (r) {
            // Remember only what arrived, so a failed one is tried again next time.
            if (r.ok) { state.counted[id] = true; save(); }
        }).catch(function () { /* offline: try again next time */ }).then(function () { sending[id] = false; });
    }
    function countLesson(id) {
        count('started');
        var p = id.split('-')[0];
        if (PATHS[p]) count('path', p);
    }
    function countProgress() {
        state.watched.forEach(countLesson);
        var p = finishedPath();
        if (p && has('intro-1') && has('intro-2') && has('final')) count('finished');
    }
    countProgress();

    /* ---------- path tabs ---------- */
    var wrap = document.getElementById('paths');
    if (wrap) {
        var tabs = Array.prototype.slice.call(wrap.querySelectorAll('[role="tab"]'));
        var choose = function (path, focus) {
            tabs.forEach(function (t) {
                var on = t.id === 'tab-' + path;
                t.setAttribute('aria-selected', String(on));
                t.tabIndex = on ? 0 : -1;
                document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
                if (on && focus) t.focus();
            });
            state.path = path;
            save();
        };
        wrap.classList.add('js-paths');
        wrap.querySelector('[role="tablist"]').hidden = false;
        tabs.forEach(function (t, i) {
            var panel = document.getElementById(t.getAttribute('aria-controls'));
            panel.setAttribute('role', 'tabpanel');
            panel.setAttribute('aria-labelledby', t.id);
            t.addEventListener('click', function () { choose(t.id.slice(4)); });
            t.addEventListener('keydown', function (e) {
                var n = { ArrowRight: (i + 1) % tabs.length, ArrowLeft: (i + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 }[e.key];
                if (n === undefined) return;
                e.preventDefault();
                choose(tabs[n].id.slice(4), true);
            });
        });
        var fromHash = function () {
            var p = location.hash.replace('#path-', '');
            if (!PATHS[p]) return false;
            choose(p);
            document.getElementById('path-' + p).scrollIntoView();
            return true;
        };
        window.addEventListener('hashchange', fromHash);
        if (!fromHash()) choose(state.path);
    }

    /* ---------- watched ---------- */
    function mark(id, on) {
        state.watched = state.watched.filter(function (x) { return x !== id; });
        if (on) state.watched.push(id);
        save();
        paint();
        countProgress();
    }
    var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-done]'));
    function paint() {
        buttons.forEach(function (b) {
            var on = has(b.dataset.done);
            b.setAttribute('aria-pressed', String(on));
            b.textContent = on ? 'Watched' : 'Mark as watched';
        });
    }
    buttons.forEach(function (b) { b.addEventListener('click', function () { mark(b.dataset.done, !has(b.dataset.done)); }); });
    document.querySelectorAll('.lesson video').forEach(function (v) {
        v.addEventListener('ended', function () { mark(v.closest('[data-lesson]').dataset.lesson, true); });
        v.addEventListener('play', function () {
            countLesson(v.closest('[data-lesson]').dataset.lesson);
            document.querySelectorAll('.lesson video').forEach(function (o) { if (o !== v) o.pause(); });
        });
    });
    paint();

    /* ---------- certificate page ---------- */
    var input = document.getElementById('cert-name');
    if (!input) return;
    var name = document.querySelector('[data-cert-name]');
    var path = finishedPath();
    var done = { intro: has('intro-1') && has('intro-2'), path: !!path, final: has('final') };
    document.querySelectorAll('[data-need]').forEach(function (li) { li.classList.toggle('done', done[li.dataset.need]); });
    document.querySelector('[data-cert-path]').textContent = PATHS[path || state.path];
    document.querySelector('[data-cert-date]').textContent = new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
    input.addEventListener('input', function () {
        var text = input.value.trim() || 'Your Name';
        name.textContent = text;
        name.classList.toggle('long', text.length > 18 && text.length <= 27);
        name.classList.toggle('longer', text.length > 27);
    });
})();
