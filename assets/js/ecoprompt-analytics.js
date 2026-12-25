// EcoPrompt's analytics page (ai-tools/power-tracker/analytics/). The public version of
// admin-dashboard/ in the ecoprompt repo: same design, no key, no numbers about single
// people. Needs ecoprompt-stats.js first.
//
// The server leaves out every day, month, app and action with fewer than `minPeople`
// people, so a gap in a chart means "none, or too few to show", never zero.
(function () {
    'use strict';

    var S = window.EcoStats;
    var PLATFORMS = {
        EcoPrompt: 'Browser extension', 'desktop-mac': 'Desktop (macOS)', 'desktop-windows': 'Desktop (Windows)',
        'desktop-linux': 'Desktop (Linux)', ios: 'iOS', android: 'Android', unknown: 'Unknown'
    };
    var ACTIONS = { optimize: 'Optimize', insert: 'Insert' };

    var $ = function (id) { return document.getElementById(id); };
    var fmt = function (n) { return Number(n).toLocaleString('en-US'); };
    var compact = function (n) { return Number(n).toLocaleString('en-US', { notation: 'compact', maximumFractionDigits: 1 }); };
    var plural = function (n, one) { return S.count(fmt(n), one); };
    var setText = function (id, text) { $(id).textContent = text; };

    // Everything from the server goes in as text, never as HTML.
    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text != null) node.textContent = text;
        return node;
    }

    function countUp(node, to) {
        if (matchMedia('(prefers-reduced-motion: reduce)').matches || document.hidden) { node.textContent = fmt(to); return; }
        var start = performance.now();
        (function step(now) {
            var t = Math.min(Math.max((now - start) / 800, 0), 1);
            node.textContent = fmt(Math.round(to * (1 - Math.pow(1 - t, 3))));
            if (t < 1) requestAnimationFrame(step);
        })(start);
    }

    function render(t) {
        var saved = t.tokensSaved, original = t.originalTokens, prompts = t.prompts;
        var wh = t.estimatedEnergyWhSaved, ml = t.estimatedWaterMlSaved;
        [saved, original, prompts, wh, ml].forEach(function (n) {
            if (typeof n !== 'number' || !(n >= 0)) throw new Error('unexpected answer');
        });
        var cut = original ? saved / original * 100 : 0;
        var goal = S.nextMilestone(saved);

        countUp($('val-tokensSaved'), saved);
        setText('sub-headline', 'All time');
        $('heroTrim').style.setProperty('--kept', (100 - cut) + '%');
        setText('val-originalTokens', fmt(original));
        setText('val-optimizedTokens', fmt(original - saved));
        setText('val-cutTokens', fmt(saved));
        $('heroDetail').classList.toggle('ea-hidden', !original);
        S.drawPlant($('plant'), saved / goal);
        setText('plantCaption', saved ? Math.floor(saved / goal * 100) + '% of the way to ' + fmt(goal) + ' tokens' : '');

        setText('val-prompts', fmt(prompts));
        setText('val-perPrompt', prompts ? fmt(Math.round(saved / prompts)) : '0');
        setText('val-reduction', cut.toFixed(1).replace('.0', '') + '%');
        setText('val-energy', S.amount(wh, 'Wh', 'kWh'));
        setText('sub-energy', wh > 0 ? 'Like ' + S.bulbTime(wh) + ' of LED light' : '');
        setText('val-water', S.amount(ml, 'mL', 'L'));
        setText('sub-water', ml >= S.ML_PER_CUP ? 'About ' + S.count(S.short(ml / S.ML_PER_CUP), 'cup') : '');

        // An older server answer has no groups yet; the charts then say there is nothing to show.
        // With few people using EcoPrompt, no single day may qualify; the card comes back by itself.
        $('dailyCard').classList.toggle('ea-hidden', !(t.days || []).length);
        renderColumns('chartDailyTrend', fillDays(t.days || []), { name: dayName, axisName: dayName, every: 5, unit: 'Day' });
        renderColumns('chartMonthlyTrend', fillMonths(t.months || []), { name: monthName, axisName: monthShort, every: 2, unit: 'Month' });
        renderSplit('chartPlatform', t.platforms || [], PLATFORMS);
        renderSplit('chartAction', t.actions || [], ACTIONS);
    }

    // ── Time series ─────────────────────────────────────────────────────
    var utc = function (iso, opts) { opts.timeZone = 'UTC'; return new Date(iso).toLocaleDateString('en-US', opts); };
    var dayName = function (d) { return utc(d + 'T00:00:00Z', { month: 'short', day: 'numeric' }); };
    var monthName = function (m) { return utc(m + '-01T00:00:00Z', { month: 'long', year: 'numeric' }); };
    var monthShort = function (m) { return utc(m + '-01T00:00:00Z', { month: 'short' }); };

    // Every day or month up to now, with a gap where the server sent nothing.
    function fill(rows, count, keyFor) {
        var byKey = {};
        rows.forEach(function (r) { byKey[r.name] = r; });
        return Array.from({ length: count }, function (_, i) {
            var key = keyFor(count - 1 - i), r = byKey[key];
            return { key: key, shown: !!r, tokens: r ? r.tokensSaved : 0, prompts: r ? r.prompts : 0 };
        });
    }
    var now = new Date();
    function fillDays(rows) {
        return fill(rows, 31, function (back) { return new Date(now - back * 864e5).toISOString().slice(0, 10); });
    }
    function fillMonths(rows) {
        return fill(rows, 12, function (back) { return new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth() - back, 1)).toISOString().slice(0, 7); });
    }

    // A clean tick step (1, 2 or 5 times a power of ten) giving at most 4 gridlines.
    function tickStep(max) {
        var raw = Math.max(max, 4) / 4;
        var pow = Math.pow(10, Math.floor(Math.log10(raw)));
        return [1, 2, 5, 10].filter(function (m) { return m * pow >= raw; })[0] * pow;
    }

    var tip = $('tip');
    function showTip(row, name, rect) {
        tip.replaceChildren(el('b', '', row.shown ? plural(row.tokens, 'token') : 'Not shown'),
            name(row.key) + (row.shown ? ', ' + plural(row.prompts, 'prompt') : ''));
        tip.classList.remove('ea-hidden');
        var half = tip.offsetWidth / 2 + 8;
        tip.style.left = Math.min(Math.max(rect.left + rect.width / 2, half), innerWidth - half) + 'px';
        tip.style.top = rect.top + 'px';
    }

    function renderColumns(id, rows, opts) {
        var box = $(id), unit = opts.unit.toLowerCase();
        box.replaceChildren();
        if (!rows.some(function (r) { return r.shown; })) {
            box.append(el('p', 'ea-empty', 'Nothing to show yet. A ' + unit + ' appears here once at least 3 people have saved tokens in it.'));
            return;
        }
        var max = Math.max.apply(null, rows.map(function (r) { return r.tokens; }));
        var step = tickStep(max), top = Math.ceil(max / step) * step;
        var bestIndex = rows.findIndex(function (r) { return r.tokens === max; });

        var plot = el('div', 'ea-plot');
        plot.tabIndex = 0;
        plot.setAttribute('role', 'group');
        plot.setAttribute('aria-label', 'Tokens saved by ' + unit + '. Use the left and right arrow keys, or open the table below.');
        for (var v = step; v <= top; v += step) {
            var line = el('div', 'ea-grid-line');
            line.style.bottom = v / top * 100 + '%';
            line.append(el('span', '', compact(v)));
            plot.append(line);
        }

        var cols = rows.map(function (row, i) {
            var col = el('div', 'ea-col');
            var bar = el('div', 'ea-bar' + (i === bestIndex ? ' ea-best' : ''));
            bar.style.height = row.tokens / top * 100 + '%';
            bar.style.setProperty('--i', i);
            col.append(bar);
            if (i === bestIndex) {
                var tag = el('span', 'ea-best-tag', 'Best: ' + fmt(max));
                tag.style.bottom = max / top * 100 + '%';
                col.append(tag);
            }
            if ((rows.length - 1 - i) % opts.every === 0) col.append(el('span', 'ea-x-label', opts.axisName(row.key)));
            col.addEventListener('pointerenter', function () { select(i); });
            plot.append(col);
            return col;
        });

        var on = -1;
        function select(i) {
            if (cols[on]) cols[on].classList.remove('ea-on');
            on = i;
            if (i < 0) { tip.classList.add('ea-hidden'); return; }
            cols[i].classList.add('ea-on');
            var slot = cols[i].getBoundingClientRect();
            showTip(rows[i], opts.name, { left: slot.left, width: slot.width, top: slot.bottom - rows[i].tokens / top * slot.height });
        }
        plot.addEventListener('pointerleave', function () { select(-1); });
        plot.addEventListener('blur', function () { select(-1); });
        plot.addEventListener('keydown', function (e) {
            var move = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
            if (!move) return;
            e.preventDefault();
            select(on < 0 ? rows.length - 1 : Math.min(Math.max(on + move, 0), rows.length - 1));
        });

        var details = el('details', 'ea-as-table'), wrap = el('div'), table = el('table');
        table.append(tableRow('th', [opts.unit, 'Tokens saved', 'Prompts']));
        rows.slice().reverse().forEach(function (r) {
            table.append(tableRow('td', [opts.name(r.key), r.shown ? fmt(r.tokens) : 'Not shown', r.shown ? fmt(r.prompts) : '']));
        });
        wrap.append(table);
        details.append(el('summary', '', 'Show as table'), wrap);
        box.append(plot, details);
    }

    function tableRow(cell, values) {
        var tr = el('tr');
        values.forEach(function (v) { tr.append(el(cell, '', v)); });
        return tr;
    }

    // ── Where it happens ────────────────────────────────────────────────
    function renderSplit(id, groups, labels) {
        var rows = groups.slice().sort(function (a, b) { return b.tokensSaved - a.tokensSaved; });
        if (!rows.length) { $(id).replaceChildren(el('p', 'ea-empty', 'Nothing to show yet.')); return; }
        $(id).replaceChildren.apply($(id), rows.map(function (r) {
            var row = el('div', 'ea-split-row'), bar = el('div', 'ea-split-fill');
            bar.style.width = r.tokensSaved / rows[0].tokensSaved * 100 + '%';
            row.append(el('span', '', labels[r.name] || r.name), bar,
                el('span', 'ea-split-val', plural(r.tokensSaved, 'token') + ', ' + plural(r.prompts, 'prompt')));
            return row;
        }));
    }

    // ── Start ───────────────────────────────────────────────────────────
    S.drawPlant($('plant'), 0);
    S.load().then(render).catch(function () {
        $('errorBanner').classList.remove('ea-hidden');
        setText('sub-headline', '');
        ['chartDailyTrend', 'chartMonthlyTrend', 'chartPlatform', 'chartAction'].forEach(function (id) { $(id).replaceChildren(); });
    });
})();
