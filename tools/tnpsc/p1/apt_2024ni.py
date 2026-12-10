# Paper I Aptitude · CTS Notfn 09/2024 (CTNGS/2024), Q149–161. Q101–112 are in apt_text.py. Scanned key copy.
P = '2024ni.'
IMG = set()

_Q = {
149: ('The perimeters of two squares are 40 cm and 32 cm. Find the perimeter of a third square whose area equals the difference of the areas of the two squares.', '12 cm', '24 cm', '36 cm', '48 cm'),
150: ("A family has a man and his wife, their two sons and their wives. Every son's family also has two daughters. How many female members are there in the family?", '7', '6', '5', '4'),
151: ('If x² + 4y² = 4xy, then x : y is', '1 : 2', '2 : 1', '1 : 4', '4 : 1'),
152: ('In an A.P. the fourth and seventh terms are 3a + 2d and 4a + 4d. What is the nineteenth term?', '8a + 12d', '7a + 12d', '8a + 13d', '7a + 13d'),
153: ('If HOME is written as IQPI, how will ACID be written?', 'BDKG', 'BDLH', 'BELH', 'BEKG'),
154: ('When a die is rolled, find the probability of getting a number greater than 6.', '1', '1/3', '0', '1/2'),
155: ('A is twice as fast as B and thrice as fast as C. A and B together can do a work in 10 days. In how many days will C alone finish it?', '20', '30', '60', '45'),
156: ('Find the compound interest: P = Rs. 12,000, r = 8% p.a., n = 2¼ years, compounded yearly.', 'Rs. 2261.74', 'Rs. 2266.74', 'Rs. 2271.74', 'Rs. 2276.74'),
157: ('In how many years will a sum double itself at 20% per annum simple interest?', '5 years 3 months', '5 years', '5 years 6 months', '5 years 9 months'),
158: ('In an examination 80% passed in Science, 85% in Mathematics and 75% passed both. If 40 students failed in both subjects, find the total number of students who appeared.', '100', '200', '300', '400'),
159: ('When the digits of each number are arranged in descending order, which number becomes the highest? 1089, 8769, 9159, 9249', '1089', '8769', '9159', '9249'),
160: ('In two circles, arcs of the same length subtend angles of 60° and 75° at the centre. Find the ratio of their radii.', '4 : 5', '1 : 2', '2 : 1', '5 : 4'),
161: ('The HCF of two successive even numbers is', '1', '4', '3', '2'),
}

_A = {
149: ('B', 'area', ['Sides 10 and 8 → areas 100 and 64 → difference 36.', 'Side 6 → perimeter 24 cm.'], ['Wrong.', '✓ 24 cm.', 'That is the area.', 'Wrong.']),
150: ('A', 'puzzle', ['Wife 1 + two daughters-in-law 2 + four granddaughters 4 = 7.'], ['✓ 7.', 'Missed the wife.', 'Wrong.', 'Wrong.']),
151: ('B', 'ratio', ['x² − 4xy + 4y² = 0 → (x − 2y)² = 0 → x = 2y.'], ['Reversed.', '✓ 2 : 1.', 'Wrong.', 'Wrong.']),
152: ('A', 'series', ['Common difference = (T7 − T4)/3 = (a + 2d)/3.', 'T19 = T7 + 12 × (a + 2d)/3 = 4a + 4d + 4a + 8d = 8a + 12d.'], ['✓ 8a + 12d.', 'Wrong.', 'Wrong.', 'Wrong.']),
153: ('C', 'alpha', ['+1, +2, +3, +4: A→B, C→E, I→L, D→H.'], ['Wrong.', 'Wrong.', '✓ BELH.', 'Wrong.']),
154: ('C', 'puzzle', ['A die has 1 to 6 only – impossible event, probability 0.'], ['Sure event.', 'Wrong.', '✓ 0.', 'Wrong.']),
155: ('D', 'work', ['Rates A : B : C = 6 : 3 : 2.', 'A + B = 9 units/day × 10 = 90 units. C: 90 ÷ 2 = 45 days.'], ['Wrong.', 'A alone = 15; B = 30.', 'Wrong.', '✓ 45.']),
156: ('D', 'ci', ['2 years: 12000 × 1.08² = 13996.80.', '¼ year: × (1 + 0.08/4) = × 1.02 → 14276.74. CI = 2276.74.'], ['Wrong.', 'Wrong.', 'Wrong.', '✓ 2276.74.']),
157: ('B', 'si', ['SI = P → P × 20 × T/100 = P → T = 5.'], ['Wrong.', '✓ 5 years.', 'Wrong.', 'Wrong.']),
158: ('D', 'pct', ['Passed at least one = 80 + 85 − 75 = 90%.', 'Failed both = 10% = 40 → total 400.'], ['Wrong.', 'Wrong.', 'Wrong.', '✓ 400.']),
159: ('C', 'puzzle', ['9810, 9876, 9951, 9942 → 9951 is highest → 9159.'], ['9810.', '9876.', '✓ 9951 – highest.', '9942.']),
160: ('D', 'area', ['Arc = rθ is equal → r₁ : r₂ = θ₂ : θ₁ = 75 : 60 = 5 : 4.'], ['Reversed.', 'Wrong.', 'Wrong.', '✓ 5 : 4.']),
161: ('D', 'hcf', ['They differ by 2 and both are even → HCF = 2.'], ['Odd successive numbers.', 'Not always.', 'Never.', '✓ 2.']),
}

SQ = {P + str(k): v for k, v in _Q.items()}
A = {P + str(k): v for k, v in _A.items()}
MIS = {
}
