"""Builds youtube/ps_batch.json: student projects, seminars and the interview talk (own teaching/project videos only; personal ones skipped)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
cur = {v['id']: v['description'] for v in json.load(open(os.path.join(HERE, 'ps_current.json'), encoding='utf-8'))}
TIP = "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
FOR = "🎯 For: B.Tech & diploma students of any university looking for project and seminar ideas, innovators and job seekers, in India and abroad"
B = 'https://test.vkvsir.com'
# (id, short, title, hook, test url, tags)
S = [
 ('wWQA-WSitV8', 'Fire extinguisher project (Zee Rajasthan)', 'Automatic Fire Extinguisher System for Vehicles: Student Project on Zee Rajasthan | ECA | VKV Sir',
  'A car that puts out its own fire: our student project on Zee Rajasthan news.', B + '/p/ae', ['automatic fire extinguisher system', 'vehicle fire safety', 'b.tech mechanical project', 'innovative project ideas', 'eca ajmer']),
 ('Kxcfmcnb7Gg', 'Fire extinguisher project (News21)', 'Automatic Fire Extinguisher System: Save Lives in a Fire Emergency | News21 | VKV Sir',
  'How an automatic fire extinguisher saves lives in a vehicle fire, on News21.', B + '/p/ae', ['automatic fire extinguisher', 'fire safety project', 'vehicle safety system', 'mechanical project', 'innovation']),
 ('kthdimum6U0', 'Anti-roll braking system (working)', 'Anti-Roll Braking System & Hill Assist: Working Explained in Hindi | Student Project | VKV Sir',
  'Car rolling back on a slope? How an anti-roll braking system stops it.', B + '/p/ae', ['anti roll braking system', 'hill assist', 'hill hold control', 'automobile safety', 'b.tech project']),
 ('26tU3efshzQ', 'Anti-roll braking mechanism', 'Anti-Roll Braking System Mechanism: Quick Demo | Student Project | VKV Sir',
  'See the anti-roll braking mechanism in action in under a minute.', B + '/p/ae', ['anti roll braking system', 'braking mechanism', 'hill assist demo', 'mechanical project']),
 ('Uka5Zxf12s8', 'ARBS & hill assist demo', 'Anti-Roll Braking System & Hill Assist Demo | Student Project | VKV Sir',
  'Live demo: the car holds on a slope by itself.', B + '/p/ae', ['arbs', 'anti roll braking system demo', 'hill assist', 'automobile project']),
 ('gCOt-2c5Eno', 'Automatic reverse braking system', 'Automatic Reverse Braking System: Working Model | Mechanical Student Project | VKV Sir',
  'A car that brakes by itself when reversing towards an obstacle: working model.', B + '/p/ae', ['automatic reverse braking system', 'automatic braking', 'sensor braking project', 'mechanical project', 'automobile safety']),
 ('4xKNLu40ZWQ', 'Borewell rescue robot', 'Borewell Rescue Robot: Working Model to Save Children | Engineering Project | VKV Sir',
  'A robot to rescue a child from a borewell: working student model.', B, ['borewell rescue robot', 'rescue robot project', 'robotics project', 'mechanical project', 'innovation']),
 ('zUsayrYaOZg', 'Glass-metal seal fabrication', 'Glass-to-Metal Seal Fabrication: Cooling in Ceramic Wool | Research Project | VKV Sir',
  'Why a freshly made glass-to-metal seal is cooled slowly in ceramic wool.', B + '/p/mp', ['glass to metal seal', 'residual stress', 'ceramic wool', 'annealing', 'fabrication']),
 ('wzEjRkSkseU', 'Seminar: AI in mechanical engg.', 'Artificial Intelligence in Mechanical Engineering: AI, ML & Deep Learning | Seminar | VKV Sir',
  'How AI, machine learning and deep learning are changing mechanical engineering.', B, ['artificial intelligence in mechanical engineering', 'ai seminar', 'machine learning', 'seminar topics for mechanical', 'deep learning']),
 ('4Wp038rJmCA', 'Seminar: Nanotechnology', 'Nanotechnology in Mechanical Engineering: Applications & Scope | Student Seminar | VKV Sir',
  'What is nanotechnology, and where is it used in mechanical engineering?', B + '/p/mp', ['nanotechnology in mechanical engineering', 'nanotechnology seminar', 'seminar topics for mechanical', 'nano materials']),
 ('Bbd1J4JAXss', 'Seminar: Aerodynamics in car design', 'Aerodynamics in Car Design: Drag, Shape & Efficiency | Student Seminar | VKV Sir',
  'Why are cars shaped the way they are? Aerodynamics in car design.', B + '/p/ae', ['aerodynamics in car design', 'vehicle aerodynamics', 'drag coefficient', 'seminar topics for mechanical', 'automobile']),
 ('HvI2sJMZJHE', 'Seminar: Waste-free railways', 'Waste-Free Railway Platforms & Trains by a Mechanical System | Student Seminar | VKV Sir',
  'Can a mechanical system keep trains and platforms clean? A seminar idea.', B, ['waste free railway', 'railway cleaning system', 'seminar topics for mechanical', 'mechanical system']),
 ('arz3eILp3QM', 'Interview tips & tricks', 'Interview Tips & Tricks: Answer Tell Me About Yourself, Strengths & Weakness | Hindi | VKV Sir',
  'Crack any interview: how to answer the questions that trip most people.', B + '/p/va', ['interview tips', 'tell me about yourself', 'strength and weakness answer', 'interview questions and answers', 'interview tips in hindi']),
]
COMMON = ['engineering projects', 'seminar', 'vkv sir', 'vinod verma', 'eca', 'rtu']
series = '\n'.join(f"{n} https://youtu.be/{i}" for i, n, *_ in S)

def clean(d):
    d = d.split('You can follow')[0]
    d = re.split(r'\n#Innovation', d)[0]
    return d.strip()

out = []
for vid, short, title, hook, url, tags in S:
    body = clean(cur.get(vid, ''))
    first = f"{hook} Free tests, notes & PDFs 👉 {url}"
    d = (f"{first}\n\n" + (body + '\n\n' if body else '') + TIP + '\n' + FOR + '\n'
         "\n🔬 Student Projects & Seminars by VKV Sir\n" + series + "\n\n"
         "Vinod Kumar Verma (VKV Sir, Verma Sir, Vinod Sir) · Govt. Engineering College Ajmer (ECA / GECA) · BTU · RTU · Technical Education Rajasthan, India\n"
         "📝 Free tests, notes & PDFs: test.vkvsir.com · 🌐 www.vkvsir.com · Subscribe: https://www.youtube.com/vinodvermasir?sub_confirmation=1\n"
         "#VKVSir #EngineeringProjects #Innovation #Seminar #ECA")
    t = list(dict.fromkeys(tags + COMMON))
    assert len(title) <= 100, (len(title), title)
    assert len(d) <= 5000, vid
    out.append({'id': vid, 'title': title, 'description': d, 'tags': t})
json.dump(out, open(os.path.join(HERE, 'ps_batch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'videos ready')
