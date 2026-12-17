// Check the actual U10 course controls without recording, answering, or submitting.
// Usage: node tools/verify-unit10-local.cjs <audio revision> [--live <release revision>]
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '..');
const [revision, mode, release] = process.argv.slice(2);
const live = mode === '--live';
const host = live ? 'https://sherlock-missions-pesuyw9p75offrqtdadiag.streamlit.app/'
  : `http://127.0.0.1:${process.env.SHERLOCK_PREVIEW_PORT || '8760'}/`;
const base = live ? new URL('~/+/', host) : new URL(host);
const oldRevision = '3e625677f4b80f0e7bd6e2390e54ea74b0bef6c7';
const plan = JSON.parse(fs.readFileSync(path.join(root,
  'content/drafts/4A-T1-W01-UNIT10/audio-generation-plan.json')));
const sha = value => crypto.createHash('sha256').update(value).digest('hex');
const read = file => fs.readFileSync(path.join(root, file));
const relativeSource = file => 'app/' + file + '?v=' + sha(read(file));
const raw = (file, ref) => `https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/${ref}/${file}`;
const mainFrame = page => live ? page.frameLocator('iframe[title="streamlitApp"]') : page;
const courseUrl = id => host + '?course_id=' + id;

async function checkedFetch(url, expectedSha, request) {
  let failure;
  for (let attempt = 0; attempt < 3; attempt++) {
    try {
      const response = request ? await request.get(url, { timeout: 20000 })
        : await fetch(url, { signal: AbortSignal.timeout(20000) });
      const status = request ? response.status() : response.status;
      assert.equal(status, 200, String(url));
      const bytes = request ? await response.body() : Buffer.from(await response.arrayBuffer());
      if (request) await response.dispose();
      if (expectedSha) assert.equal(sha(bytes), expectedSha, String(url));
      return bytes;
    } catch (error) { failure = error; }
  }
  throw failure;
}

async function checkAssets(request) {
  assert.equal(plan.items.length, 154);
  assert.equal(new Set(plan.items.map(item => item.path)).size, 154);
  const deadline = Date.now() + 180000;
  const sentinel = plan.items.at(-1).path;
  for (;;) {
    try {
      await checkedFetch(new URL(relativeSource(sentinel), base).href, sha(read(sentinel)), request);
      break;
    } catch (error) {
      if (!live || Date.now() >= deadline) throw error;
      await new Promise(resolve => setTimeout(resolve, 3000));
    }
  }
  let next = 0;
  const files = Array(plan.items.length);
  await Promise.all(Array.from({ length: 6 }, async () => {
    while (next < plan.items.length) {
      const index = next++;
      const file = plan.items[index].path;
      const digest = sha(read(file));
      const primary = new URL(relativeSource(file), base).href;
      const backup = raw(file, revision);
      await checkedFetch(primary, digest, request);
      if (live) await checkedFetch(backup, digest);
      files[index] = { file, sha256: digest, primary, ...(live ? { backup } : {}) };
    }
  }));
  return files;
}

async function openLesson(page, id) {
  const module = id.startsWith('L') ? 'listening' : 'speaking';
  const course = JSON.parse(read(`content/${module}/${id}.json`));
  const count = course.questions?.length ?? course.sections.reduce((total, section) => total + section.questions.length, 0);
  await page.goto(courseUrl(id), { waitUntil: 'domcontentloaded' });
  const app = mainFrame(page);
  await app.getByRole('heading', { name: new RegExp('第' + id.slice(-2) + '课') }).waitFor({ timeout: 45000 });
  assert.ok((await app.getByRole('heading').allTextContents()).some(title => title.includes(course.title)), id);
  await app.getByText(new RegExp(`共 ${count} 题`)).waitFor();
  assert.equal(await app.locator('[data-testid="stException"]').count(), 0, id);
  return { app, course, count };
}

async function play(app, file, ref, useBackup = false) {
  const frame = app.frameLocator('iframe[title*="limited_audio"]');
  const button = frame.locator('#btn');
  await frame.locator('#cnt b').waitFor({ state: 'visible', timeout: 20000 });
  const expectedLocal = relativeSource(file);
  const expectedBackup = raw(file, ref);
  const args = await button.evaluate(() => window.args);
  assert.equal(args.local_src, expectedLocal, file);
  assert.deepEqual(args.sources, [expectedBackup], file);
  await button.evaluate(node => {
    const audio = node.ownerDocument.getElementById('au');
    const started = performance.now();
    window.playbackEvidence = null;
    audio.addEventListener('playing', () => {
      window.playbackEvidence = { elapsedMs: Math.round(performance.now() - started), timeAtPlaying: audio.currentTime };
    }, { once: true });
  });
  await button.click();
  const evidence = await button.evaluate((node, expectedUsed) => new Promise((resolve, reject) => {
    const audio = node.ownerDocument.getElementById('au');
    const deadline = Date.now() + 14000;
    function check() {
      const evidence = window.playbackEvidence;
      if (evidence && window.used === expectedUsed && audio.currentTime > evidence.timeAtPlaying + 0.08) {
        return resolve({ ...evidence, currentTime: audio.currentTime, currentSrc: audio.currentSrc, used: window.used });
      }
      if (Date.now() > deadline) return reject(new Error('No media playing event with advancing time: ' + audio.currentSrc));
      setTimeout(check, 40);
    }
    check();
  }), args.used + 1);
  assert.equal(evidence.currentSrc, useBackup ? expectedBackup : new URL(expectedLocal, base).href, file);
  return { file, ...evidence };
}

async function catalogueCheck(page) {
  for (const [module, label, prefix] of [['listening', '听力练习', 'L'], ['speaking', '口语练习', 'S']]) {
    await page.goto(host + '?module=' + module, { waitUntil: 'domcontentloaded' });
    const app = mainFrame(page);
    await app.getByRole('heading', { name: new RegExp(label) }).waitFor({ timeout: 45000 });
    const deadline = Date.now() + 35000;
    let body, ids, recommended;
    do {
      body = await app.locator('body').innerText();
      ids = [...body.matchAll(new RegExp(`(${prefix}4A-T1-W01-D\\d{2}) ·`, 'g'))].map(match => match[1]);
      recommended = body.match(/当前推荐[：:]\s*([A-Z0-9-]+)/)?.[1];
      if (ids.length === 5 && ids.includes(recommended)) break;
      await new Promise(resolve => setTimeout(resolve, 250));
    } while (Date.now() < deadline);
    assert.ok(!/暂时无法读取学习进度|最近同步的学习进度/.test(body), module + ' progress read unavailable');
    assert.equal(new Set(ids).size, 5, module);
    assert.deepEqual(ids, [...ids].sort(), module);
    assert.ok(ids.includes(recommended), module);
  }
}

async function main() {
  assert.match(revision || '', /^[a-f0-9]{40}$/);
  if (live) assert.match(release || '', /^[a-f0-9]{40}$/);
  const startedAt = new Date().toISOString();
  const browser = await chromium.launch({ headless: true, executablePath: process.env.SHERLOCK_CHROMIUM_PATH });
  const pageErrors = [];
  const courses = [];
  const olderCourse = [];
  const fallbacks = [];
  try {
    const page = await browser.newPage();
    page.on('pageerror', error => pageErrors.push(String(error)));
    if (live) {
      await page.goto(host, { waitUntil: 'domcontentloaded', timeout: 60000 });
      const wake = page.getByText('Yes, get this app back up!', { exact: true });
      const frame = page.locator('iframe[title="streamlitApp"]');
      await frame.or(wake).first().waitFor({ timeout: 45000 });
      if (await wake.isVisible()) await wake.click();
      await mainFrame(page).getByRole('heading').first().waitFor({ timeout: 120000 });
    }
    const request = live ? page.request : undefined;
    const files = await checkAssets(request);
    process.stderr.write(`Verified ${files.length} ${live ? 'primary and fallback' : 'primary'} audio hashes\n`);
    if (live) await catalogueCheck(page);
    for (let day = 56; day <= 60; day++) {
      const lid = `L4A-T1-W01-D${day}`;
      const { app: listening, count: listeningCount } = await openLesson(page, lid);
      const preview = await play(listening, `static/audio/listening/${lid}/hello.mp3`, revision);
      await listening.getByRole('button', { name: '开始做题', exact: true }).click();
      await listening.getByRole('button', { name: '开始这部分', exact: true }).click();
      const first = await play(listening, `static/audio/listening/${lid}/q01.mp3`, revision);
      courses.push({ id: lid, url: courseUrl(lid), count: listeningCount, playback: [preview, first] });

      const sid = `S4A-T1-W01-D${day}`;
      const { app: speaking, count: speakingCount } = await openLesson(page, sid);
      const startButton = speaking.getByRole('button', { name: '开始练习', exact: true });
      assert.ok(await startButton.isDisabled(), sid);
      const demo = await play(speaking, `static/audio/speaking/${sid}/q01.mp3`, revision);
      assert.ok(await startButton.isDisabled(), sid);
      courses.push({ id: sid, url: courseUrl(sid), count: speakingCount, playback: [demo] });
      process.stderr.write(`Passed ${lid} and ${sid}\n`);
    }
    const oldId = 'L4A-T1-W01-D55';
    const { app } = await openLesson(page, oldId);
    olderCourse.push({ id: oldId, ...await play(app, `static/audio/listening/${oldId}/hello.mp3`, oldRevision) });
    const oldSpeaking = 'S4A-T1-W01-D55';
    const oldPage = await openLesson(page, oldSpeaking);
    await oldPage.app.frameLocator('iframe[title*="sherlock_recorder"]').locator('#mic').waitFor();
    const oldFile = `static/audio/speaking/${oldSpeaking}/q01.mp3`;
    const oldSha = sha(read(oldFile));
    await checkedFetch(new URL(relativeSource(oldFile), base).href, oldSha, request);
    if (live) await checkedFetch(raw(oldFile, oldRevision), oldSha);
    olderCourse.push({ id: oldSpeaking, count: oldPage.count, sha256: oldSha });

    if (live) {
      for (const [id, file] of [
        ['L4A-T1-W01-D56', 'static/audio/listening/L4A-T1-W01-D56/hello.mp3'],
        ['S4A-T1-W01-D60', 'static/audio/speaking/S4A-T1-W01-D60/q01.mp3'],
      ]) {
        const url = new URL(relativeSource(file), base).href;
        await page.route(url, route => route.abort());
        const { app: lesson } = await openLesson(page, id);
        fallbacks.push({ id, ...await play(lesson, file, revision, true) });
        await page.unroute(url);
      }
    }
    assert.deepEqual(pageErrors, []);
    console.log(JSON.stringify({ startedAt, verifiedAt: new Date().toISOString(), host,
      environment: `${os.type()} ${os.release()} / headless Chromium ${browser.version()}`,
      release: live ? release : null, audioRevision: revision,
      cataloguesChecked: live ? 2 : 0, courses, olderCourse, fallbacks,
      sameOriginAudioShaMatches: files.length, immutableBackupShaMatches: live ? files.length : 0,
      pageErrors: pageErrors.length, resultSubmissions: 0, recordings: 0, startedSpeakingAttempts: 0,
      files }, null, 2));
  } finally { await browser.close(); }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
