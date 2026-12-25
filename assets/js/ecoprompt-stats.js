// Shared by the savings panel on the EcoPrompt page (ecoprompt-savings.js) and the
// analytics page (ecoprompt-analytics.js): the request for EcoPrompt's combined numbers,
// everyday comparisons and the plant.
//
// The numbers come from the public getPublicTotals function (functions/public-totals.js
// in the ecoprompt repo). No key, and nothing about single people comes back.
window.EcoStats = (function () {
    'use strict';

    // Browsers keep an answer for an hour. Raise v when the function's answer gets new fields.
    var ENDPOINT = 'https://us-east1-ecoprompt-analytics.cloudfunctions.net/getPublicTotals?v=2';
    var TIMEOUT_MS = 10000;     // the function can need a few seconds to wake up
    var LED_BULB_W = 6;         // same bulb as the extension and desktop app
    var ML_PER_CUP = 237;       // US cup

    function load() {
        var ctl = typeof AbortController === 'function' ? new AbortController() : null;
        var timer = ctl && setTimeout(function () { ctl.abort(); }, TIMEOUT_MS);
        var done = function () { clearTimeout(timer); };
        var answer = fetch(ENDPOINT, { signal: ctl ? ctl.signal : undefined })
            .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
        answer.then(done, done);
        return answer;
    }

    // Two significant digits: 0.018, 1.7, 34, 1,250.
    function short(n) { return n >= 10 ? Math.round(n).toLocaleString('en-US') : String(Number(n.toPrecision(2))); }
    function amount(n, unit, bigUnit) { return n >= 1000 ? short(n / 1000) + ' ' + bigUnit : short(n) + ' ' + unit; }
    function count(text, one) { return text + ' ' + one + (text === '1' ? '' : 's'); }
    function bulbTime(wh) {
        var minutes = wh / LED_BULB_W * 60;
        if (minutes < 1) return 'under a minute';
        return minutes < 90 ? count(short(minutes), 'minute') : count(short(minutes / 60), 'hour');
    }

    // The plant, as in EcoPrompt's private dashboard (admin-dashboard/dashboard.js):
    // 24 leaves, filled in by progress to the next milestone.
    var LEAF = 'M0 0C-1-16 9-30 34-31C35-12 22 1 0 0Z';
    var BRANCHES = [ // start, control, end; leaves sit along each curve
        { p: [[160, 284], [152, 170], [166, 52]], leaves: 10, from: 0.24 },
        { p: [[157, 214], [112, 200], [56, 132]], leaves: 7, from: 0.36 },
        { p: [[158, 178], [210, 170], [264, 104]], leaves: 7, from: 0.36 }
    ];

    function nextMilestone(n) {
        for (var base = 1000; ; base *= 10) {
            for (var i = 0, steps = [1, 2.5, 5]; i < 3; i++) if (base * steps[i] > n) return base * steps[i];
        }
    }

    function drawPlant(svg, share) {
        var leaves = [];
        var stems = BRANCHES.map(function (branch) {
            var a = branch.p[0], c = branch.p[1], b = branch.p[2], n = branch.leaves;
            for (var k = 0; k < n; k++) {
                var t = branch.from + (1 - branch.from) * k / (n - 1);
                var at = function (i) { return (1 - t) * (1 - t) * a[i] + 2 * t * (1 - t) * c[i] + t * t * b[i]; };
                var slope = function (i) { return 2 * (1 - t) * (c[i] - a[i]) + 2 * t * (b[i] - c[i]); };
                var heading = Math.atan2(slope(1), slope(0)) * 180 / Math.PI + 90;
                var side = k === n - 1 ? 0 : k % 2 ? 1 : -1;
                // LEAF points up and right at about 42 degrees; mirror it for the left side.
                var turn = side === 0 ? heading - 42 : heading + side * 14;
                leaves.push({ y: at(1), tf: 'translate(' + at(0).toFixed(1) + ' ' + at(1).toFixed(1) + ') rotate(' + turn.toFixed(1) + ') scale(' + (side < 0 ? -1 : 1) + ' 1)' });
            }
            return '<path class="stem" d="M' + a + 'Q' + c + ' ' + b + '"/>';
        });
        leaves.sort(function (x, y) { return y.y - x.y; }); // fills from the ground up
        var lit = Math.floor(share * leaves.length);
        // Only numbers and constants from this file go into this markup.
        svg.innerHTML =
            '<defs><linearGradient id="ecoLeafFill" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="var(--leaf-base)"/><stop offset="1" stop-color="var(--leaf-tip)"/></linearGradient></defs>' +
            '<path class="ground" d="M60 285H260"/>' + stems.join('') +
            leaves.map(function (l, i) { return '<g transform="' + l.tf + '"><path class="leaf' + (i < lit ? ' lit' : '') + '" style="--i:' + i + '" d="' + LEAF + '"/></g>'; }).join('');
    }

    return { load: load, short: short, amount: amount, count: count, bulbTime: bulbTime, ML_PER_CUP: ML_PER_CUP, nextMilestone: nextMilestone, drawPlant: drawPlant };
})();
