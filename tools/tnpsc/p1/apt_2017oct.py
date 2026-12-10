# Paper I Aptitude · AE Oct 2017 (AEGS/17), Q41–51 (part), 88–100. Scanned key copy: text typed from the page.
P = '2017oct.'
IMG = set()

_Q = {
41: ('The marked price is 20% more than the cost price. After a 10% discount the price is ₹518.40. What is the cost price?', '480', '576', '596', '598'),
42: ('A car travels at 60 km/h for 2 hours and then at 80 km/h for 4 hours. What is the average speed?', '68 km/h', '70 km/h', '72.1 km/h', '73.3 km/h'),
44: ('Find the least number exactly divisible by 12, 15, 20 and 27.', '504', '270', '108', '540'),
46: ('The area of a circular field is 138600 m². Find the cost of fencing it at ₹4.40 per metre.', '₹5800', '₹5808', '₹4808', '₹6808'),
47: ('Gold is 19 times as heavy as water and copper 9 times. In what ratio should they be mixed to get an alloy 15 times as heavy as water?', '1 : 1', '2 : 3', '1 : 2', '3 : 2'),
49: ('A bird flies 200 m west, turns right and flies 100 m, then turns east and flies 300 m, then turns and flies 100 m south. How far is it from the start?', '100 m', '150 m', '124 m', '116 m'),
50: ('The ratio of the circumference to the diameter of a circle is approximately', '8 : 11', '11 : 8', '7 : 22', '22 : 7'),
51: ('If a : b = 2 : 3, b : c = 5 : 7 and c = 42, what is a?', '12', '20', '21', '22'),
88: ('What is next? ?@!+, @!+?, !+?@, …', '?@!+', '+?!@', '+?@!', '+@+!'),
89: ('If ANGLE is written as CPING, then PLANE is written as', 'RNCGP', 'RNCPG', 'RNCQG', 'RCNPG'),
90: ('The volume of a hollow cylinder of length h, inner radius r and outer radius R is', 'πh(R − r)', 'πh(R² − r²)', 'πh(R³ − r³)', '(4/3)πh(R² − r²)'),
91: ('A can do a work in 12 days and B in 20 days. They work together for 3 days and then A leaves. In how many days will B finish the rest?', '9', '10', '12', '17'),
92: ('Find the missing letters: 13ca, 216fab, 25eb, 237___, 46fd', 'gce', 'gcb', 'gdb', 'fcb'),
94: ('Two numbers are in the ratio 15 : 11 and their HCF is 13. The numbers are', '194, 143', '195, 142', '195, 143', '196, 144'),
95: ('Simplify (x² − 3x − 10)/(x² − x − 20) × (x² − 2x + 4)/(x³ + 8).', 'x + 4', '1/(x + 4)', '1/(x + 2)', 'x + 2'),
96: ('A monthly income of ₹5,000 is increased by 30%. What is the new monthly income?', '₹7,000', '₹5,500', '₹3,500', '₹6,500'),
97: ('The value of (−5)(4)(2)(−1/2)(3/4) is', '10', '15', '12', '0'),
98: ('If 4x + 5y = 83 and 3x/2y = 21/22, then y − x = ?', '4', '3', '6', '2'),
99: ('If the length of a rectangle is doubled and the breadth tripled, which is true?', 'Perimeter is multiplied by 5', 'Perimeter is multiplied by 5/2', 'Area is multiplied by 5/2', 'Area is multiplied by 6'),
100: ('A right circular cylinder and cone have the same radius and height. The ratio of the volume of the cylinder to the cone is', '3 : 1', '1 : 3', '1/3 : 2', '1 : π'),
}

_A = {
41: ('A', 'pct', ['SP = CP × 1.2 × 0.9 = 1.08 CP = 518.40.', 'CP = 480.'], ['✓ 480.', 'That is the marked price.', 'Wrong.', 'Wrong.']),
42: ('D', 'simp', ['Distance = 120 + 320 = 440 km in 6 h.', 'Average = 73.3 km/h.'], ['Wrong.', 'Simple average of speeds.', 'Wrong.', '✓ 73.3.']),
44: ('D', 'hcf', ['12 = 2²·3, 15 = 3·5, 20 = 2²·5, 27 = 3³.', 'LCM = 4 × 27 × 5 = 540.'], ['Wrong.', 'Not divisible by 12.', 'Not divisible by 15.', '✓ 540.']),
46: ('B', 'area', ['πr² = 138600 → r² = 44100 → r = 210 m.', 'Circumference = 2 × 22/7 × 210 = 1320 m.', 'Cost = 1320 × 4.40 = ₹5,808.'], ['Wrong.', '✓ ₹5,808.', 'Wrong.', 'Wrong.']),
47: ('D', 'ratio', ['Alligation: gold : copper = (15 − 9) : (19 − 15) = 6 : 4 = 3 : 2.'], ['Gives 14.', 'Gives 13.', 'Gives 12.3.', '✓ 3 : 2.']),
49: ('A', 'puzzle', ['West 200, north 100, east 300, south 100.', 'Net: 100 m east of the start.'], ['✓ 100 m.', 'Wrong.', 'Wrong.', 'Wrong.']),
50: ('D', 'area', ['C/d = π ≈ 22/7.'], ['Wrong.', 'Wrong.', 'Reversed.', '✓ 22 : 7.']),
51: ('B', 'ratio', ['a : b : c = 10 : 15 : 21.', 'c = 42 → unit 2 → a = 20.'], ['Wrong.', '✓ 20.', 'Wrong.', 'Wrong.']),
88: ('C', 'alpha', ['Each term moves the first symbol to the end.', '!+?@ → +?@!.'], ['First term again.', 'Wrong.', '✓ +?@!.', 'Wrong.']),
89: ('B', 'alpha', ['Each letter +2: A→C, N→P, G→I, L→N, E→G.', 'PLANE → R N C P G.'], ['Last two swapped.', '✓ RNCPG.', 'Wrong.', 'Wrong.']),
90: ('B', 'vol', ['V = πR²h − πr²h = πh(R² − r²).'], ['Wrong.', '✓ πh(R² − r²).', 'Wrong.', 'Wrong.']),
91: ('C', 'work', ['3 days together: 3(1/12 + 1/20) = 3 × 8/60 = 2/5.', 'Rest 3/5 by B: 3/5 × 20 = 12 days.'], ['Wrong.', 'Wrong.', '✓ 12.', 'Wrong.']),
92: ('B', 'alpha', ['Letters are the digits in reverse as alphabet positions: 216 → 6,1,2 → f,a,b.', '237 → 7,3,2 → g,c,b.'], ['Wrong.', '✓ gcb.', 'Wrong.', 'Wrong.']),
94: ('C', 'hcf', ['15 × 13 = 195, 11 × 13 = 143.'], ['Wrong.', 'Wrong.', '✓ 195, 143.', 'Wrong.']),
95: ('B', 'simp', ['= (x − 5)(x + 2)/[(x − 5)(x + 4)] × (x² − 2x + 4)/[(x + 2)(x² − 2x + 4)].', 'Cancel → 1/(x + 4).'], ['Inverted.', '✓ 1/(x + 4).', 'Wrong.', 'Wrong.']),
96: ('D', 'pct', ['5000 × 1.3 = ₹6,500.'], ['40%.', '10%.', '30% decrease.', '✓ ₹6,500.']),
97: ('B', 'simp', ['(−5)(4)(2) = −40; × (−1/2) = 20; × 3/4 = 15.'], ['Wrong.', '✓ 15.', 'Wrong.', 'Wrong.']),
98: ('A', 'simp', ['66x = 42y → y = 11x/7.', '4x + 55x/7 = 83 → x = 7, y = 11 → y − x = 4.'], ['✓ 4.', 'Wrong.', 'Wrong.', 'Wrong.']),
99: ('D', 'area', ['New area = 2l × 3b = 6lb.', 'Perimeter change depends on l and b.'], ['Not always.', 'Not always.', 'Wrong.', '✓ Area × 6.']),
100: ('A', 'vol', ['Cylinder πr²h, cone (1/3)πr²h → 3 : 1.'], ['✓ 3 : 1.', 'Reversed.', 'Wrong.', 'Wrong.']),
}

SQ = {P + str(k): v for k, v in _Q.items()}
A = {P + str(k): v for k, v in _A.items()}
MIS = {}
