"""Builds youtube/hev_batch.json for the Hybrid & Electric Vehicles series. Keeps each video's original write-up and adds the standard header and footer."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
cur = {}
for m in re.finditer(r'\{\s*"id": "([^"]+)",\s*"title": "((?:[^"\\]|\\.)*)",\s*"description": "((?:[^"\\]|\\.)*)"', open(os.path.join(HERE, 'hev_current.json'), encoding='utf-8').read()):
    cur[m.group(1)] = json.loads('"' + m.group(3) + '"')

TEST = 'https://test.vkvsir.com/p/ae/9'
TIP = "✍️ Watched it? Now try the free quiz. If you can answer, you've truly learnt it; if not, you know exactly what to revise."
FOR = "🎯 For: B.Tech, M.Tech & diploma students of any university, EV professionals and anyone curious about electric mobility, in India and abroad"
# (id, lecture label, short name, title, hook, tags)
S = [
 ('idSSdGbhj-M', '1', 'Introduction & scope', 'Hybrid and Electric Vehicles Course: Introduction, Objectives & Scope | HEV Lec 1 | VKV Sir', 'Start the Hybrid & Electric Vehicles course here: what you will learn and why EVs matter.', ['hybrid and electric vehicles', 'hev course', 'electric vehicles introduction', 'ev course', 'hybrid vehicle']),
 ('SPsGANghDKg', '2', 'History of EVs', 'History of Electric Vehicles: From 1830s to Tesla | Hybrid & Electric Vehicles Lec 2 | VKV Sir', 'Electric cars came before petrol cars! The surprising history of EVs.', ['history of electric vehicles', 'electric car history', 'first electric car', 'ev history', 'electric vehicles']),
 ('AqGphrDvVd8', '3', 'History of hybrids', 'History of Hybrid Vehicles: Lohner-Porsche to Prius | Hybrid & Electric Vehicles Lec 3 | VKV Sir', 'From the first hybrid car to the Toyota Prius: how hybrids evolved.', ['history of hybrid vehicles', 'hybrid car history', 'toyota prius', 'hybrid electric vehicle', 'hev']),
 ('eR5q6H4uLhA', '4', 'Air pollution & global warming', 'Air Pollution, Global Warming & Why We Need EVs | HEV Lec 4 | VKV Sir', 'How vehicles pollute the air, and why electric vehicles are part of the answer.', ['air pollution', 'global warming', 'vehicle emissions', 'environmental importance of ev', 'electric vehicles']),
 ('2jipbi5T7qQ', '5', 'Petroleum resources', 'Petroleum Resources & Future Oil Supply for Transport | HEV Lec 5 | VKV Sir', 'Will oil run out? Petroleum resources and the future of transport.', ['petroleum resources', 'future oil supply', 'induced cost', 'transportation strategies', 'energy crisis']),
 ('TlTAwT5vp-M', '6', 'Drive trains & energy supply', 'Impact of EV Drive Trains on Energy Supply & Power Grid | HEV Lec 6 | VKV Sir', 'Can our power grid handle millions of EVs? Impact of modern drive trains.', ['ev impact on power grid', 'ev charging infrastructure', 'modern drive trains', 'phev', 'energy supply']),
 ('VFI6x8ZAcBQ', '7', 'Vehicle performance basics', 'Vehicle Performance Basics: Tractive Effort, Rolling & Drag | HEV Lec 7 | VKV Sir', 'What decides how fast a vehicle accelerates? Vehicle performance basics.', ['vehicle performance', 'tractive effort', 'rolling resistance', 'aerodynamic drag', 'vehicle dynamics']),
 ('Dr36bYExxio', '8', 'Grading & acceleration resistance', 'Grading & Acceleration Resistance, Adhesion & Wheel Slip | HEV Lec 8 | VKV Sir', 'Why do vehicles slow on a slope and slip on wet roads? Driving resistances.', ['grading resistance', 'acceleration resistance', 'dynamic equation of vehicle', 'adhesion', 'wheel slip']),
 ('tpMu9I0KuVA', '9', 'Power source characterization', 'Vehicle Power Source: IC Engine vs Electric Motor Characteristics | HEV Lec 9 | VKV Sir', 'Engine or motor: which power source suits a vehicle, and why?', ['ic engine vs electric motor', 'power source characterization', 'motor torque speed', 'transmission characteristics', 'hev']),
 ('fFK6LUHiiTk', '10', 'Transmission & need for gearbox', 'Transmission Characterization & Need for Gearbox in EVs and HEVs | HEV Lec 10 | VKV Sir', 'Do electric cars need a gearbox? Transmission characterization explained.', ['transmission characterization', 'need for gearbox', 'ev transmission', 'gear ratio', 'hev']),
 ('7EltumJgpuQ', '11', 'Mathematical models', 'Mathematical Models of Vehicle Performance | Hybrid & Electric Vehicles Lec 11 | VKV Sir', 'Calculate speed, gradeability and acceleration with simple vehicle models.', ['vehicle performance model', 'gradeability', 'maximum speed', 'acceleration performance', 'hev']),
 ('3XEJycwClR0', '12', 'Hybrid traction & drive trains', 'Hybrid Electric Drive Trains: Basic Concept of Hybrid Traction & Power Flow | HEV Lec 12 | VKV Sir', 'What makes a vehicle hybrid? Hybrid traction, topologies and power flow.', ['hybrid electric drive train', 'hybrid traction', 'hybrid topology', 'power flow control', 'fuel efficiency of hybrid']),
 ('aPX9wOBjCSc', '13A', 'HEV configurations & energy saving', 'Hybrid Vehicle Configurations & Energy Saving Potential in Hindi | HEV Lec 13A | VKV Sir', 'Where does a normal car waste energy, and how do hybrids save it?', ['hybrid vehicle configurations', 'energy saving in hybrid vehicles', 'hybrid drive train topology', 'hev operating modes', 'energy use in conventional vehicle']),
 ('h3tVmO9N5-c', '13B', 'Series, parallel & series-parallel', 'Series vs Parallel vs Series-Parallel Hybrid Architecture in Hindi | HEV Lec 13B | VKV Sir', 'Series, parallel or series-parallel: how hybrid architectures really differ.', ['series hybrid', 'parallel hybrid', 'series parallel hybrid', 'hybrid architecture', 'hybrid vehicle in hindi']),
 ('2igAY05ZEBc', '14', 'Operating modes & power flow', 'Operating Modes & Power Flow in Series and Parallel Hybrids | HEV Lec 14 | VKV Sir', 'Which way does energy flow in each driving mode of a hybrid?', ['hybrid operating modes', 'power flow in hybrid vehicle', 'regenerative braking', 'series hybrid modes', 'parallel hybrid modes']),
 ('go27b0nWeiU', '15', 'EV drive train architecture', 'EV Drive Train Architecture: Battery & Fuel Cell EVs in Hindi | HEV Lec 15 | VKV Sir', 'How is a pure electric car built? EV and fuel-cell drive train architecture.', ['electric vehicle architecture', 'ev drive train', 'battery electric vehicle', 'fuel cell vehicle', 'ev configuration']),
 ('1gRZA0_0AI8', '20', 'Electric propulsion unit', 'Electric Propulsion Unit: Motor Selection, DC & Induction Motors | HEV Lec 20 | VKV Sir', 'Which motor and converter drive an EV, and how do you choose them?', ['electric propulsion unit', 'ev motor selection', 'dc motor drive', 'induction motor ev', 'power electronic converter']),
]
EXTRA = [('3emzFv7EBOY', None, None, 'Electric Cars in India: Myth vs Reality, Govt Policies, Careers & Salary in EV | VKV Sir',
          'Is an EV career worth it? Myths, government policies, jobs and salaries in India.', ['electric car in india', 'ev career', 'ev jobs salary', 'ev policy india', 'electric vehicle myths'])]
COMMON = ['hybrid and electric vehicles', 'electric vehicles', 'vkv sir', 'vinod verma', 'rtu', 'btu']
series = '\n'.join(f"Lec {n} {s} https://youtu.be/{i}" for i, n, s, *_ in S)

out = []
for k, (vid, n, short, title, hook, tags) in enumerate(S + EXTRA):
    body = cur.get(vid, '').strip()
    nav = ''
    if n:
        a = f"⏮ Lec {S[k-1][1]} {S[k-1][2]} https://youtu.be/{S[k-1][0]}" if k > 0 else ''
        b = f"⏭ Lec {S[k+1][1]} {S[k+1][2]} https://youtu.be/{S[k+1][0]}" if k + 1 < len(S) else ''
        nav = ' · '.join(x for x in (a, b) if x) + '\n'
    d = (f"{hook} Free test, notes & PDFs 👉 {TEST}\n\n" + (body + '\n\n' if body else '') + TIP + '\n' + FOR + '\n' + nav +
         "\n⚡ Hybrid & Electric Vehicles course by VKV Sir\n" + series + "\n\n"
         "Vinod Kumar Verma (VKV Sir, Verma Sir, Vinod Sir) · Govt. Engineering College Ajmer (ECA / GECA) · BTU · RTU · Technical Education Rajasthan, India\n"
         "📝 Free tests, notes & PDFs: test.vkvsir.com · 🌐 www.vkvsir.com · Subscribe: https://www.youtube.com/vinodvermasir?sub_confirmation=1\n"
         "#VKVSir #ElectricVehicles #HybridVehicles #EV #EngineeringInHindi")
    t = list(dict.fromkeys(tags + COMMON))
    assert len(title) <= 100, title
    assert len(d) <= 5000, vid
    out.append({'id': vid, 'title': title, 'description': d, 'tags': t})
json.dump(out, open(os.path.join(HERE, 'hev_batch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'videos ready')
