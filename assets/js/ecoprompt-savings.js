// The savings panel at the top of the EcoPrompt page: all-time combined totals, loaded
// by ecoprompt-stats.js. If they can't be loaded, or are still zero, the panel hides and the
// page starts with the side-by-side panel.
//
// Load both scripts right after the panel: it un-hides it before the first paint, so the page
// doesn't jump. Without JavaScript the panel stays hidden.
(function () {
    'use strict';

    var S = window.EcoStats;    // ecoprompt-stats.js
    var panel = document.getElementById('eco-savings');
    if (!panel || !S || !window.fetch) return;
    var $ = function (name) { return panel.querySelector('[data-eco="' + name + '"]'); };

    function render(t) {
        var saved = t.tokensSaved, original = t.originalTokens;
        var wh = t.estimatedEnergyWhSaved, ml = t.estimatedWaterMlSaved;
        [saved, original, t.prompts, wh, ml].forEach(function (n) {
            if (typeof n !== 'number' || !(n > 0)) throw new Error('no totals');
        });
        var cut = Math.min(100, Math.max(1, Math.round(saved / original * 100)));
        var goal = S.nextMilestone(saved);

        $('saved').textContent = saved.toLocaleString('en-US');
        $('trim').style.setProperty('--kept', (100 - cut) + '%');
        $('kept').textContent = (100 - cut) + '% kept';
        $('cut').textContent = cut + '% cut';
        $('prompts').textContent = t.prompts.toLocaleString('en-US');
        $('energy').textContent = S.amount(wh, 'Wh', 'kWh');
        $('energy-note').textContent = 'of electricity saved, like ' + S.bulbTime(wh) + ' of LED light';
        $('water').textContent = S.amount(ml, 'mL', 'L');
        $('water-note').textContent = ml >= S.ML_PER_CUP ? 'of water saved, about ' + S.count(S.short(ml / S.ML_PER_CUP), 'cup') : 'of water saved';
        $('goal').textContent = Math.floor(saved / goal * 100) + '% of the way to ' + goal.toLocaleString('en-US') + ' tokens';
        S.drawPlant($('plant'), saved / goal);
    }

    S.drawPlant($('plant'), 0);
    panel.hidden = false;

    S.load().then(render).catch(function () { panel.hidden = true; });
})();
