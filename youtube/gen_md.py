"""Builds youtube/md_batch.json: Machine Drawing + AutoCAD videos in the standard layout (fix_layout.py md adds marker and more-courses block)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cur = {v['id']: v['description'].strip() for v in json.load(open(os.path.join(HERE, 'md_current.json'), encoding='utf-8'))}
T = 'https://test.vkvsir.com/p/lmd'
TIP = "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
FOR = "🎯 For: B.Tech, diploma, ITI & polytechnic students of any university, GATE, SSC JE, RRB JE and similar technical exams, in India and abroad"
# (id, short name, title, hook, test path, tags)
S = [
 ('ouxnmb-Epr0', 'Introduction to Machine Drawing', 'Introduction to Machine Drawing with Animation | Machine Drawing Lec 1 | Hindi & English | VKV Sir',
  'New to machine drawing? What it is, what you will draw, and how to start.', '/1', ['machine drawing', 'introduction to machine drawing', 'machine drawing in hindi', 'engineering drawing', 'computer aided machine drawing']),
 ('V5Dnq2GZ81k', 'Orthographic projections', 'Orthographic Projection: Pictorial to Front, Top & Side View | Machine Drawing | VKV Sir',
  'Turn any pictorial view into front, top and side views, step by step.', '/3', ['orthographic projection', 'pictorial to orthographic view', 'front view top view side view', 'title block', 'dimensioning']),
 ('L6P5PYRP86o', 'Sectional views', 'Sectional Views in Machine Drawing: Full, Half & Section Lines | Machine Drawing | VKV Sir',
  'What hides inside a part? Learn sectional views and section lines.', '/4', ['sectional view', 'sectional views in machine drawing', 'full section half section', 'hatching', 'cutting plane']),
 ('sCV-OiT1GVE', 'Assembly drawing & bill of material', 'Assembly Drawing & Bill of Material: How to Start on Sheet | Machine Drawing Lec 2 | VKV Sir',
  'How to read part drawings and start a correct assembly with a bill of material.', '', ['assembly drawing', 'bill of material', 'detail and assembly drawing', 'machine drawing in hindi', 'how to read drawing']),
 ('bI78YQipDJc', 'Steps of any assembly drawing', 'How to Draw Any Assembly Drawing on Sheet: Steps, Scale & Layout | Machine Drawing | VKV Sir',
  'From blank sheet to finished assembly: every step, scale (RF) and sheet layout.', '', ['how to draw assembly drawing', 'drawing sheet layout', 'representative fraction', 'scale in drawing', 'assembly drawing steps']),
 ('q--IugJmtI4', 'Plummer block assembly', 'Plummer Block Assembly Drawing Step by Step | Machine Drawing Lec 4 | VKV Sir',
  'Draw the plummer block assembly step by step: every part and how it fits.', '/9', ['plummer block assembly drawing', 'plummer block', 'bearing assembly drawing', 'plummer block in hindi', 'machine drawing practice']),
 ('2yJu8XwR4wU', 'Assembly with sectioning (Part 1)', 'Assembly Drawing with Sectioning & Bill of Material | Machine Drawing Practice Part 1 | VKV Sir',
  'Assembly drawing with sectioning and BOM: tailstock, tool head, machine vice.', '/4', ['assembly drawing with sectioning', 'lathe tailstock assembly', 'shaper tool head', 'machine vice assembly', 'bill of material']),
 ('VkoCMtdNKIM', 'Lathe tailstock assembly (Part 2)', 'Lathe Tailstock Assembly Drawing with Animation & Working | Machine Drawing Part 2 | VKV Sir',
  'How a lathe tailstock works and how its parts come together, with 3D animation.', '', ['lathe tailstock assembly drawing', 'tailstock parts', 'tailstock working', 'solidworks animation', 'assembly drawing']),
 ('7UzVPgFSsGw', 'AutoCAD basics (free web app)', 'AutoCAD Basics for Beginners: Free AutoCAD Web App Full Tutorial | CAD Drawing | VKV Sir',
  'Learn AutoCAD free in your browser: 2D commands, views, dimensions and hatch.', '/2', ['autocad for beginners', 'autocad web app', 'autocad basics', 'autocad 2d commands', 'autocad in hindi', 'free autocad']),
 ('oIH1WEKpVqY', 'Free AutoCAD online', 'Free AutoCAD for Everyone: Open & Edit Drawings Online Without Software | VKV Sir',
  'No AutoCAD licence? Open, edit and draw DWG files online for free.', '/2', ['free autocad', 'autocad online', 'open dwg without autocad', 'autocad web', 'autocad in hindi']),
 ('IZwx1kZfq-k', 'AutoCAD on mobile', 'AutoCAD on Mobile: Install & Draw 2D/3D on Android Phone | AutoCAD मोबाइल पर | VKV Sir',
  'Draw in AutoCAD on your phone: install it free and learn the basic commands.', '/2', ['autocad on mobile', 'autocad android', 'autocad mobile app', 'autocad मोबाइल पर', 'autocad in hindi']),
]
COMMON = ['machine drawing', 'autocad', 'vkv sir', 'vinod verma', 'rtu', 'btu']
series = '\n'.join(f"{n} https://youtu.be/{i}" for i, n, *_ in S)
out = []
for vid, short, title, hook, path, tags in S:
    body = cur.get(vid, '')
    d = (f"{hook} Free test, notes & PDFs 👉 {T}{path}\n\n" + (body + '\n\n' if body else '') + TIP + '\n' + FOR + '\n'
         "\n📐 Machine Drawing & AutoCAD series by VKV Sir\n" + series + "\n\n"
         "Vinod Kumar Verma (VKV Sir, Verma Sir, Vinod Sir) · Govt. Engineering College Ajmer (ECA / GECA) · BTU · RTU · Technical Education Rajasthan, India\n"
         "📝 Free tests, notes & PDFs: test.vkvsir.com · 🌐 www.vkvsir.com · Subscribe: https://www.youtube.com/vinodvermasir?sub_confirmation=1\n"
         "#VKVSir #MachineDrawing #AutoCAD #EngineeringDrawing #MechanicalEngineering")
    t = list(dict.fromkeys(tags + COMMON))
    while sum(len(x) for x in t) > 480: t.pop(0)
    assert len(title) <= 100, title
    assert len(d) <= 5000, vid
    out.append({'id': vid, 'title': title, 'description': d, 'tags': t})
json.dump(out, open(os.path.join(HERE, 'md_batch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'videos ready')
