"""TNPSC AE Paper II (Code 400) past-question weightage map.
Counts the TNPSC questions tagged to each syllabus item in tnpsc-app/data/u01..u10.json (3 papers:
09/2025 = Aug 2025 exam, 04/2026 = Aug 2026 exam, PG-level = Oct 2024 exam) and adds the unit counts of all
4 recent papers (Oct 2024, Aug 2025, Mar 2026, Aug 2026, from units.json 'act').
Writes tnpsc-app/data/weightage.json (the app's #weight page) and tnpsc/weightage/*.csv.
Run from the repo root:  python3 tools/tnpsc/weightage.py"""
import json, collections, csv, sys, os
R = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = f'{R}/tnpsc/weightage'
os.makedirs(OUT, exist_ok=True)
PAP = [('A', '09/2025'), ('B', '04/2026'), ('C', 'PG-level')]
def paper(src):
    for k, lab in PAP:
        if lab in src: return k
OFFICIAL = {1:25,2:20,3:20,4:15,5:25,6:30,7:15,8:15,9:10,10:25}
NOTES = {
 (1,'k2'): 'DC level only. Never asked: dependent sources, AC conjugate max power (that is GATE depth).',
 (1,'e2'): 'One formula each: Q = CV, ½CV², series C (smaller C takes bigger V), L = μ₀N²A/l.',
 (1,'t1'): 'Only τ = RC, L/R or 2W/P. No full x(0⁺)/x(∞) transient sum so far.',
 (1,'a4'): 'f₀ = 1/2π√LC, Q = ω₀L/R, BW = R/L. One or two steps.',
 (2,'e4'): 'Dimension sums ε₀εᵣA/d, one formula. Watch cm²/mm to m. No two-layer dielectric so far.',
 (2,'h1'): 'S = l/μ₀μᵣA and units. No air-gap magnetic circuit so far.',
 (4,'f1'): 'GATE asked 14, TNPSC only 2 basic ones. Do not practise full Bode/Nyquist plots.',
 (4,'s1'): 'Most-asked control topic: Routh table for a 3rd/4th order equation, find K or count RHP roots.',
 (5,'t3'): 'Never asked in these 3 papers, though GATE asked 6. Know the regulation formula only.',
 (6,'t1'): 'All 9 are theory: corona, Ferranti effect, SIL, inductance facts. No ABCD sums.',
 (6,'a3'): 'The one place with 3–4 step sums (fault current with sequence networks). Keep to LG fault.',
 (9,'s1'): 'GATE asked 28, TNPSC 5 basic (periodicity, energy/power signal). Stop at basics.',
 (10,'s1'): 'Single most-asked sub-topic in the paper (13): pyranometer, pyrheliometer, solar constant, spectrum facts.',
 (10,'w1'): 'P = ½ρAv³ and Betz limit 59.3 %. One formula.',
 (10,'b1'): 'All theory: fuel cell types, electrolyte, temperature.',
}
WB = {u['n']: u['act'] for u in json.load(open(f'{R}/tnpsc-app/data/units.json'))['units'] if u['n'] <= 10}
units, topics, sbc = [], [], collections.Counter()
for n in range(1, 11):
    d = json.load(open(f'{R}/tnpsc-app/data/u{n:02d}.json'))
    parts = {p['k']: p['name'] for p in d['parts']}
    uc = collections.Counter(); unum = 0; ustep = collections.Counter()
    for it in d['items']:
        qs = [d['Q'][k] for k in it['tn']]
        c = collections.Counter(paper(q['src']) for q in qs)
        nums = [q for q in qs if q.get('num')]
        steps = [len(q.get('sol', [])) for q in nums]
        one = sum(1 for s in steps if s <= 1); two = len(steps) - one
        tot = len(qs); num = len(nums)
        for q in qs: sbc[(n, q.get('sb'))] += 1
        uc.update(c); unum += num
        if tot == 0: depth = 'Never asked'
        elif num == 0: depth = 'Conceptual (theory / facts)'
        elif num / tot < 0.4: depth = 'Mostly conceptual + one-formula sums' if two == 0 else 'Mostly conceptual + a few two-step sums'
        elif two == 0: depth = 'Formula-only sums'
        elif two / num < 0.5: depth = 'Mostly formula-only, some two-step'
        else: depth = 'Two-step sums'
        if tot == 0:
            note = f"0 in these 3 papers" + (f"; GATE asked {len(it['gate'])}" if it['gate'] else '') + '.'
        else:
            note = f"{num} of {tot} are sums" + (f" ({one} one-step, {two} two-step or more)" if num else '') + '.'
        cur = NOTES.get((n, it['id']))
        top = '; '.join(f'{k} {v}' for k, v in collections.Counter(q.get('sb') for q in qs).most_common(3))
        topics.append(dict(unit=n, unit_name=d['name'], part=parts.get(it['part'], ''), id=it['id'], topic=it['title'],
                           p0925=c['A'], p0426=c['B'], ppg=c['C'], total=tot, sums=num, one_step=one, two_step=two,
                           depth=depth, note=note, extra=cur or '', top_subtopics=top, gate=len(it['gate'])))
    tot = sum(uc.values())
    units.append(dict(unit=n, name=d['name'], official=OFFICIAL[n], p0925=uc['A'], p0426=uc['B'], ppg=uc['C'], app_total=tot,
                      app_share=round(100 * tot / 600, 1), num_pct=round(100 * unum / tot), wb=WB[n],
                      wb_avg=round(sum(WB[n]) / 4, 1), wb_share=round(100 * sum(WB[n]) / 800, 1)))
units_rank = sorted(units, key=lambda u: -(u['wb_share'] + u['app_share']))
for i, u in enumerate(units_rank, 1): u['rank'] = i
# CSVs
with open(f'{OUT}/unit_counts.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rank','unit','unit_name','official_questions_2026','app_Aug2025(09/2025)','app_Aug2026(04/2026)','app_Oct2024(PG-level)','app_total_of_600','app_share_%',
                'numerical_%','wb_Oct2024','wb_Aug2025','wb_Mar2026','wb_Aug2026','wb_avg_per_paper','wb_share_%'])
    for u in units_rank:
        w.writerow([u['rank'],u['unit'],u['name'],u['official'],u['p0925'],u['p0426'],u['ppg'],u['app_total'],u['app_share'],u['num_pct'],*u['wb'],u['wb_avg'],u['wb_share']])
with open(f'{OUT}/topic_counts.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['unit','unit_name','part','topic_id','topic','Aug2025(09/2025)','Aug2026(04/2026)','Oct2024(PG-level)','total_3_papers','sums','one_step_sums','two_plus_step_sums','depth','depth_note','extra_note','top_subtopics','gate_questions_in_app'])
    for t in topics:
        w.writerow([t['unit'],t['unit_name'],t['part'],t['id'],t['topic'],t['p0925'],t['p0426'],t['ppg'],t['total'],t['sums'],t['one_step'],t['two_step'],t['depth'],t['note'],t['extra'],t['top_subtopics'],t['gate']])
never = [t for t in topics if t['total'] == 0]
once = [t for t in topics if t['total'] == 1]
gheavy = sorted([t for t in topics if t['gate'] >= 5 and t['total'] <= 3], key=lambda t: -t['gate'])
tot = sum(t['total'] for t in topics); sums = sum(t['sums'] for t in topics)
one = sum(t['one_step'] for t in topics); three = 0
for n in range(1, 11):
    d = json.load(open(f'{R}/tnpsc-app/data/u{n:02d}.json'))
    three += sum(1 for it in d['items'] for k in it['tn'] if d['Q'][k].get('num') and len(d['Q'][k].get('sol', [])) >= 3)
keep = ('unit', 'id', 'topic', 'p0925', 'p0426', 'ppg', 'total', 'sums', 'depth', 'note', 'extra', 'top_subtopics', 'gate')
J = dict(papers=dict(topic=['Aug 2025', 'Aug 2026', 'Oct 2024'], unit=['Oct 2024', 'Aug 2025', 'Mar 2026', 'Aug 2026']),
         total=tot, sums=sums, one_step=one, three_plus=three,
         units=[{k: u[k] for k in ('unit', 'name', 'official', 'wb', 'wb_share', 'app_total', 'num_pct', 'rank')} for u in units_rank],
         topics=[{k: t[k] for k in keep} for t in topics],
         hot=[[n, s, c] for (n, s), c in sbc.most_common(20)],
         never=[[t['unit'], t['id'], t['topic'], t['gate']] for t in never],
         once=[[t['unit'], t['id'], t['topic']] for t in once],
         gheavy=[[t['unit'], t['id'], t['topic'], t['gate'], t['total']] for t in gheavy])
json.dump(J, open(f'{R}/tnpsc-app/data/weightage.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('topics', len(topics), 'qs', tot, 'sums', sums, 'one-step', one, '3+ steps', three, 'never', len(never), 'once', len(once), 'gate-heavy', len(gheavy))
for u in units_rank: print(u['rank'], u['name'], u['official'], u['app_total'], u['wb_share'], u['num_pct'])
