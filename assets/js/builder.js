/* Home hero demo: one idea becomes an app across the four sessions.
   Plays through once on load, stops the moment anyone touches it, and
   does not play under reduced motion. The plant list really works. */
(function () {
    'use strict';
    var root = document.getElementById('builder');
    if (!root) return;

    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });
    var timer = null;

    function show(i, focus) {
        tabs.forEach(function (t, n) {
            var on = n === i;
            t.setAttribute('aria-selected', String(on));
            t.tabIndex = on ? 0 : -1;
            panels[n].hidden = !on;
        });
        if (focus) tabs[i].focus();
    }

    function stop() { clearTimeout(timer); timer = null; }

    tabs.forEach(function (t, i) {
        t.addEventListener('click', function () { show(i); });
        t.addEventListener('keydown', function (e) {
            var n = { ArrowRight: (i + 1) % tabs.length, ArrowLeft: (i + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 }[e.key];
            if (n === undefined) return;
            e.preventDefault();
            show(n, true);
        });
    });

    // Tick a plant: its line and the count above the list update.
    root.querySelectorAll('.app[data-live]').forEach(function (app) {
        var note = app.querySelector('.app-note');
        var boxes = Array.prototype.slice.call(app.querySelectorAll('input'));
        boxes.forEach(function (box) {
            var line = box.parentNode.querySelector('small');
            var due = line.textContent;
            box.addEventListener('change', function () {
                line.textContent = box.checked ? 'Watered today' : (box.dataset.due || due);
                box.parentNode.classList.toggle('bug', !box.checked && box.hasAttribute('data-bug'));
                var left = boxes.filter(function (b) { return !b.checked && b.hasAttribute('data-today'); }).length;
                note.textContent = left ? left + ' to water today' : 'All watered. Nice.';
            });
        });
    });

    ['pointerdown', 'keydown', 'focusin'].forEach(function (ev) { root.addEventListener(ev, stop); });

    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    show(0);
    var i = 0;
    (function next() {
        timer = setTimeout(function () { i += 1; show(i); if (i < tabs.length - 1) next(); }, 1600);
    })();
})();
