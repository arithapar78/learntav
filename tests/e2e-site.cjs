// Vibe Coding 101 (tabs, progress, certificate), the old /enroll/ address, and no analytics.
// Usage: python3 -m http.server 8765, then PLAYWRIGHT_PATH=... node tests/e2e-site.cjs
const { chromium } = require(process.env.PLAYWRIGHT_PATH || 'playwright');
const fs = require('fs');
const BASE = 'http://localhost:8765', COURSE = BASE + '/education/vibe-coding-101/', CERT = COURSE + 'certificate/';
const groups = JSON.parse(fs.readFileSync(__dirname + '/../data/vibe-coding-101.json')).groups;
const all = groups.flatMap(g => g.lessons);
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) { pass++; console.log('  ✓', m); } else { fail++; console.log('  ✗ FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const fresh = async (watched, path) => { const c = await b.newContext(); const p = await c.newPage(); if (watched) await p.addInitScript(s => localStorage.setItem('vc101', s), JSON.stringify({ watched, path })); return { c, p }; };

  console.log('1. course page');
  let { c, p } = await fresh(); await p.goto(COURSE);
  ok(await p.locator('.lesson').count() === all.length, all.length + ' lessons');
  ok(await p.locator('.lesson-soon').count() === all.filter(l => !l.video).length, 'a placeholder for every lesson without a video');
  ok(await p.locator('.lesson video').count() === all.filter(l => l.video).length, 'a player for every lesson with a video');
  ok(await p.locator('#path-claude').isVisible() && !(await p.locator('#path-gemini').isVisible()), 'one path shown at a time');
  await p.click('#tab-gemini'); ok(await p.locator('#path-gemini').isVisible() && !(await p.locator('#path-claude').isVisible()), 'choosing Gemini shows its videos');
  await p.keyboard.press('ArrowLeft'); ok(await p.locator('#path-chatgpt').isVisible(), 'arrow keys switch paths');
  await p.reload(); ok(await p.locator('#path-chatgpt').isVisible(), 'chosen path is remembered');
  await p.goto(BASE + '/'); await p.goto(COURSE + '#path-claude'); ok(await p.locator('#path-claude').isVisible(), 'a link can open a path');
  for (const l of all.filter(x => x.video)) {
    const v = p.locator(`#${l.id} video`), btn = p.locator(`[data-done="${l.id}"]`);
    const tab = p.locator('#tab-' + l.id.split('-')[0]); if (await tab.count()) await tab.click();
    const files = await v.evaluate(e => [e.poster, e.querySelector('source').src, e.querySelector('track').src]);
    for (const f of files) ok((await p.request.head(f)).ok(), 'file exists: ' + f.split('/').pop().split('?')[0]);
    await v.evaluate(e => e.dispatchEvent(new Event('ended'))); ok(await btn.getAttribute('aria-pressed') === 'true', l.id + ' marked watched when it ends');
    await btn.click(); ok(await btn.getAttribute('aria-pressed') === 'false', l.id + ' can be unmarked');
  }
  for (const l of all.filter(x => x.links)) ok(await p.locator(`#${l.id} .lesson-links h4`).count() === 1 && await p.locator(`#${l.id} .lesson-links a`).count() >= l.links.length, l.id + ' has its product links');
  await c.close();

  console.log('2. certificate');
  ({ c, p } = await fresh()); await p.goto(CERT);
  ok(await p.locator('.need .done').count() === 0, 'nothing done at first');
  ok(await p.locator('#payBtn').isDisabled() && (await p.innerText('#payNote')).includes('isn’t open yet'), 'payment is a placeholder');
  await p.fill('#cert-name', '<b>Ada</b> Lovelace'); ok(await p.innerText('.cert-name') === '<b>Ada</b> Lovelace', 'name is shown as plain text');
  await p.fill('#cert-name', 'W'.repeat(40)); ok(await p.evaluate(() => { const n = document.querySelector('.cert-text').getBoundingClientRect(), f = document.querySelector('.cert-facts').getBoundingClientRect(); return n.bottom < f.top; }), 'longest name still fits');
  ok(await p.locator('.cert-sample').isVisible(), 'marked as a sample'); await c.close();
  ({ c, p } = await fresh(['intro-1', 'intro-2', 'gemini-code', 'gemini-social', 'claude-code'], 'gemini')); await p.goto(CERT);
  ok(await p.locator('.need .done').count() === 1, 'a half-done path does not count'); await c.close();
  ({ c, p } = await fresh(['intro-1', 'intro-2', 'gemini-code', 'gemini-social', 'gemini-content', 'final'], 'claude')); await p.goto(CERT);
  ok(await p.locator('.need .done').count() === 3 && await p.innerText('[data-cert-path]') === 'Gemini', 'finished course shows the finished path'); await c.close();

  console.log('3. old address, no JavaScript, privacy');
  ({ c, p } = await fresh()); await p.goto(BASE + '/enroll/?plan=group'); await p.waitForURL('**/vibe-coding-101/index.html'); ok(true, '/enroll/ goes to the course');
  const out = []; p.on('request', r => { if (!r.url().startsWith(BASE)) out.push(r.url()); });
  for (const u of ['/', '/education/vibe-coding-101/', '/education/vibe-coding-101/certificate/', '/pricing/']) { await p.goto(BASE + u); await p.waitForTimeout(200); }
  ok(out.length === 0, 'no outside requests on course pages'); ok((await c.cookies()).length === 0, 'no cookies set'); await c.close();
  c = await b.newContext({ javaScriptEnabled: false }); p = await c.newPage(); await p.goto(COURSE); ok(await p.locator('.path-panel:visible').count() === 3, 'all paths visible without JavaScript'); await c.close();

  console.log('4. anonymous count');
  {
    const site = await chromium.launch({ args: ['--host-resolver-rules=MAP www.learntav.com 127.0.0.1'] }), LIVE = COURSE.replace('localhost', 'www.learntav.com');
    c = await site.newContext(); p = await c.newPage(); let sent = [], up = true;
    await c.route('**/site-config.js*', r => r.fulfill({ contentType: 'text/javascript', body: "window.LearnTAVConfig={course:{slug:'vibe-coding-101',counter:{url:'https://counter.test',key:'k'}}}" }));
    await c.route('https://counter.test/**', r => { if (r.request().method() === 'POST') sent.push(r.request().postData()); return r.fulfill({ status: up ? 204 : 500, headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' } }); });
    const play = id => p.evaluate(i => document.querySelector(`#${i} video`).dispatchEvent(new Event('play')), id).then(() => p.waitForTimeout(150));
    const end = id => p.evaluate(i => document.querySelector(`#${i} video`).dispatchEvent(new Event('ended')), id).then(() => p.waitForTimeout(100));
    await p.goto(LIVE); await p.waitForTimeout(150); ok(sent.length === 0, 'just opening the page counts nobody');
    up = false; await play('intro-1'); ok(sent.length === 1, 'pressing play counts a start'); up = true;
    sent = []; await play('intro-1'); await play('intro-2'); await p.reload(); await play('intro-1');
    ok(sent.join() === '{"p_course":"vibe-coding-101","p_event":"started","p_path":"none"}', 'a failed count is retried, then counted once');
    sent = []; for (const id of ['intro-1', 'intro-2', 'gemini-code', 'gemini-social', 'gemini-content', 'final']) await end(id);
    ok(sent.join('|') === '{"p_course":"vibe-coding-101","p_event":"completed","p_path":"gemini"}', 'completion counted once with its path, and nothing else sent');
    await site.close();
    ({ c, p } = await fresh()); sent = []; await c.route('**/count_course', r => { sent.push(1); r.abort(); }); await p.goto(COURSE); await play('intro-1'); ok(sent.length === 0, 'test copies of the site are not counted'); await c.close();
  }

  console.log('5. progress page');
  for (const [name, totals, width, caption, windows] of [
    ['zero', [1, 0, 0, 0], 1280, 'Every window is dark', '0 of 10'], ['one', [3, 0, 1, 0], 390, '9 more completions', '1 of 10'],
    ['nine', [30, 4, 3, 2], 390, 'One more completion', '9 of 10'], ['3,000', [9000, 2000, 1000, 0], 1280, '2,000 more completions', '60 of 100']]) {
    c = await b.newContext({ viewport: { width, height: 800 }, reducedMotion: 'reduce' }); p = await c.newPage();
    const [started, claude, chatgpt, gemini] = totals;
    await c.route('**/course_progress', r => r.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body: JSON.stringify({ started, claude, chatgpt, gemini }) }));
    await p.goto(COURSE + 'progress/'); await p.waitForFunction(() => !/Loading/.test(document.getElementById('caption').textContent));
    ok((await p.innerText('#caption')).startsWith(caption) && await p.innerText('#total') === (claude + chatgpt + gemini).toLocaleString('en-US'), name + ': right total and caption');
    ok((await p.getAttribute('#scene', 'aria-label')).includes(windows) && await p.locator('.v-lit').count() === +windows.split(' ')[0], name + ': ' + windows + ' windows lit');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), name + ': fits the screen'); await c.close();
  }
  c = await b.newContext(); p = await c.newPage(); await c.route('**/course_progress', r => r.abort()); await p.goto(COURSE + 'progress/'); await p.waitForTimeout(200);
  ok(/couldn/.test(await p.innerText('#caption')) && !/\d/.test(await p.innerText('#total')), 'no made-up number when loading fails'); await c.close();

  await b.close(); console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('ERR', e); process.exit(2); });
