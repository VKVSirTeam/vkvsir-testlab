"""Builds youtube/ws_batch.json: uniform metadata for the Workshop Practice (MPWS) videos and the Manufacturing Process welding videos."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

PLAYLIST = [('Carpentry intro & timber', 'lvceLL8fDiI'), ('Carpentry tools', 'gPaBULgRRuM'), ('Seasoning of timber', 'FOl2Ri2oa_Q'),
  ('Bridle joint', 'xxiYNay58kI'), ('T-lap joint', 'Y0wY6GbIrGU'), ('Carpentry safety', 'kHTvUu8MogU'),
  ('Machine shop intro', 'my6NxVONetk'), ('Lathe parts (Part 1)', 'Us7qfxlwhZs'), ('Lathe working (Part 2)', 'CIHjQ0Qlsn0'),
  ('Foundry Part 1', 'oUZ9DDT2_E4'), ('Foundry tools', '4SzSIPYGO5Q'), ('Welding for beginners', 'vLC7YuLL8no'), ('Types of welding', '-zF63ecHOzY')]
IDX = {p[1]: i for i, p in enumerate(PLAYLIST)}

# id: (title, hook, test path, covers, hashtag, tags, extra lines kept from the old description)
V = {
 'gPaBULgRRuM': ('Carpentry Tools Names and Uses with Pictures | Woodworking Hand Tools in Hindi | Workshop | VKV Sir',
   'Can you name every carpentry tool in your workshop? Names, pictures & uses.', '/p/lws/13',
   'marking, measuring, holding, cutting, drilling/boring and striking tools of carpentry, each with its name, picture and correct use.', 'Carpentry',
   ['carpentry tools', 'carpentry tools names and uses', 'carpentry tools in hindi', 'woodworking tools', 'woodworking hand tools', 'carpentry tools list', 'बढ़ई के औजार', 'carpentry viva questions'],
   '0:20 Introduction of all tools\n2:40 Marking and Measuring Tools\n15:10 Holding Tools\n21:15 Cutting Tools\n32:31 Drilling and Boring Tools\n35:10 Striking Tools'),
 'FOl2Ri2oa_Q': ('Seasoning of Timber | Air, Water, Kiln & Chemical Seasoning in Hindi | Workshop Practice | VKV Sir',
   'Why does fresh wood crack and bend? Seasoning of timber explained.', '/p/lws/1',
   'natural (air, water) and artificial (boiling, chemical, electrical, kiln) seasoning, with the advantages and disadvantages of each.', 'Carpentry',
   ['seasoning of timber', 'seasoning of wood', 'kiln seasoning', 'air seasoning', 'water seasoning', 'chemical seasoning', 'seasoning of timber in hindi', 'defects in timber', 'ssc je civil'], ''),
 'lvceLL8fDiI': ('Carpentry Introduction: Types & Classification of Timber in Hindi | 1st Year Workshop | VKV Sir',
   'Hardwood or softwood? Start carpentry with the basics of timber.', '/p/lws/1',
   'what carpentry is, types of wood, classification of timber (hardwood vs softwood, exogenous vs endogenous) and common timbers used in workshops.', 'Carpentry',
   ['carpentry introduction', 'types of timber', 'classification of timber', 'hardwood and softwood', 'carpentry workshop', 'timber in hindi', 'building materials'], ''),
 'xxiYNay58kI': ('How to Make a Bridle Joint: Step by Step | Carpentry Workshop Practice 1st Year | VKV Sir',
   'Make a perfect bridle joint step by step: marking, sawing and chiselling.', '/p/lws/2',
   'job drawing, marking, sawing, chiselling and fitting of a bridle joint, the tools used, and precautions, just like the 1st-year lab.', 'Carpentry',
   ['bridle joint', 'how to make bridle joint', 'carpentry joints', 'bridle joint in carpentry', 'carpentry lab', 'workshop practice 1st year', 'carpentry viva questions'], ''),
 'Y0wY6GbIrGU': ('How to Make a T-Lap Joint: Step by Step | Carpentry Workshop Practice 1st Year | VKV Sir',
   'Make a neat T-lap joint step by step, exactly as in the 1st-year lab.', '/p/lws/1',
   'job drawing, marking, sawing, chiselling and fitting of a T-lap (half lap) joint, tools used and precautions.', 'Carpentry',
   ['t lap joint', 'how to make t lap joint', 'half lap joint', 'carpentry joints', 'carpentry lab', 'workshop practice 1st year', 'carpentry viva questions'], ''),
 'kHTvUu8MogU': ('Safety in Carpentry: 8 Simple Tips to Stay Safe | Workshop Safety Rules in Hindi | VKV Sir',
   'Eight simple safety rules every student must follow in the carpentry shop.', '/p/lws/13',
   'safe handling of carpentry tools, personal protective equipment, safe working habits and first aid basics in the workshop.', 'WorkshopSafety',
   ['safety in carpentry', 'workshop safety rules', 'carpentry safety tips', 'workshop safety in hindi', 'safety precautions in workshop', 'ppe in workshop'], ''),
 'my6NxVONetk': ('Machine Shop Introduction: Types of Machines in Workshop in Hindi | Workshop Practice | VKV Sir',
   'Lathe, drilling, milling, shaper: meet every machine in the machine shop.', '/p/lws/9',
   'introduction to the machine shop and the main machine tools (lathe, drilling, milling, shaper, grinder) with what each one does.', 'MachineShop',
   ['machine shop', 'types of machine tools', 'machine shop introduction', 'lathe drilling milling shaper', 'workshop machines', 'machine shop in hindi'], ''),
 'Us7qfxlwhZs': ('Lathe Machine Parts & Construction (Part 1) in Hindi | Workshop Practice | VKV Sir',
   'Headstock, tailstock, carriage: every part of a lathe and what it does.', '/p/lws/9',
   'construction of a centre lathe: bed, headstock, tailstock, carriage (saddle, cross slide, compound rest, tool post), apron and feed mechanism.', 'Lathe',
   ['lathe machine parts', 'lathe machine construction', 'parts of lathe', 'lathe machine in hindi', 'centre lathe', 'lathe viva questions'], ''),
 'CIHjQ0Qlsn0': ('Lathe Machine Working & Operations (Part 2) in Hindi | Workshop Practice | VKV Sir',
   'How does a lathe cut metal? Working and main lathe operations.', '/p/lws/9',
   'lathe working, cutting speed, feed and depth of cut, and operations such as facing, turning, step turning, chamfering and taper turning.', 'Lathe',
   ['lathe machine working', 'lathe operations', 'step turning', 'facing and turning', 'taper turning', 'lathe machine in hindi', 'lathe viva questions'], ''),
 'oUZ9DDT2_E4': ('Foundry Basics: Pattern, Mould & Casting Process in Hindi | Foundry Part 1 | Workshop | VKV Sir',
   'How is metal casting done? Pattern, mould and pouring explained.', '/p/lws/3',
   'introduction to foundry: patterns, moulding sand, mould making, gating system and the steps of the sand casting process.', 'Foundry',
   ['foundry', 'sand casting process', 'pattern and mould', 'moulding sand', 'foundry in hindi', 'metal casting', 'foundry viva questions'], ''),
 '4SzSIPYGO5Q': ('Foundry Tools Names and Uses | Metal Casting Tools in Hindi | फाउंड्री | Workshop | VKV Sir',
   'Rammer, riddle, strike-off bar: every foundry tool with its use.', '/p/lws/3',
   'foundry hand tools (shovel, riddle, rammer, strike-off bar, vent rod, lifter, slick, trowel, sprue pin, swab) and moulding boxes, with their uses.', 'Foundry',
   ['foundry tools', 'foundry tools names and uses', 'moulding tools', 'metal casting tools', 'फाउंड्री', 'foundry in hindi', 'foundry viva questions'], ''),
 'vLC7YuLL8no': ('Welding for Beginners: Introduction, Arc & Gas Welding Basics in Hindi | Workshop | VKV Sir',
   'New to welding? Arc and gas welding basics for beginners.', '/p/lws/6',
   'what welding is, arc and gas welding basics, welding equipment, joints and safety for first-year students.', 'Welding',
   ['welding for beginners', 'welding introduction', 'arc welding', 'gas welding', 'welding in hindi', 'welding lab', 'welding viva questions'], ''),
 '-zF63ecHOzY': ('Different Types of Welding Processes: Brief Introduction in Hindi | VKV Sir',
   'Arc, gas, resistance, TIG, MIG: all welding types in one video.', '/p/mp/3',
   'classification of welding: gas, arc (SMAW, TIG, MIG, SAW), resistance, solid-state and special welding processes, with uses.', 'Welding',
   ['types of welding', 'welding processes', 'classification of welding', 'tig mig welding', 'resistance welding', 'welding in hindi'], ''),
 'ZQbLhhtQwB0': ('Introduction to Welding: Classification & Basics | Manufacturing Process L3.1 | VKV Sir',
   'Welding from the basics: definition, classification and joints.', '/p/mp/3',
   'welding definition, classification of welding processes, weld joints and positions, for manufacturing process exams.', 'Welding',
   ['introduction to welding', 'welding classification', 'manufacturing process', 'metal joining processes', 'weld joints', 'welding mcq'], ''),
 'paCVJLKT0Gs': ('Welding MCQ Solved: 50 Questions with Answers | Manufacturing Process Quiz | VKV Sir',
   'Test your welding knowledge: 50 solved MCQs. More free tests 👉 test.vkvsir.com.', '/p/mp/3',
   '50 solved welding MCQs covering gas, arc and resistance welding, defects and testing, for university, SSC JE, RRB JE and GATE.', 'Welding',
   ['welding mcq', 'welding mcq with answers', 'welding objective questions', 'manufacturing process mcq', 'ssc je welding', 'welding quiz'], ''),
}
COMMON = ['workshop practice', '1st year engineering', 'vkv sir', 'vinod verma', 'rtu', 'btu']

out = []
for vid, (title, hook, path, covers, tag, tags, extra) in V.items():
    nav = ''
    if vid in IDX:
        i = IDX[vid]
        a = f"⏮ {PLAYLIST[i-1][0]} https://youtu.be/{PLAYLIST[i-1][1]}" if i > 0 else ''
        b = f"⏭ {PLAYLIST[i+1][0]} https://youtu.be/{PLAYLIST[i+1][1]}" if i + 1 < len(PLAYLIST) else ''
        nav = ' · '.join(x for x in (a, b) if x) + '\n'
    first = hook if 'test.vkvsir.com' in hook else f"{hook} Free test, notes & PDFs 👉 https://test.vkvsir.com{path}"
    d = (f"{first}\n\n📘 In this video: {covers}\n"
         "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise.
"
         "🎯 For: first-year engineering, diploma, ITI & polytechnic students of any university, technical exam aspirants and anyone learning workshop skills
" + nav +
         (f"\n{extra}\n" if extra else '') +
         "\n🛠️ Workshop Practice series by VKV Sir\n" + '\n'.join(f"{n} https://youtu.be/{v}" for n, v in PLAYLIST) + "\n\n"
         "Vinod Kumar Verma (VKV Sir, Verma Sir, Vinod Sir) · Govt. Engineering College Ajmer (ECA / GECA) · BTU · RTU · Technical Education Rajasthan, India\n"
         "📝 Free tests, notes & PDFs: test.vkvsir.com · 🌐 www.vkvsir.com · Subscribe: https://www.youtube.com/vinodvermasir?sub_confirmation=1\n"
         f"#VKVSir #WorkshopPractice #{tag} #FirstYear #RTU #BTU")
    t = list(dict.fromkeys(tags + COMMON))
    while sum(len(x) for x in t) > 480: t.pop(0)
    assert len(title) <= 100, title
    out.append({'id': vid, 'title': title, 'description': d, 'tags': t})
json.dump(out, open(os.path.join(HERE, 'ws_batch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'videos ready')
