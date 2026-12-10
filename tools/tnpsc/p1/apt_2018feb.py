# Paper I Aptitude · AE 28.02.2018 (CEHGS/18), Q40–46, 48–51, 88–99. Scanned key copy: text typed from the page.
P = '2018feb.'
IMG = set()

_Q = {
40: ('The perimeter of an equilateral triangle is 18 cm. Its height is', '3 cm', '√3 cm', '2√3 cm', '3√3 cm'),
41: ('A field is a rhombus with diagonals 100 m and 180 m. Find the cost of levelling it at ₹3 per sq.m.', '₹25,000', '₹27,000', '₹29,000', '₹2,70,000'),
42: ('3 persons working 3 hours a day assemble 3 machines in 3 days. How many machines will 4 persons working 5 hours a day assemble in 9 days?', '20', '27', '81', '180'),
43: ('A shop owner gives 1/5 of his profit to his manager. The manager gives 1/3 of that to his assistant. Half of what the assistant got is ₹100. What is the shop owner’s profit?', '₹2,000', '₹3,000', '₹4,000', '₹6,000'),
44: ('Simple interest on ₹3,100 for 4 years is ₹40 more than the simple interest on ₹2,900 for the same time and rate. The rate is', '2%', '5%', '8%', '10%'),
45: ('Profit % table — 2014/2015/2016: A 30/20/15, B 15/20/10, C 15/10/35. In 2016 the profit of company C is ₹5 crore. The increase in profit of C compared with B is', '1 crore', '1.25 crores', '2.25 crores', '3 crores'),
46: ('If HEATER is written as KBDQHO, how do you code COOLER?', 'FLRIHO', 'FHOIRL', 'LRHIOF', 'FRHLIO'),
48: ('A cube painted white on top and red on the other 5 faces is cut into 64 identical small cubes. How many small cubes have no painted face?', '8', '4', '2', '1'),
49: ('Find the missing number. Figure 1: 3, 1, 2, 4 → 12. Figure 2: 4, 2, 5, 3 → ?. Figure 3: 6, 3, 7, 4 → 33.', '10', '12', '14', '16'),
50: ('A wooden box of 2 cm thickness has inner size 6 cm × 2 cm × 1 cm. The volume of wood in the box is', '96 cm³', '64 cm³', '288 cm³', '300 cm³'),
51: ('The perimeter of a semicircle of radius 28 cm is', '88 cm', '116 cm', '144 cm', '56 cm'),
88: ('What is next? 0, 0.5, 0.6666…, 0.75, ?', '0.87', '0.85', '0.8', '0.79'),
89: ('A cavity of 5 m × 3 m × 2 m is filled with sand at ₹500 per cubic metre. Total cost is', '₹15,000', '₹30,000', '₹50,000', '₹53,000'),
90: ('Find the missing term: 4 : 13 :: 64 : ?', '168', '198', '208', '228'),
91: ('45% of 640 + 64% of 450 = ____ % of 1440.', '54', '40', '45', '50'),
92: ('The price of an item inclusive of 8% VAT is ₹9,720. Its cost price is', '₹9,000', '₹9,100', '₹9,120', '₹9,200'),
93: ('A trader has 500 kg of rice. He sells part at 8% profit and the rest at 18% profit, gaining 10% on the whole. The quantity sold at 18% profit is', '100 kg', '200 kg', '300 kg', '400 kg'),
94: ('The value of [(x − y)³ + (y − z)³ + (z − x)³] / [9(x − y)(y − z)(z − x)] is', '1/12', '1/9', '1/3', '1'),
95: ('The LCM of 2/3, 3/5, 4/7, 9/13 is', '12/35', '36/91', '1/36', '36'),
96: ('A 20% discount on the marked price and then another 5% on the new price. The overall discount is', '22%', '23.5%', '24%', '25%'),
97: ('What comes next? a, (a² + 1), ((a² + 1)² + 1), …', '((a² + 1)² + 1)²', '((a² + 1)² + 1)² + 1²', '(((a² + 1)² + 1)² + 1)', '(((a² + 1)² + 1) + 1)'),
98: ('If the price of an article rises from ₹80 to ₹100, the percentage increase is', '5/4 %', '4/5 %', '20%', '25%'),
99: ('Find the length of canvas 1.25 m wide needed for a conical tent of base radius 7 m and height 24 m.', '430 m', '440 m', '445 m', '450 m'),
}

_A = {
40: ('D', 'area', ['Side = 18/3 = 6 cm.', 'h = (√3/2) × 6 = 3√3 cm.'], ['Wrong.', 'Wrong.', 'Wrong.', '✓ 3√3 cm.']),
41: ('B', 'area', ['Area = ½ × 100 × 180 = 9,000 m².', 'Cost = 9,000 × 3 = ₹27,000.'], ['Wrong.', '✓ ₹27,000.', 'Wrong.', 'Ten times too big.']),
42: ('A', 'work', ['Work per machine = (3 × 3 × 3)/3 = 9 person-hours.', 'Available = 4 × 5 × 9 = 180 → 180/9 = 20 machines.'], ['✓ 20.', 'Wrong.', 'Wrong.', 'That is person-hours.']),
43: ('B', 'simp', ['Assistant got 2 × 100 = 200 = 1/3 of manager’s share → manager 600.', '600 = 1/5 of profit → profit ₹3,000.'], ['Wrong.', '✓ ₹3,000.', 'Wrong.', 'Wrong.']),
44: ('B', 'si', ['Difference is SI on ₹200 for 4 years = ₹40.', 'R = 40 × 100 / (200 × 4) = 5%.'], ['Wrong.', '✓ 5%.', 'Wrong.', 'Wrong.']),
45: ('B', 'pct', ['2016: C 35%, B 10% → gap 25 points.', 'Key: 25% of ₹5 crore = ₹1.25 crore.'], ['Wrong.', '✓ TNPSC key.', 'Wrong.', 'Wrong.']),
46: ('A', 'alpha', ['HEATER → KBDQHO: letters go +3, −3, +3, −3, +3, −3.', 'COOLER: C+3 = F, O−3 = L, O+3 = R, L−3 = I, E+3 = H, R−3 = O → FLRIHO.'], ['✓ FLRIHO.', 'Wrong.', 'Wrong.', 'Wrong.']),
48: ('A', 'puzzle', ['4 × 4 × 4 cube; all faces are painted (white or red).', 'Unpainted cubes = inner (4 − 2)³ = 8.'], ['✓ 8.', 'Wrong.', 'Wrong.', 'Wrong.']),
49: ('D', 'series', ['TNPSC key: 16.'], ['Not the key.', 'Not the key.', 'Not the key.', '✓ TNPSC key.']),
50: ('C', 'vol', ['Outer size = 10 × 6 × 5 = 300 cm³.', 'Inner = 6 × 2 × 1 = 12 cm³.', 'Wood = 300 − 12 = 288 cm³.'], ['Wrong.', 'Wrong.', '✓ 288 cm³.', 'That is outer volume.']),
51: ('C', 'area', ['Perimeter = πr + 2r = 88 + 56 = 144 cm.'], ['Only the arc.', 'Wrong.', '✓ 144 cm.', 'Only the diameter.']),
88: ('C', 'series', ['Terms are 0/1, 1/2, 2/3, 3/4 → next 4/5 = 0.8.'], ['Wrong.', 'Wrong.', '✓ 0.8.', 'Wrong.']),
89: ('A', 'vol', ['Volume = 5 × 3 × 2 = 30 m³; cost = 30 × 500 = ₹15,000.'], ['✓ ₹15,000.', 'Wrong.', 'Wrong.', 'Wrong.']),
90: ('C', 'ratio', ['64 = 4 × 16, so ? = 13 × 16 = 208.'], ['Wrong.', 'Wrong.', '✓ 208.', 'Wrong.']),
91: ('B', 'pct', ['288 + 288 = 576.', '576/1440 × 100 = 40%.'], ['Wrong.', '✓ 40.', 'Wrong.', 'Wrong.']),
92: ('A', 'pct', ['CP = 9720 / 1.08 = ₹9,000.'], ['✓ ₹9,000.', 'Wrong.', 'Wrong.', 'Wrong.']),
93: ('A', 'pct', ['Alligation: (18 − 10) : (10 − 8) = 8 : 2 = 4 : 1.', '18% part = 500 × 1/5 = 100 kg.'], ['✓ 100 kg.', 'Wrong.', 'Wrong.', 'That is the 8% part.']),
94: ('C', 'simp', ['a + b + c = 0 → a³ + b³ + c³ = 3abc.', 'So value = 3abc / 9abc = 1/3.'], ['Wrong.', 'Wrong.', '✓ 1/3.', 'Wrong.']),
95: ('D', 'hcf', ['LCM of fractions = LCM(2, 3, 4, 9) / HCF(3, 5, 7, 13) = 36/1 = 36.'], ['Wrong.', 'Wrong.', 'That is HCF-type.', '✓ 36.']),
96: ('C', 'pct', ['Pay 0.8 × 0.95 = 0.76 → discount 24%.'], ['Wrong.', 'Wrong.', '✓ 24%.', 'Simple sum – wrong.']),
97: ('C', 'series', ['Each term = (previous)² + 1.', 'Next = (((a² + 1)² + 1)² + 1).'], ['Missing +1.', 'Wrong.', '✓ Square and add 1.', 'Not squared.']),
98: ('D', 'pct', ['Increase 20 on 80 = 25%.'], ['Wrong.', 'Wrong.', 'That is decrease on 100.', '✓ 25%.']),
99: ('B', 'vol', ['Slant l = √(7² + 24²) = 25 m.', 'CSA = πrl = 22/7 × 7 × 25 = 550 m².', 'Length = 550 / 1.25 = 440 m.'], ['Wrong.', '✓ 440 m.', 'Wrong.', 'Wrong.']),
}

SQ = {P + str(k): v for k, v in _Q.items()}
A = {P + str(k): v for k, v in _A.items()}
MIS = {
P + '45': 'Question data is unclear (profit of B is not given in ₹). The key 1.25 crore = 25% of ₹5 crore.',
P + '49': 'TNPSC key gives 16. We could not find one rule that gives 12 and 33 for the other figures.',
}
