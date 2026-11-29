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
function page(path, title, desc, body, ld, alt) {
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
  if (alt) h = h.replace('</head>', `<link rel="alternate" hreflang="en-IN" href="${SITE}${alt.en}">\n<link rel="alternate" hreflang="hi-IN" href="${SITE}${alt.hi}">\n<link rel="alternate" hreflang="x-default" href="${SITE}${alt.en}">\n</head>`);
  if (alt && alt.hi === path) h = h.replace('<html lang="en">', '<html lang="hi">').replace('content="en_IN"', 'content="hi_IN"');
  if (body) h = h.replace('<main id="view" class="view" tabindex="-1"></main>', `<main id="view" class="view" tabindex="-1"><div class="seo">${body}${nav}</div></main>`);
  const file = path === '/' ? join(ROOT, 'index.html') : join(ROOT, path.slice(1) + '.html');
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, h);
  return path;
}

const [exams, tests, cat, prof] = await Promise.all([rpc('exam_list'), rpc('list_tests'), rpc('catalog'), rpc('exam_profiles').catch(() => ({}))]);
for (const d of ['e', 't', 'p', 'hi']) if (existsSync(join(ROOT, d))) rmSync(join(ROOT, d), { recursive: true });
const live = cat.filter((s) => (s.count || 0) >= 18);
const total = cat.reduce((a, s) => a + (s.count || 0), 0);
const urls = [];

/* ---------- Hindi names (used for Hindi pages and hreflang pairs) ---------- */
const HI_EX = { 'ssc-cgl': 'एसएससी सीजीएल', 'ssc-chsl': 'एसएससी सीएचएसएल', 'ssc-mts': 'एसएससी एमटीएस', 'rrb-ntpc': 'आरआरबी एनटीपीसी', 'rrb-group-d': 'रेलवे ग्रुप डी', 'rrb-alp': 'आरआरबी एएलपी', 'rpf': 'आरपीएफ कांस्टेबल और एसआई',
  'bank-po': 'बैंक पीओ', 'bank-clerk': 'बैंक क्लर्क', 'state-police': 'राज्य पुलिस कांस्टेबल', 'state-psc-pre': 'राज्य पीएससी प्रारंभिक', 'state-subordinate': 'राज्य अधीनस्थ सेवा',
  'ssc-je-me': 'एसएससी जेई मैकेनिकल', 'ssc-je-ce': 'एसएससी जेई सिविल', 'ssc-je-ee': 'एसएससी जेई इलेक्ट्रिकल', 'rrb-je-me': 'आरआरबी जेई', 'jen-me': 'जेईएन मैकेनिकल', 'iti-apprentice-me': 'आईटीआई / अप्रेंटिस', 'rto-mvi': 'आरटीओ / एमवीआई',
  'gate-me': 'गेट मैकेनिकल', 'gate-ce': 'गेट सिविल', 'gate-ee': 'गेट इलेक्ट्रिकल', 'gate-ec': 'गेट इलेक्ट्रॉनिक्स', 'gate-cs': 'गेट कंप्यूटर साइंस', 'gate-in': 'गेट इंस्ट्रुमेंटेशन' };
const HI_SUB = { LR: 'रीजनिंग', QA: 'गणित / क्वांटिटेटिव एप्टीट्यूड', VA: 'अंग्रेज़ी', GKS: 'सामान्य ज्ञान (जीके)', GSC: 'सामान्य विज्ञान', CA: 'करंट अफेयर्स', GHI: 'भारतीय इतिहास', GPO: 'भारतीय राजव्यवस्था', GGE: 'भारत का भूगोल', GEC: 'भारतीय अर्थव्यवस्था' };
const HI_TAIL = 'हल और व्याख्या सहित, आसान से कठिन स्तर, हिंदी में प्रश्न पढ़ने की सुविधा। पूरी तरह मुफ़्त।';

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
  'Free online mock tests with explanations for SSC, RRB, Banking, GATE, SSC JE, ITI and B.Tech. Daily quiz, Hindi support, lab viva, ATS resume and job prep.', homeBody + '<p><a href="/hi">हिंदी में देखें</a></p>', homeLd, { en: '/', hi: '/hi' }));

/* ---------- fixed pages ---------- */
const fixed = [
  ['/exams', `All Exams ${YEAR}: Syllabus-wise Free Mock Tests`, `Browse ${exams.length}+ exams: SSC, Railways, Banking, State PSC, GATE, ESE, JE, ITI, RTO/MVI and B.Tech syllabus, with topic-wise free practice and tests.`],
  ['/practice', 'Free Online Practice: Subject, Unit & Topic-wise MCQs', 'Practise reasoning, GK, English, engineering subjects and lab viva topic by topic, at easy to tough levels, with an explanation after every answer.'],
  ['/test', `Free Online Mock Test ${YEAR} with Answers`, 'Timed mock tests and a daily quiz for SSC, Railways, Bank, GATE, JE and university exams: score, explanations and leaderboard rank. Free.'],
  ['/leaderboard', 'Leaderboard: Top Students and Colleges', 'Top students and colleges on VKV Sir Test Lab this week, month and year, ranked fairly by score and time.'],
  ['/finder', 'Career Finder: Which Government or Private Exam Suits You?', 'Enter your qualification, stream, age and strengths to see which exams (SSC, Railway, Bank, Defence, GATE, PSU, Teaching) you can apply for and how well you fit. Free.'],
  ['/career', 'Job Prep for Freshers: Company-wise Plan & Interview Questions', 'Choose a company and role: topics to master, software to learn and likely technical and HR interview questions with answers. Free.'],
  ['/resume', 'Free ATS Resume Builder for Freshers & Engineers', 'Build an ATS-friendly resume with keywords from real job posts, match it to a job description and download PDF or Word. Free, no limits.'],
  ['/drill', 'Aptitude Speed Drill: Unlimited Free Practice', 'Unlimited aptitude practice with fresh numbers every time: percentages, ratios, time and work, interest and more.'],
  ['/why', 'Why VKV Sir Test Lab', 'How the Test Lab builds fair papers, explains every answer and tracks your weak topics.'],
  ['/disclaimer', 'Disclaimer and Terms', 'Terms of use and how answers are reviewed on VKV Sir Test Lab.'],
  ['/login', 'Sign in', 'Sign in with Google or an email code to save your tests, scores and resumes.'],
];
for (const [p, t, d] of fixed) urls.push(page(p, t, d, `<h1>${esc(t)}</h1><p>${esc(d)}</p>`, [ORG, crumbs([['Home', '/'], [t, p]])]));

/* ---------- exams ---------- */
const PROF_KEYS = [['eligibility', 'Who can apply'], ['age', 'Age limit and relaxation'], ['stream_edge', 'Which stream has an edge'], ['physical', 'Physical and medical standards'], ['skills', 'Skills that help'], ['qualities', 'Qualities that help'], ['stages', 'Selection stages'], ['marks', 'Marks and paper pattern'], ['calendar', 'Usual calendar'], ['career', 'Posts and career']];
const txt = (v) => Array.isArray(v) ? v.join('; ') : String(v || '');
function profHtml(p) {
  if (!p) return '';
  return '<h2>Eligibility, pattern and career (for guidance only)</h2>' + PROF_KEYS.filter(([k]) => p[k]).map(([k, h]) => `<h3>${esc(h)}</h3><p>${esc(txt(p[k]))}</p>`).join('') +
    '<p><i>For guidance only: always check the latest official notification for exact eligibility, dates, syllabus and standards.</i></p>';
}
function profFaq(title, p) {
  if (!p) return [];
  const qs = [['eligibility', `Who is eligible for ${title}?`], ['age', `What is the age limit for ${title}?`], ['marks', `What is the exam pattern of ${title}?`], ['calendar', `When is ${title} usually held?`], ['physical', `Is there a physical test in ${title}?`]];
  return [{ '@type': 'FAQPage', mainEntity: qs.map(([k, q]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: k === 'physical' && !p[k] ? 'No physical test is part of selection; normal medical fitness may be checked.' : txt(p[k]) } })) }];
}
for (const e of exams) {
  const t = /mock|test/i.test(e.title) ? e.title : `${e.title} Mock Test ${YEAR} Free`;
  const d = clip(`Free ${e.title} mock test ${YEAR}: ${e.description || ''} Topic-wise practice, full tests, explanations, easy to tough levels.`, 158);
  urls.push(page('/e/' + e.id, t, d, `<h1>${esc(e.title)}: free mock tests and syllabus-wise practice</h1><p>${esc(e.description || '')}</p>${e.pattern ? `<p><b>Pattern:</b> ${esc(e.pattern)}</p>` : ''}<p>Open a section to practise its topics or take a timed test with answers and explanations.</p>${profHtml(prof[e.id])}`,
    [ORG, crumbs([['Home', '/'], ['Exams', '/exams'], [e.title, '/e/' + e.id]]), ...profFaq(e.title, prof[e.id]), { '@type': 'Course', name: `${e.title} preparation`, description: d, provider: { '@id': ORG['@id'] }, isAccessibleForFree: true, inLanguage: 'en-IN',
      offers: { '@type': 'Offer', price: 0, priceCurrency: 'INR', category: 'Free' }, hasCourseInstance: { '@type': 'CourseInstance', courseMode: 'online', courseWorkload: 'PT1H' } }], HI_EX[e.id] ? { en: '/e/' + e.id, hi: '/hi/e/' + e.id } : null));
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
  const smp = await rpc('unit_samples', { p_subject: s.id }).catch(() => ({}));
  const units = (s.units || []).filter((u) => (u.count || 0) >= 18);
  const sp = '/p/' + s.id.toLowerCase();
  const st = isLab(s) ? `${s.name}: Viva Questions & MCQ Test with Answers` : `${s.name} MCQ Online Test with Answers (Free)`;
  const sd = clip(`Practise ${round(s.count)} ${s.name} ${isLab(s) ? 'viva and MCQ questions' : 'MCQs'} unit-wise for university, GATE, SSC JE and competitive exams. Instant score, explanations, easy to tough levels. Free.`, 158);
  const sb = `<h1>${esc(s.name)}: ${isLab(s) ? 'viva questions and MCQ practice' : 'MCQ practice and online tests'}</h1><p>${esc(sd)}</p><h2>Units</h2><ul>${units.map((u) => `<li><a href="${sp}/${u.unit}">Unit ${u.unit}: ${esc(u.name)}</a>${(u.topics || []).length ? ' (' + u.topics.map((t) => esc(t.name)).join(', ') + ')' : ''}</li>`).join('')}</ul>`;
  const sc = { '@type': 'Course', name: s.name, description: sd, provider: { '@id': ORG['@id'] }, isAccessibleForFree: true, inLanguage: 'en-IN', educationalLevel: isLab(s) ? 'Undergraduate' : 'Undergraduate, competitive exams',
    offers: { '@type': 'Offer', price: 0, priceCurrency: 'INR', category: 'Free' }, hasCourseInstance: { '@type': 'CourseInstance', courseMode: 'online', courseWorkload: 'PT2H' },
    syllabusSections: units.map((u) => ({ '@type': 'Syllabus', name: `Unit ${u.unit}: ${u.name}` })) };
  urls.push(page(sp, st, sd, sb, [ORG, crumbs([['Home', '/'], ['Practice', '/practice'], [s.name, sp]]), sc], HI_SUB[s.id] ? { en: sp, hi: '/hi' + sp } : null));
  if (units.length) { mkdirSync(join(ROOT, sp.slice(1)), { recursive: true }); writeFileSync(join(ROOT, sp.slice(1), 'index.html'), readFileSync(join(ROOT, sp.slice(1) + '.html'))); }
  for (const u of units) {
    const tops = (u.topics || []).filter((t) => (t.count || 0) >= 10);
    const words = [...new Set(tops.flatMap((t) => (kw[u.unit + '|' + t.id] || []).slice(0, 6)))].slice(0, 18);
    const ut = `${u.name} ${isLab(s) ? 'Viva Questions & MCQ' : 'MCQ Questions & Answers'} – ${s.name}`;
    const ud = clip(`${round(u.count)} ${u.name} questions with explanations (${s.name}). Topics: ${tops.map((t) => t.name).join(', ')}. Take a free test now.`, 158);
    const ub = `<h1>${esc(u.name)}: ${isLab(s) ? 'viva questions and MCQs' : 'MCQ questions with answers'}</h1><p>${esc(s.name)}, Unit ${u.unit}. ${esc(ud)}</p><h2>Topics</h2><ul>${tops.map((t) => `<li><a href="${sp}/${u.unit}/${t.id}">${esc(t.name)}</a>${(kw[u.unit + '|' + t.id] || []).length ? ': ' + esc((kw[u.unit + '|' + t.id] || []).slice(0, 8).join(', ')) : ''}</li>`).join('')}</ul>${words.length ? `<p><b>Key terms:</b> ${esc(words.join(', '))}</p>` : ''}${(smp[u.unit] || []).length ? `<h2>Sample questions with answers</h2><ol>${smp[u.unit].map((x) => `<li><p>${esc(x.q)}</p><p>Options: ${x.o.map((o, k) => 'ABCD'[k] + ') ' + esc(o)).join(' &nbsp; ')}</p><p><b>Answer:</b> ${'ABCD'[x.a]}) ${esc(x.o[x.a])}${x.e ? '. ' + esc(x.e) : ''}</p></li>`).join('')}</ol><p><a href="${sp}/${u.unit}?go=1">Take a free ${esc(u.name)} test</a></p>` : ''}<p><a href="${sp}">All units of ${esc(s.name)}</a></p>`;
    const quiz = (smp[u.unit] || []).length ? [{ '@type': 'Quiz', name: `${u.name} sample questions`, about: { '@type': 'Thing', name: u.name }, educationalAlignment: { '@type': 'AlignmentObject', alignmentType: 'educationalSubject', targetName: s.name },
      hasPart: smp[u.unit].map((x) => ({ '@type': 'Question', eduQuestionType: 'Multiple choice', text: x.q, suggestedAnswer: x.o.filter((o, k) => k !== x.a).map((o) => ({ '@type': 'Answer', text: o })), acceptedAnswer: { '@type': 'Answer', text: x.o[x.a] } })) }] : [];
    urls.push(page(`${sp}/${u.unit}`, ut, ud, ub, [ORG, crumbs([['Home', '/'], ['Practice', '/practice'], [s.name, sp], [`Unit ${u.unit}`, `${sp}/${u.unit}`]])].concat(quiz)));
  }
}


/* ---------- Hindi pages (own addresses, paired with English by hreflang) ---------- */
urls.push(page('/hi', 'फ्री मॉक टेस्ट हिंदी में: SSC, रेलवे, बैंक, पुलिस, GATE | VKV Sir',
  'SSC, रेलवे, बैंक, पुलिस, राज्य PSC, GATE, JE, ITI के फ्री ऑनलाइन मॉक टेस्ट और प्रैक्टिस, हल और व्याख्या सहित। रोज़ का क्विज़, हिंदी में प्रश्न।',
  `<h1>हिंदी में फ्री मॉक टेस्ट और ऑनलाइन प्रैक्टिस</h1><p>VKV Sir Test Lab पर SSC, रेलवे, बैंक, पुलिस, राज्य PSC, GATE, JE, ITI और B.Tech परीक्षाओं की मुफ़्त तैयारी करें। हर प्रश्न का उत्तर और व्याख्या मिलती है, और प्रश्न हिंदी में भी पढ़ सकते हैं।</p>
<h2>परीक्षाएँ</h2><ul>${exams.filter((e) => HI_EX[e.id]).map((e) => `<li><a href="/hi/e/${e.id}">${HI_EX[e.id]} मॉक टेस्ट</a></li>`).join('')}</ul>
<h2>विषय</h2><ul>${live.filter((x) => HI_SUB[x.id]).map((x) => `<li><a href="/hi/p/${x.id.toLowerCase()}">${HI_SUB[x.id]} ऑनलाइन टेस्ट</a></li>`).join('')}</ul>
<p><a href="/">English version</a></p>`, [ORG, homeLd[1]], { en: '/', hi: '/hi' }));
for (const e of exams.filter((x) => HI_EX[x.id])) {
  const n = HI_EX[e.id];
  urls.push(page('/hi/e/' + e.id, `${n} मॉक टेस्ट ${YEAR} फ्री (हिंदी में)`, clip(`${n} फ्री मॉक टेस्ट ${YEAR}: सिलेबस के अनुसार टॉपिक-वाइज़ प्रैक्टिस और पूरे टेस्ट, ${HI_TAIL}`, 158),
    `<h1>${n} मॉक टेस्ट ${YEAR}: फ्री ऑनलाइन प्रैक्टिस</h1><p>${n} की पूरी तैयारी: हर सेक्शन के टॉपिक, टाइम वाले टेस्ट, उत्तर और व्याख्या। ${HI_TAIL}</p><p><a href="/e/${e.id}">English: ${esc(e.title)}</a></p>`,
    [ORG, crumbs([['होम', '/hi'], [n, '/hi/e/' + e.id]])], { en: '/e/' + e.id, hi: '/hi/e/' + e.id }));
}
for (const x of live.filter((y) => HI_SUB[y.id])) {
  const n = HI_SUB[x.id], sp = '/p/' + x.id.toLowerCase();
  urls.push(page('/hi' + sp, `${n} ऑनलाइन टेस्ट और प्रश्न उत्तर (फ्री)`, clip(`${n} के ${round(x.count)} प्रश्न, यूनिट और टॉपिक के अनुसार। SSC, रेलवे, बैंक और पुलिस परीक्षाओं के लिए ${HI_TAIL}`, 158),
    `<h1>${n}: ऑनलाइन टेस्ट और प्रश्न उत्तर</h1><ul>${(x.units || []).filter((u) => (u.count || 0) >= 18).map((u) => `<li><a href="${sp}/${u.unit}">${esc(u.name)}</a></li>`).join('')}</ul><p><a href="${sp}">English version</a></p>`,
    [ORG, crumbs([['होम', '/hi'], [n, '/hi' + sp]])], { en: sp, hi: '/hi' + sp }));
}

writeFileSync(join(ROOT, 'hi', 'index.html'), readFileSync(join(ROOT, 'hi.html')));
writeFileSync(join(ROOT, '404.html'), readFileSync(join(ROOT, 'index.html'), 'utf8'));
const today = new Date().toISOString().slice(0, 10);
const prio = (u) => u === '/' ? '1.0' : /^\/(exams|practice|test)$/.test(u) ? '0.9' : /^\/(e|p)\/[^/]+$/.test(u) ? '0.8' : '0.6';
writeFileSync(join(ROOT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  urls.map((u) => `<url><loc>${SITE}${u}</loc><lastmod>${today}</lastmod><priority>${prio(u)}</priority></url>`).join('\n') + '\n</urlset>\n');
writeFileSync(join(ROOT, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /exam/\nDisallow: /result/\nDisallow: /practice/\nDisallow: /g/\nSitemap: ${SITE}/sitemap.xml\n`);
console.log(`pages: ${urls.length}, questions in catalog: ${fmt(total)}`);
