// Builds one real HTML file per public page so GitHub Pages answers 200 (not 404)
// and every page carries its own title, description, sharing preview, structured data (JSON-LD)
// and readable pre-rendered content for search engines (the app replaces it on load).
//   node scripts/build-pages.mjs
// Run after any change to index.html (for example an asset version bump) and
// whenever exams, tests or subjects are added. It also writes sitemap.xml and robots.txt.
// GitHub Pages serves /t/emt-u3 from t/emt-u3.html without a redirect.
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = 'https://test.vkvsir.com';
const SB = 'https://thrpqwnjwewhdhimmgpu.supabase.co/rest/v1/rpc/';
const KEY = 'sb_publishable_EgH3u5RbDFJPMH7svguFaQ_zuGZ2zVJ'; // public key, same as app.js
const BRAND = 'VKV Sir';
const YEAR = new Date().getFullYear();

async function rpc(fn, body = {}) {
  for (let i = 0; i < 3; i++) {
    const r = await fetch(SB + fn, { method: 'POST', headers: { apikey: KEY, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (r.ok) return r.json();
    await new Promise((z) => setTimeout(z, 1500));
  }
  throw new Error('rpc failed: ' + fn);
}
const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const clip = (s, n) => { s = String(s || '').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s\S*$/, '') + '…' : s; };
const fmt = (n) => Number(n || 0).toLocaleString('en-IN');
const round = (n) => n >= 1000 ? fmt(Math.floor(n / 100) * 100) + '+' : n >= 100 ? fmt(Math.floor(n / 10) * 10) + '+' : String(n);

const ORG = { '@type': 'EducationalOrganization', '@id': 'https://www.vkvsir.com/#org', name: 'VKV Sir', alternateName: ['VKV Sir Test Lab', 'VKV', 'vkvsir', 'vkvsir.com'],
  url: 'https://www.vkvsir.com', logo: SITE + '/icon-512.png', founder: { '@type': 'Person', name: 'Vinod Verma', alternateName: 'VKV Sir' }, sameAs: [SITE] };
const crumbs = (list) => ({ '@type': 'BreadcrumbList', itemListElement: list.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c[0], item: SITE + c[1] })) });
const nav = '<nav class="seo-nav"><a href="/">Home</a> · <a href="/practice">Practice</a> · <a href="/test">Mock tests</a> · <a href="/exams">Exams</a> · <a href="/career">Job prep</a> · <a href="/resume">ATS resume</a> · <a href="/leaderboard">Leaderboard</a></nav>';

const base = readFileSync(join(ROOT, 'index.html'), 'utf8')
  .replace(/<main id="view" class="view" tabindex="-1">[\s\S]*?<\/main>/, '<main id="view" class="view" tabindex="-1"></main>')
  .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>\s*/, '');
function page(path, title, desc, body, ld) {
  const url = SITE + path;
  const full = title.includes(BRAND) ? title : `${title} | ${BRAND}`;
  let h = base
    .replace(/<title>[^<]*<\/title>/, `<title>${esc(full)}</title>`)
    .replace(/<meta name="description" content="[^"]*">/, `<meta name="description" content="${esc(desc)}">`)
    .replace(/<meta property="og:title" content="[^"]*">/, `<meta property="og:title" content="${esc(full)}">`)
    .replace(/<meta property="og:description" content="[^"]*">/, `<meta property="og:description" content="${esc(desc)}">`)
    .replace(/<meta name="twitter:title" content="[^"]*">/, `<meta name="twitter:title" content="${esc(full)}">`)
    .replace(/<meta name="twitter:description" content="[^"]*">/, `<meta name="twitter:description" content="${esc(desc)}">`);
  h = h.replace(/<link rel="canonical"[^>]*>\s*/, '').replace('</title>', `</title>\n<link rel="canonical" href="${url}">`);
  h = h.replace(/<meta property="og:url" content="[^"]*">/, `<meta property="og:url" content="${url}">`);
  h = h.replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>\s*/, '');
  if (ld) h = h.replace('</head>', `<script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@graph': [].concat(ld) }).replace(/</g, '\\u003c')}</script>\n</head>`);
  if (body) h = h.replace('<main id="view" class="view" tabindex="-1"></main>', `<main id="view" class="view" tabindex="-1"><div class="seo">${body}${nav}</div></main>`);
  const file = path === '/' ? join(ROOT, 'index.html') : join(ROOT, path.slice(1) + '.html');
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, h);
  return path;
}

const [exams, tests, cat] = await Promise.all([rpc('exam_list'), rpc('list_tests'), rpc('catalog')]);
for (const d of ['e', 't', 'p']) if (existsSync(join(ROOT, d))) rmSync(join(ROOT, d), { recursive: true });
const live = cat.filter((s) => (s.count || 0) >= 18);
const total = cat.reduce((a, s) => a + (s.count || 0), 0);
const urls = [];

/* ---------- home ---------- */
const nonTech = exams.filter((e) => !(e.kind === 'university' || (e.branch && !/^(general|all)/i.test(e.branch))));
const tech = exams.filter((e) => !nonTech.includes(e));
const FAQ = [
  ['Is VKV Sir Test Lab free?', 'Yes. Practice, mock tests, the daily quiz, the ATS resume builder and job prep are free. You can try questions without signing up.'],
  ['Which exams can I prepare for?', 'SSC CGL, CHSL, MTS, RRB NTPC, Group D, ALP, Bank PO and Clerk, State PSC and police, GATE (all branches), ESE, SSC JE, RRB JE, state JE/AE, ISRO/DRDO, ITI, RTO/MVI, B.Tech university subjects, first-year lab viva and campus placements.'],
  ['Can I read questions in Hindi?', 'Yes. Questions can be shown in Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati and international languages, right below the English text.'],
  ['Can I choose easy or tough questions?', 'Yes. Choose Easy only, Up to moderate, Moderate only, Up to tough, Tough only or Mix, and practise a full subject, one unit, one topic or your own mix of topics.'],
  ['Do I get explanations?', 'Every question has a short explanation. In Practice you see it after each answer; in a Test you see all answers, explanations and your rank at the end.'],
  ['Who runs it?', 'VKV Sir Test Lab is part of vkvsir.com by VKV Sir (Vinod Verma), built to give every student free, exam-level practice.']
];
const homeBody = `<h1>Free mock tests and online practice with explanations</h1>
<p>VKV Sir Test Lab gives free online mock tests, topic-wise practice and a daily quiz for <b>SSC, Railways, Banking, State PSC, GATE, ESE, JE, ITI, B.Tech university exams, first-year lab viva and campus placements</b>, from a pool of ${round(total)} questions with explanations. Read questions in Hindi and other languages, choose easy to tough levels, build an ATS-friendly resume and plan for your target company.</p>
<h2>Government and non-technical exams</h2><ul>${nonTech.map((e) => `<li><a href="/e/${e.id}">${esc(e.title)} mock test</a></li>`).join('')}</ul>
<h2>Engineering and technical exams</h2><ul>${tech.map((e) => `<li><a href="/e/${e.id}">${esc(e.title)}</a></li>`).join('')}</ul>
<h2>Subjects and labs</h2><ul>${live.map((s) => `<li><a href="/p/${s.id.toLowerCase()}">${esc(s.name)} MCQ online test</a></li>`).join('')}</ul>
<h2>Frequently asked questions</h2>${FAQ.map((f) => `<h3>${esc(f[0])}</h3><p>${esc(f[1])}</p>`).join('')}`;
const homeLd = [ORG,
  { '@type': 'WebSite', '@id': SITE + '/#site', name: 'VKV Sir Test Lab', alternateName: ['VKV Sir', 'VKV Test Lab', 'vkvsir test'], url: SITE + '/', publisher: { '@id': ORG['@id'] }, inLanguage: 'en-IN',
    potentialAction: { '@type': 'SearchAction', target: { '@type': 'EntryPoint', urlTemplate: SITE + '/practice?q={search_term_string}' }, 'query-input': 'required name=search_term_string' } },
  { '@type': 'FAQPage', mainEntity: FAQ.map((f) => ({ '@type': 'Question', name: f[0], acceptedAnswer: { '@type': 'Answer', text: f[1] } })) }];
urls.push(page('/', `Free Mock Tests: SSC, Railway, Bank, GATE, JE & B.Tech | ${BRAND}`,
  'Free online mock tests with explanations for SSC, RRB, Banking, GATE, SSC JE, ITI and B.Tech. Daily quiz, Hindi support, lab viva, ATS resume and job prep.', homeBody, homeLd));

/* ---------- fixed pages ---------- */
const fixed = [
  ['/exams', `All Exams ${YEAR}: Syllabus-wise Free Mock Tests`, `Browse ${exams.length}+ exams: SSC, Railways, Banking, State PSC, GATE, ESE, JE, ITI, RTO/MVI and B.Tech syllabus, with topic-wise free practice and tests.`],
  ['/practice', 'Free Online Practice: Subject, Unit & Topic-wise MCQs', 'Practise reasoning, GK, English, engineering subjects and lab viva topic by topic, at easy to tough levels, with an explanation after every answer.'],
  ['/test', `Free Online Mock Test ${YEAR} with Answers`, 'Timed mock tests and a daily quiz for SSC, Railways, Bank, GATE, JE and university exams: score, explanations and leaderboard rank. Free.'],
  ['/leaderboard', 'Leaderboard: Top Students and Colleges', 'Top students and colleges on VKV Sir Test Lab this week, month and year, ranked fairly by score and time.'],
  ['/career', 'Job Prep for Freshers: Company-wise Plan & Interview Questions', 'Choose a company and role: topics to master, software to learn and likely technical and HR interview questions with answers. Free.'],
  ['/resume', 'Free ATS Resume Builder for Freshers & Engineers', 'Build an ATS-friendly resume with keywords from real job posts, match it to a job description and download PDF or Word. Free, no limits.'],
  ['/drill', 'Aptitude Speed Drill: Unlimited Free Practice', 'Unlimited aptitude practice with fresh numbers every time: percentages, ratios, time and work, interest and more.'],
  ['/why', 'Why VKV Sir Test Lab', 'How the Test Lab builds fair papers, explains every answer and tracks your weak topics.'],
  ['/disclaimer', 'Disclaimer and Terms', 'Terms of use and how answers are reviewed on VKV Sir Test Lab.'],
  ['/login', 'Sign in', 'Sign in with Google or an email code to save your tests, scores and resumes.'],
];
for (const [p, t, d] of fixed) urls.push(page(p, t, d, `<h1>${esc(t)}</h1><p>${esc(d)}</p>`, [ORG, crumbs([['Home', '/'], [t, p]])]));

/* ---------- exams ---------- */
for (const e of exams) {
  const t = /mock|test/i.test(e.title) ? e.title : `${e.title} Mock Test ${YEAR} Free`;
  const d = clip(`Free ${e.title} mock test ${YEAR}: ${e.description || ''} Topic-wise practice, full tests, explanations, easy to tough levels.`, 158);
  urls.push(page('/e/' + e.id, t, d, `<h1>${esc(e.title)}: free mock tests and syllabus-wise practice</h1><p>${esc(e.description || '')}</p>${e.pattern ? `<p><b>Pattern:</b> ${esc(e.pattern)}</p>` : ''}<p>Open a section to practise its topics or take a timed test with answers and explanations.</p>`,
    [ORG, crumbs([['Home', '/'], ['Exams', '/exams'], [e.title, '/e/' + e.id]]), { '@type': 'Course', name: `${e.title} preparation`, description: d, provider: { '@id': ORG['@id'] }, isAccessibleForFree: true, inLanguage: 'en-IN',
      offers: { '@type': 'Offer', price: 0, priceCurrency: 'INR', category: 'Free' }, hasCourseInstance: { '@type': 'CourseInstance', courseMode: 'online', courseWorkload: 'PT1H' } }]));
}
/* ---------- ready-made tests ---------- */
for (const t of tests) {
  const d = clip(`${t.title}. ${t.description || ''} Timed online test with instant results and explanations. Free.`, 158);
  urls.push(page('/t/' + t.slug, `${t.title}: Free Online Test`, d, `<h1>${esc(t.title)}</h1><p>${esc(d)}</p>`, [ORG, crumbs([['Home', '/'], ['Tests', '/test'], [t.title, '/t/' + t.slug]])]));
}
/* ---------- subjects and units ---------- */
const isLab = (s) => /^L[A-Z]{2}$/.test(s.id);
for (const s of live) {
  const kw = await rpc('subject_keywords', { p_subject: s.id }).catch(() => ({}));
  const units = (s.units || []).filter((u) => (u.count || 0) >= 18);
  const sp = '/p/' + s.id.toLowerCase();
  const st = isLab(s) ? `${s.name}: Viva Questions & MCQ Test with Answers` : `${s.name} MCQ Online Test with Answers (Free)`;
  const sd = clip(`Practise ${round(s.count)} ${s.name} ${isLab(s) ? 'viva and MCQ questions' : 'MCQs'} unit-wise for university, GATE, SSC JE and competitive exams. Instant score, explanations, easy to tough levels. Free.`, 158);
  const sb = `<h1>${esc(s.name)}: ${isLab(s) ? 'viva questions and MCQ practice' : 'MCQ practice and online tests'}</h1><p>${esc(sd)}</p><h2>Units</h2><ul>${units.map((u) => `<li><a href="${sp}/${u.unit}">Unit ${u.unit}: ${esc(u.name)}</a>${(u.topics || []).length ? ' (' + u.topics.map((t) => esc(t.name)).join(', ') + ')' : ''}</li>`).join('')}</ul>`;
  const sc = { '@type': 'Course', name: s.name, description: sd, provider: { '@id': ORG['@id'] }, isAccessibleForFree: true, inLanguage: 'en-IN', educationalLevel: isLab(s) ? 'Undergraduate' : 'Undergraduate, competitive exams',
    offers: { '@type': 'Offer', price: 0, priceCurrency: 'INR', category: 'Free' }, hasCourseInstance: { '@type': 'CourseInstance', courseMode: 'online', courseWorkload: 'PT2H' },
    syllabusSections: units.map((u) => ({ '@type': 'Syllabus', name: `Unit ${u.unit}: ${u.name}` })) };
  urls.push(page(sp, st, sd, sb, [ORG, crumbs([['Home', '/'], ['Practice', '/practice'], [s.name, sp]]), sc]));
  if (units.length) { mkdirSync(join(ROOT, sp.slice(1)), { recursive: true }); writeFileSync(join(ROOT, sp.slice(1), 'index.html'), readFileSync(join(ROOT, sp.slice(1) + '.html'))); }
  for (const u of units) {
    const tops = (u.topics || []).filter((t) => (t.count || 0) >= 10);
    const words = [...new Set(tops.flatMap((t) => (kw[u.unit + '|' + t.id] || []).slice(0, 6)))].slice(0, 18);
    const ut = `${u.name} ${isLab(s) ? 'Viva Questions & MCQ' : 'MCQ Questions & Answers'} – ${s.name}`;
    const ud = clip(`${round(u.count)} ${u.name} questions with explanations (${s.name}). Topics: ${tops.map((t) => t.name).join(', ')}. Take a free test now.`, 158);
    const ub = `<h1>${esc(u.name)}: ${isLab(s) ? 'viva questions and MCQs' : 'MCQ questions with answers'}</h1><p>${esc(s.name)}, Unit ${u.unit}. ${esc(ud)}</p><h2>Topics</h2><ul>${tops.map((t) => `<li><a href="${sp}/${u.unit}/${t.id}">${esc(t.name)}</a>${(kw[u.unit + '|' + t.id] || []).length ? ': ' + esc((kw[u.unit + '|' + t.id] || []).slice(0, 8).join(', ')) : ''}</li>`).join('')}</ul>${words.length ? `<p><b>Key terms:</b> ${esc(words.join(', '))}</p>` : ''}<p><a href="${sp}">All units of ${esc(s.name)}</a></p>`;
    urls.push(page(`${sp}/${u.unit}`, ut, ud, ub, [ORG, crumbs([['Home', '/'], ['Practice', '/practice'], [s.name, sp], [`Unit ${u.unit}`, `${sp}/${u.unit}`]])]));
  }
}

writeFileSync(join(ROOT, '404.html'), readFileSync(join(ROOT, 'index.html'), 'utf8'));
const today = new Date().toISOString().slice(0, 10);
const prio = (u) => u === '/' ? '1.0' : /^\/(exams|practice|test)$/.test(u) ? '0.9' : /^\/(e|p)\/[^/]+$/.test(u) ? '0.8' : '0.6';
writeFileSync(join(ROOT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  urls.map((u) => `<url><loc>${SITE}${u}</loc><lastmod>${today}</lastmod><priority>${prio(u)}</priority></url>`).join('\n') + '\n</urlset>\n');
writeFileSync(join(ROOT, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /exam/\nDisallow: /result/\nDisallow: /practice/\nDisallow: /g/\nSitemap: ${SITE}/sitemap.xml\n`);
console.log(`pages: ${urls.length}, questions in catalog: ${fmt(total)}`);
