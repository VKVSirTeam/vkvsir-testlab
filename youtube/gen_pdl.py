"""Builds youtube/pdl_batch.json: Product Development & Launching (L1-L15 slide clips, topics read from their slides) + creativity talks."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cur = {v['id']: v['description'].strip() for v in json.load(open(os.path.join(HERE, 'pdl_current.json'), encoding='utf-8'))}
T = 'https://test.vkvsir.com/p/ed'
TIP = "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
FOR = "🎯 For: B.Tech, MBA & diploma students of any university, startup founders, innovators and anyone building a new product, in India and abroad"
P = 'Product Development'
# (id, short, title, hook, path, tags)
S = [
 ('7jT5NzOo5H8', 'L1 Importance of new product', f'Importance of New Product & the NPD Process | {P} L1 | VKV Sir', 'Why every company lives or dies by new products: the NPD cycle at a glance.', '/1', ['new product development', 'importance of new product', 'npd process', 'product development']),
 ('z3n-JKxbiVo', 'L2 New products & enterprise growth', f'Why New Products Drive Enterprise Growth | {P} L2 | VKV Sir', 'New value, better society, a company that survives: what new products give.', '/1', ['new product for growth of enterprise', 'product development', 'innovation', 'enterprise growth']),
 ('1cu1ja8zOJA', 'L3 Demands on the NPD team', f'Demands on a Product Development Team | {P} L3 | VKV Sir', 'What makes a product team succeed? Start with an active product owner.', '/4', ['product development team', 'product owner', 'npd team', 'responsibility for new product development']),
 ('9js_yBgjul0', 'L4 Market-pull products', f'Market-Pull (Need-Based) Products & Their Limits | {P} L4 | VKV Sir', 'Market-pull products sound safe, so why do they fail? Their limits explained.', '/2', ['market pull products', 'need based products', 'classification of products', 'technology push vs market pull']),
 ('h4scnd7awYk', 'L5 Customized products', f'Customized Products in New Product Development | {P} L5 | VKV Sir', 'Motors, switches, batteries: why customized products are easiest to develop.', '/2', ['customized products', 'classification of new products', 'platform products', 'product variants']),
 ('NNP8OaZGwwo', 'L6 Development & design process', f'Product Development Process: Planning to Production Ramp-Up | {P} L6 | VKV Sir', 'Planning, concept, system design, detail, testing, ramp-up: the six phases.', '/2', ['product development process', 'generic product development process', 'concept development', 'system level design']),
 ('idB6ROJWINA', 'L7 Development process phases', f'Phases of Product Design: Concept & System-Level Design | {P} L7 | VKV Sir', 'What happens in each phase of product design, from concept to system design?', '/2', ['phases of product development', 'concept development phase', 'system level design', 'product design process']),
 ('K8VvuSCcYdo', 'L8 Spiral & complex-system processes', f'Generic vs Spiral vs Complex-System Process | {P} L8 | VKV Sir', 'One process does not fit all: generic, spiral and complex-system variants.', '/2', ['spiral product development', 'complex system development', 'product development process variants', 'iterative design']),
 ('hPg92v-4I58', 'L9 Doubt session (Unit 1)', f'Doubt Session & Discussion: Unit 1 New Product Development | {P} L9 | VKV Sir', 'Unit 1 doubts cleared: new products and the development process.', '/1', ['product development doubt session', 'new product development', 'npd revision']),
 ('YBhD6vqd33w', 'L10 Need analysis: problem formulation', f'Need Analysis & Problem Formulation with Case Study | {P} L10 | VKV Sir', 'How to turn a vague customer problem into a clear one, with a real case study.', '/2', ['need analysis', 'problem formulation', 'customer needs', 'case study product development']),
 ('8TfjTPlTm3I', 'L11 Economic existence of need', f'Need Analysis: What, How & For Whom to Produce | {P} L11 | VKV Sir', 'What to produce, how, and for whom: is there really an economic need?', '/2', ['economic existence of need', 'what how for whom to produce', 'need analysis', 'market need']),
 ('1CKqxk3BOSw', 'L12 Need identification', f'Need Identification: How to Interview Customers | {P} L12 | VKV Sir', 'How to find needs customers cannot say aloud: interview tips that work.', '/2', ['need identification', 'customer interview', 'latent needs', 'voice of customer']),
 ('5Fgp_3hsw1Y', 'L13 Engineering statement of problem', f'Engineering Statement of Problem: List of Metrics | {P} L13 | VKV Sir', 'Convert customer needs into measurable metrics: the engineering statement.', '/2', ['engineering statement of problem', 'list of metrics', 'target specifications', 'needs to metrics']),
 ('_CLOXtzEUck', 'L14 Doubt session (Unit 2)', f'Doubt Session & Discussion: Unit 2 Need Analysis | {P} L14 | VKV Sir', 'Need analysis doubts cleared before the exam.', '/2', ['need analysis doubt session', 'product development revision']),
 ('kLpCrL4yc58', 'L15 Mid-term syllabus', f'Mid-Term Syllabus & What to Revise | {P} L15 | VKV Sir', 'Exactly which topics to revise for the first mid-term.', '', ['product development and launching syllabus', 'mid term syllabus', 'product design syllabus']),
 ('aCu_kqp_kCw', 'Brainstorming & idea generation', 'Brainstorming & 4 More Techniques to Generate New Ideas | नये विचार कैसे सोचें | VKV Sir', 'Stuck for ideas? Brainstorming and four more ways to think of something new.', '/2', ['brainstorming technique', 'idea generation', 'creative thinking', 'नये विचार']),
 ('jcPpeUGvRGE', 'Creativity blocks', 'Creativity Blocks: Why We Stop Getting Ideas & How to Fix It | कैसे क्रिएटिव बनें | VKV Sir', 'What blocks your creativity, and how to remove it and think out of the box.', '/2', ['creativity blocks', 'how to be creative', 'out of the box thinking', 'कैसे क्रिएटिव बनें']),
 ('KJtY_eISS78', '10 traits of creative people', '10 Characteristics of Creative People: Are You Creative? | क्या आप क्रिएटिव हैं | VKV Sir', 'Are you creative? Check yourself against 10 traits of creative people.', '/2', ['characteristics of creativity', 'how to enhance creativity', 'creative person traits', 'skill development']),
 ('z85f7V0xboA', '5 tools of creative approach', '5 Powerful Tools to Boost Creativity | Out of the Box Thinking | क्रिएटिव बनने के 5 उपाय | VKV Sir', 'Five simple tools to think out of the box, every day.', '/2', ['tools of creativity', 'creative approach', 'out of the box thinking', 'creativity tips']),
]
COMMON = ['product development and launching', 'product design', 'vkv sir', 'vinod verma', 'rtu', 'btu']
series = '\n'.join(f"{n} https://youtu.be/{i}" for i, n, *_ in S)
out = []
for vid, short, title, hook, path, tags in S:
    body = cur.get(vid, '')
    body = body.split('You can follow')[0].strip()
    d = (f"{hook} Free test, notes & PDFs 👉 {T}{path}\n\n" + (body + '\n\n' if body else '') + TIP + '\n' + FOR + '\n'
         "\n💡 Product Development & Launching course by VKV Sir\n" + series + "\n\n"
         "Vinod Kumar Verma (VKV Sir, Verma Sir, Vinod Sir) · Govt. Engineering College Ajmer (ECA / GECA) · BTU · RTU · Technical Education Rajasthan, India\n"
         "📝 Free tests, notes & PDFs: test.vkvsir.com · 🌐 www.vkvsir.com · Subscribe: https://www.youtube.com/vinodvermasir?sub_confirmation=1\n"
         "#VKVSir #ProductDevelopment #Innovation #Creativity #Engineering")
    t = list(dict.fromkeys(tags + COMMON))
    assert len(title) <= 100, title
    assert len(d) <= 5000, vid
    out.append({'id': vid, 'title': title, 'description': d, 'tags': t})
json.dump(out, open(os.path.join(HERE, 'pdl_batch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'videos ready')
