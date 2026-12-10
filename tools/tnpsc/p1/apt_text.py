# Paper I · Part C (Aptitude & Mental Ability): my worked answers for TNPSC past questions.
# A[id] = (answer, topic, [steps], [line for option A, B, C, D])  – the right option's line starts with ✓
# IMG = questions whose maths did not survive text extraction: shown as a crop of the printed page.

IMG = {'2025jul.187', '2025jul.190', '2025jul.191', '2025jul.192', '2025jul.194', '2025jul.197', '2025jul.181', '2025jul.186',
       '2025mar.179', '2025mar.183', '2025mar.184', '2025mar.185', '2025mar.188', '2025mar.192', '2025mar.193', '2025mar.198', '2025mar.199',
       '2024nov.176', '2024nov.177', '2024nov.178', '2024nov.181', '2024nov.188', '2024nov.193', '2024nov.194', '2024nov.195', '2024nov.197', '2024nov.198'}

A = {
# ---------------- 2025 July (CTS Interview Posts) ----------------
'2025jul.176': ('C', 'work', ['Work rates 1/5 : 1/6 : 1/10 = 6 : 5 : 3 (multiply by 30).', 'Total 14 parts → ₹28,000 ÷ 14 = ₹2,000 a part.', 'X = 12,000, Y = 10,000, Z = 6,000.'],
    ['Swaps X and Y – the fastest worker (X) must get the most.', 'Reverses the order: gives the slowest worker the most.', '✓ 6 : 5 : 3 parts of ₹2,000.', 'Shares 10 : 14 : 4 do not match the rates.']),
'2025jul.177': ('C', 'work', ['Man + woman do 1/5 + 1/10 = 3/10 of the work a day.', 'Left for boys in 1 day: 7/10. One boy does 1/20.', 'Boys = (7/10) ÷ (1/20) = 14.'],
    ['12 boys do only 12/20 = 6/10.', '13 boys do 13/20 – still short of 7/10.', '✓ 14 × 1/20 = 7/10 exactly.', '15 boys is more than needed.']),
'2025jul.178': ('C', 'work', ['Add the three pairs: 2(A+B+C) = 1/40 + 1/48 + 1/60 = 15/240 = 1/16.', 'A+B+C = 1/32 → 32 days.'],
    ['27 days is a guess, not from the sum.', '30 days ignores the halving step.', '✓ 2(A+B+C) = 1/16 → 32 days.', '25 days is too fast.']),
'2025jul.179': ('A', 'vol', ['Base area = 9 × 12 = 108 m². Volume = 9 × 160 = 1440 m³.', 'V = ⅓ × base × h → h = 3 × 1440 ÷ 108 = 40 m.'],
    ['✓ h = 3V/area = 40 m.', '30 m forgets part of the ⅓ factor.', '50 m is too high.', '10 m treats the cone like a cylinder with the wrong area.']),
'2025jul.180': ('B', 'area', ['Joined end to end: a cuboid 9 × 3 × 3 cm.', 'TSA = 2(9×3 + 3×3 + 9×3) = 2(27 + 9 + 27) = 126 cm².'],
    ['576 has no link to these sizes.', '✓ 2(lb + bh + hl) = 126 cm².', '224 is not from the cuboid.', '228 is not from the cuboid.']),
'2025jul.181': ('D', 'ci', ['Meena × (1+r)¹⁰ = Janani × (1+r)¹² → Meena/Janani = (1+r)² = (13/12)² = 169/144 (r = 8⅓% = 1/12).', 'Total 313 parts of ₹1,000 → Janani 1,44,000, Meena 1,69,000.'],
    ['Ratio 202 : 111 is not a square ratio.', 'Ratio 200 : 113 is not (13/12)².', 'Wrong order and wrong ratio.', '✓ 144 : 169 = (12 : 13)², Janani first.']),
'2025jul.182': ('B', 'ci', ['Scheme X: P[(1.2)² − 1] = 0.44P = 1804 → P = 4100.', 'Scheme Y: 4100 × [(1.25)² − 1] = 4100 × 0.5625 = 2306.25.'],
    ['1640.25 uses the wrong principal.', '✓ 4100 × 0.5625 = 2306.25.', '1815.25 is too close to X’s interest.', '2002.25 is not from 0.5625 × 4100.']),
'2025jul.183': ('A', 'si', ['SI = PNR/100 → 3600 = P × 12 × 5 / 100 = 0.6P.', 'P = 6000.'],
    ['✓ 3600 ÷ 0.6 = ₹6,000.', '₹3,000 gives SI 1800.', '₹5,000 gives SI 3000.', '₹4,000 gives SI 2400.']),
'2025jul.184': ('D', 'si', ['SI = 79,040 − 52,000 = 27,040.', 'R = 27,040 × 100 ÷ (52,000 × 4) = 13%.'],
    ['10% gives SI 20,800.', '11% gives SI 22,880.', '12% gives SI 24,960.', '✓ 13% gives SI 27,040.']),
'2025jul.185': ('C', 'ratio', ['Students : teachers : admins = 1500 : 50 : 5 = 300 : 10 : 1.', '1800 students → 60 teachers, 6 administrators.'],
    ['80 : 8 would need 2400 students.', '55 : 5 breaks the 10 : 1 ratio.', '✓ 1800/30 = 60 and 60/10 = 6.', '70 : 7 would need 2100 students.']),
'2025jul.186': ('B', 'hcf', ['Co-prime → HCF = 1, so LCM = product = 119.'],
    ['1 is their HCF, not LCM.', '✓ LCM = 119 ÷ 1 = 119.', '19 is not even a factor of 119 (119 = 7 × 17).', 'LCM equals HCF only when the numbers are equal.']),
'2025jul.187': ('C', 'hcf', ['45(x⁴ − x³) = 3²·5·x³(x − 1). 60(x⁴ − 3x³ + 2x²) = 2²·3·5·x²(x − 1)(x − 2).', 'LCM = 2²·3²·5·x³(x − 1)(x − 2) = 180x³(x − 1)(x − 2).'],
    ['(x + 1) is not a factor of either.', '120 and (x + 1) are both wrong.', '✓ highest powers of every factor.', '120 misses the 3² from 45.']),
'2025jul.188': ('C', 'hcf', ['425 = 5²·17, 255 = 3·5·17, 4131 = 3⁵·17.', 'Common factor = 17.'],
    ['13 does not divide 425.', '7 does not divide 425.', '✓ 17 divides all three.', '21 does not divide 425.']),
'2025jul.189': ('B', 'hcf', ['408 = 2³·3·17, 1190 = 2·5·7·17, 1734 = 2·3·17², 2890 = 2·5·17².', 'HCF = 2 × 17 = 34.'],
    ['17 is common but 2 is common too.', '✓ 2 × 17 = 34.', '2 alone misses the 17.', '51 = 3·17 but 3 does not divide 1190.']),
'2025jul.190': ('B', 'simp', ['BODMAS with “of” first: 7 ÷ (3 × ¼) = 28/3.', '(¾ ÷ ⅘) × 6/5 = 15/16 × 6/5 = 9/8.', '⅔ ÷ (¾ × ⅔) = ⅔ ÷ ½ = 4/3.', '28/3 × 9/8 ÷ 4/3 = 63/8 = 7⅞.'],
    ['8⅞ – one step slipped by 1.', '✓ 63/8 = 7⅞.', '8 6/7 has the wrong denominator.', '7 6/7 has the wrong denominator.']),
'2025jul.191': ('A', 'series', ['a = 1, d = 7/4 − 1 = 3/4.', 'S₂₀ = 20/2 × [2 + 19 × ¾] = 10 × 65/4 = 325/2.'],
    ['✓ 10 × 16.25 = 162.5 = 325/2.', '315/2 uses 18 × d.', '335/2 adds an extra term.', '352/2 is digits swapped.']),
'2025jul.192': ('A', 'series', ['1³ + … + k³ = [k(k+1)/2]² = 44100.', 'So 1 + 2 + … + k = √44100 = 210.'],
    ['✓ √44100 = 210.', '201 is digits swapped.', '200 is a rounding guess.', '221 is not a square root of 44100.']),
'2025jul.193': ('B', 'series', ['3, 6, …, 111: n = (111 − 3)/3 + 1 = 37.'],
    ['36 forgets the “+1”.', '✓ (l − a)/d + 1 = 37.', '38 adds one too many.', '35 is two short.']),
'2025jul.194': ('B', 'series', ['n(n + 1)/2 = 666 → n² + n − 1332 = 0 → n = 36.'],
    ['−37 is the other root; a count cannot be negative.', '✓ 36 × 37 / 2 = 666.', '37 gives 703.', '38 gives 741.']),
'2025jul.195': ('B', 'alpha', ['Split in order: HE · ART · LESS = 3 words, every letter used once.'],
    ['2 words (HEART · LESS) is possible but not the most.', '✓ HE, ART, LESS.', 'No way to make 4 real words.', 'No way to make 5.']),
'2025jul.196': ('B', 'alpha', ['Z = 52 = 2 × 26, so each word = 2 × (sum of letter places). CAT = 2(3 + 1 + 20) = 48 ✓.', 'BAT = 2(2 + 1 + 20) = 46.'],
    ['44 would be a sum of 22.', '✓ 2 × 23 = 46.', '48 is CAT itself.', '40 would be a sum of 20.']),
'2025jul.197': ('A', 'simp', ['4 B 3 C 5 A 30 D 2 → 4 − 3 × 5 + 30 ÷ 2.', '= 4 − 15 + 15 = 4.'],
    ['✓ BODMAS gives 4.', '8 ignores BODMAS.', '12 adds instead of subtracting.', '16 works left to right.']),
'2025jul.198': ('B', 'alpha', ['6th = F, 14th = N. Midway = 10th letter = J.'],
    ['I is the 9th.', '✓ (6 + 14)/2 = 10th = J.', 'K is the 11th.', 'L is the 12th.']),
'2025jul.199': ('B', 'series', ['1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 → 13th = 233.'],
    ['377 is the 14th.', '✓ 233 is the 13th (starting 1, 1).', '89 is the 11th.', '144 is the 12th (it is the 13th only if you start from 0).']),
'2025jul.200': ('A', 'alpha', ['Blocks: ABC (3), AABBCC (6), AAABBBCCC (9) → 18 letters.', 'Next block AAAABBBBCCCC: 19–22 = A, 23–26 = B → 25th = B.'],
    ['✓ the 25th letter is B (option A).', 'C starts only at the 27th.', 'D never appears.', 'A runs only to the 22nd.']),

# ---------------- 2025 March (CTS Interview Posts – II) ----------------
'2025mar.176': ('D', 'work', ['A+B = 1/24, B+C = 1/16, A+C = 1/12 → 2(A+B+C) = (2+3+4)/48 = 9/48.', 'A+B+C = 3/32. A = 3/32 − 1/16 = 1/32 → 32 days.'],
    ['24 days is A+B together.', '36 days is not from the sums.', '30 days is a guess.', '✓ A alone = 1/32 → 32 days.']),
'2025mar.177': ('D', 'work', ['Students ∝ length ÷ days: 81 × (120/360) × (48/9) = 81 × ⅓ × 16/3 = 144.'],
    ['60 inverts the days ratio.', '96 is not from the proportion.', '90 is not from the proportion.', '✓ fewer days need more students: 144.']),
'2025mar.178': ('D', 'ratio', ['Earnings ∝ days × wage: 4×6 : 6×5 : 7×6 = 24 : 30 : 42 (total 96).', 'C = 42/96 × 1920 = 840.'],
    ['360 is nobody’s share.', '480 is A’s share (24/96 × 1920).', '720 is nobody’s share (B gets 600).', '✓ C = 42 parts of ₹20 = ₹840.']),
'2025mar.179': ('B', 'vol', ['V = ⅓πr²h with h = 3r → V = ⅓πr²(3r) = πr³.'],
    ['πr² is an area, not a volume.', '✓ πr³.', 'πr²h is a cylinder’s volume.', '⅓πh³ puts h where r should be.']),
'2025mar.180': ('B', 'area', ['TSA = 6a² = 726 → a² = 121.', 'LSA = 4a² = 484 cm².'],
    ['384 is not 4 × 121.', '✓ 4 × 121 = 484 cm².', '464 is not 4 × 121.', '364 is not 4 × 121.']),
'2025mar.181': ('A', 'ci', ['P × (1.1)³ = 1331 → P = 1331 ÷ 1.331 = 1000.'],
    ['✓ 1000 × 1.331 = 1331.', '1100 gives 1464.1.', '980 gives 1304.4.', '1020 gives 1357.6.']),
'2025mar.182': ('C', 'ci', ['For 2 years: CI − SI = P(R/100)² → 32 = 5000 × R²/10000.', 'R² = 64 → R = 8%.'],
    ['4% gives a difference of 8.', '2% gives 2.', '✓ 8% gives 32.', '6% gives 18.']),
'2025mar.183': ('A', 'si', ['SI = 6720 − 5600 = 1120. T = 1120 × 100 ÷ (5600 × 6) = 3⅓ years.'],
    ['✓ 3⅓ years.', '2½ years gives SI 840.', '4⅓ years gives SI 1456.', '6⅓ years is far too long.']),
'2025mar.184': ('A', 'si', ['SI = 20,790 − 13,500 = 7,290. R = 7290 × 100 ÷ (13500 × 4.5) = 12%.'],
    ['✓ 12%.', '15% gives SI 9,112.50.', '20% gives SI 12,150.', '10% gives SI 6,075.']),
'2025mar.185': ('A', 'ratio', ['Make b the same: a:b = 5:9 = 20:36, b:c = 4:7 = 36:63.', 'a:b:c = 20:36:63.'],
    ['✓ 20 : 36 : 63.', 'Reversed (c : b : a).', 'Order mixed.', 'b and c swapped.']),
'2025mar.186': ('A', 'hcf', ['They toll together every LCM(2, 4, 6, 8, 10, 12) = 120 s.', '30 min = 1800 s → 1800/120 = 15 times, plus the first toll at the start = 16.'],
    ['✓ 15 + 1 = 16.', '14 is two short.', '19 is too many.', '13 is too few.']),
'2025mar.187': ('D', 'hcf', ['LCM(20, 25, 30) = 300 = 2²·3·5². Make every power even: ×3 → 900 = 30².'],
    ['400 is not divisible by 30.', '9000 is not a perfect square.', '3000 is not a perfect square.', '✓ 900 = 30², divisible by all three.']),
'2025mar.188': ('B', 'hcf', ['3t² + 2t − 8 = (3t − 4)(t + 2). 12t² − 22t + 8 = 2(3t − 4)(2t − 1).', 'Common factor: 3t − 4.'],
    ['That is the LCM, not the HCF.', '✓ (3t − 4) is the only common factor.', '(2t + 1)(3t + 4) are not factors.', '(3t + 4) has the wrong sign.']),
'2025mar.189': ('C', 'hcf', ['L + H = 592, L − H = 518 → L = 555, H = 37.', 'Numbers = 37a, 37b with a + b = 8 and ab = 555/37 = 15 → 3 and 5 → 111 and 185.'],
    ['101 and 195 are not multiples of 37.', '296 is the sum, not a number.', '✓ 111 + 185 = 296, HCF 37, LCM 555.', '296 and 185 add to 481.']),
'2025mar.190': ('B', 'pct', ['Girls = 14% of 50 = 7. Boys = 43.'],
    ['7 is the number of girls.', '✓ 50 − 7 = 43.', '36 uses 28%.', '34 uses 32%.']),
'2025mar.191': ('A', 'series', ['Pattern n³ − n²: 2→4, 3→18, 4→48, 5→100, 6→180, 7→294, 8→448.'],
    ['✓ 4³ − 4² = 48.', '24 does not fit n³ − n².', '16 does not fit.', '12 does not fit.']),
'2025mar.192': ('A', 'series', ['a = 1, d = 4: Sₙ = n/2 [2 + 4(n − 1)] = n(2n − 1) = 190 → n = 10.'],
    ['✓ 10 × 19 = 190.', '20 terms sum to 780.', '100 terms is far too many.', '190 confuses the sum with the count.']),
'2025mar.193': ('A', 'series', ['11 to 31 = 21 terms. Sum = 21 × (11 + 31)/2 = 441.'],
    ['✓ 21 × 21 = 441.', '496 is 1 + … + 31.', '55 is 1 + … + 10.', '465 counts one term wrong.']),
'2025mar.194': ('B', 'series', ['3 = 1²×3, 20 = 2²×5, 63 = 3²×7, 144 = 4²×9, 275 = 5²×11 → next 6²×13 = 468.'],
    ['354 breaks the pattern.', '✓ 36 × 13 = 468.', '548 breaks the pattern.', '554 breaks the pattern.']),
'2025mar.195': ('B', 'alpha', ['Sum of letter places: ARE = 1 + 18 + 5 = 24 ✓, DOG = 4 + 15 + 7 = 26 ✓.', 'WAS = 23 + 1 + 19 = 43.'],
    ['42 is one short.', '✓ 23 + 1 + 19 = 43.', '44 is one over.', '41 is two short.']),
'2025mar.196': ('D', 'alpha', ['DAY → ADV: D −3 = A, A +3 = D, Y −3 = V.', 'SUN → S −3 = P, U +3 = X, N −3 = K → PXK.'],
    ['GXK shifts S the wrong way.', 'PUK leaves U unchanged.', 'PXQ shifts N the wrong way.', '✓ PXK.']),
'2025mar.197': ('D', 'puzzle', ['Each question has 4 choices: 4 × 4 × 4 = 64 ways.'],
    ['4 counts one question only.', '3 counts questions, not ways.', '12 adds instead of multiplying.', '✓ 4³ = 64.']),
'2025mar.198': ('A', 'alpha', ['√Y + B^C = √25 + 2³ = 5 + 8 = 13.', 'E + F = 5 + 6 = 11; S − F = 13; I + D = 13; J + C = 13.'],
    ['✓ E + F = 11 is the only one ≠ 13.', 'S − F = 19 − 6 = 13.', 'I + D = 9 + 4 = 13.', 'J + C = 10 + 3 = 13.']),
'2025mar.199': ('C', 'puzzle', ['A die has faces 1–6 only, so 9 is impossible → P = 0.'],
    ['9 is not a probability (must be 0 to 1).', '1 means certain.', '✓ impossible event: 0.', '2 is not a probability.']),
'2025mar.200': ('C', 'puzzle', ['Each question has 2 answers: 2 × 2 × 2 = 8.'],
    ['4 is 2 × 2 (two questions only).', '2 counts one question.', '✓ 2³ = 8.', '3 counts questions, not ways.']),

# ---------------- 2024 November (CTS Interview Posts – II) ----------------
'2024nov.176': ('A', 'pct', ['A = 75% of B. B is more than A by 25/75 × 100 = 33⅓%.'],
    ['✓ 25 ÷ 75 = 33⅓%.', '25% is “less than”, from B’s side.', '25⅓% is not from any base.', '33% is the rounded value; 33⅓% is exact.']),
'2024nov.177': ('C', 'simp', ['Numerator: 2 + 1/(3⅘) = 2 + 5/19 = 43/19.', 'Denominator: 1 + ¼ = 5/4 → 1/(5/4) = ⅘ → 3 + ⅘ = 19/5 → 1/(19/5) = 5/19 → 2 + 5/19 = 43/19.', 'x = 1.'],
    ['4 is a guess.', '5 is a guess.', '✓ both parts equal 43/19, so x = 1.', '2 is a guess.']),
'2024nov.178': ('D', 'hcf', ['GCD: smallest power of each: 8 (GCD of 40, 48, 64), x², y², z¹.'],
    ['z² – but 64x²y³z has only z¹.', 'y¹ – but every term has at least y².', 'x¹ – but every term has at least x².', '✓ 8x²y²z.']),
'2024nov.179': ('D', 'hcf', ['Numbers 2x, 3x, 5x → LCM = 30x = 1200 → x = 40 = HCF.'],
    ['80 gives LCM 2400.', '50 gives LCM 1500.', '60 gives LCM 1800.', '✓ x = 40.']),
'2024nov.180': ('A', 'hcf', ['Numbers 2x and 3x → LCM 6x = 24 → x = 4 → 8 and 12 → sum 20.'],
    ['✓ 8 + 12 = 20.', '24 is the LCM.', '16 is not 5x.', '12 is one of the numbers.']),
'2024nov.181': ('C', 'hcf', ['LCM of fractions = LCM of numerators ÷ HCF of denominators = LCM(2, 3, 7, 9) ÷ HCF(3, 5, 9, 13) = 126 ÷ 1.'],
    ['21 misses the 2 and a 3.', '28 is not a multiple of 9.', '✓ 126.', '42 is not a multiple of 9.']),
'2024nov.182': ('A', 'ratio', ['1 hour = 3600 s → 3600 : 9 = 400 : 1.'],
    ['✓ 400 : 1.', 'Reversed.', 'Forgets to convert hours to seconds.', 'Reversed and not converted.']),
'2024nov.183': ('A', 'ratio', ['1 kg = 1000 g → 1000 : 10 = 100 : 1.'],
    ['✓ 100 : 1.', 'Reversed.', '50 : 2 = 25 : 1.', '1000 : 1 forgets the 10 g.']),
'2024nov.184': ('B', 'si', ['SI = 25,000 × 8 × 3 / 100 = 6,000.'],
    ['12,000 doubles it.', '✓ ₹6,000.', '8,000 uses 4 years.', '4,000 uses 2 years.']),
'2024nov.185': ('C', 'si', ['One year’s SI = 854 − 815 = 39. Sum = 815 − 3 × 39 = 698.'],
    ['650 is too low.', '690 is not 815 − 117.', '✓ 815 − 117 = 698.', '700 is rounded.']),
'2024nov.186': ('B', 'ci', ['CI − SI (2 years) = P(R/100)² → 40 = 16000 × R²/10000 → R² = 25 → 5%.'],
    ['4.5% gives 32.4.', '✓ 5%.', '5.5% gives 48.4.', '6% gives 57.6.']),
'2024nov.187': ('A', 'ci', ['Two years earlier: 801900 ÷ (1.08)² = 801900 ÷ 1.1664 = 687500.'],
    ['✓ 687500 × 1.1664 = 801900.', '687600 is off by 100.', '687700 is off.', '687800 is off.']),
'2024nov.188': ('B', 'vol', ['V₁/V₂ = r₁²h / (r₂² × 4h) = 8/9 → r₁²/r₂² = 32/9 → r₁ : r₂ = 4√2 : 3.'],
    ['3√2 : 3 gives r² ratio 2 : 1.', '✓ √32 = 4√2.', '5√2 : 4 does not give 32/9.', '5√2 : 5 does not give 32/9.']),
'2024nov.189': ('C', 'vol', ['5x · 3x · 2x = 30x³ = 1920 → x³ = 64 → x = 4. Length = 20 cm.'],
    ['18 cm is not 5 × 4.', '19 cm is not 5 × 4.', '✓ 5 × 4 = 20 cm.', '21 cm is not 5 × 4.']),
'2024nov.190': ('C', 'area', ['Square 14 × 14 = 196. Biggest circle has r = 7: 22/7 × 49 = 154.', 'Left over = 42 sq. units.'],
    ['40 is not 196 − 154.', '41 is not 196 − 154.', '✓ 196 − 154 = 42.', '43 is not 196 − 154.']),
'2024nov.191': ('A', 'work', ['P alone in 5 days does 5/40 = ⅛. So together they did ⅞.', 'Together rate = 1/40 + 1/60 = 1/24 → ⅞ × 24 = 21 days.'],
    ['✓ 21 days.', '20 days does only 20/24.', '22 days does more than ⅞.', '23 days does more than ⅞.']),
'2024nov.192': ('D', 'work', ['Rates 1/8 : 1/12 : 1/16 = 6 : 4 : 3 (×48). Y = 4/13 × 26,000 = 8,000.'],
    ['10,000 is not a 13th part.', '12,000 is X’s share.', '6,000 is Z’s share.', '✓ Y = ₹8,000.']),
'2024nov.193': ('A', 'puzzle', ['Rule a × b − (b − a): 3×7 − 4 = 17 ✓, 5×8 − 3 = 37 ✓.', '6 × 7 − 1 = 41.', '⚠ If you read the subtractions as 4, 3, 2 instead, you get 40 – TNPSC’s final key decides.'],
    ['✓ 42 − (7 − 6) = 41.', '39 fits no rule.', '40 comes from reading the subtractions as 4, 3, 2.', '38 fits no rule.']),
'2024nov.194': ('B', 'puzzle', ['The big triangle is cut into 4 rows of small triangles.', 'Lines in each of the three directions: 4 (3 inside + 1 side) → 3 × 4 = 12.'],
    ['10 misses two lines.', '✓ 4 + 4 + 4 = 12.', '13 counts one line twice.', '11 misses one line.']),
'2024nov.195': ('D', 'puzzle', ['Same faces: (1,1)…(6,6) = 6 out of 36 → 1/6.'],
    ['5/6 is “different faces”.', '31/36 is not from this count.', '6/216 is for three dice.', '✓ 6/36 = 1/6.']),
'2024nov.196': ('C', 'alpha', ['A(1) → B(2), B(2) → E(5), C(3) → J(10): n → n² + 1.', 'C → 10 = J, D → 17 = Q, E → 26 = Z → JQZ.'],
    ['JOZ: D → 17 is Q, not O.', 'JOY: two letters wrong.', '✓ JQZ.', 'JQK: E → 26 is Z, not K.']),
'2024nov.197': ('B', 'alpha', ['Product of letter places: DOG = 4 × 15 × 7 = 420, CAT = 3 × 1 × 20 = 60 → 7 ✓.', 'BULL = 2 × 21 × 12 × 12 = 6048, PIG = 16 × 9 × 7 = 1008 → 6.'],
    ['8 is not 6048/1008.', '✓ 6048 ÷ 1008 = 6.', '10 is not 6048/1008.', '7 is the given DOG/CAT.']),
'2024nov.198': ('A', 'series', ['I = 9 … O = 15. 9³ + … + 15³ = (1³ + … + 15³) − (1³ + … + 8³) = 120² − 36² = 14400 − 1296 = 13104.'],
    ['✓ 13104.', '13004 is 100 short.', '12104 is 1000 short.', '13114 is 10 over.']),
'2024nov.199': ('A', 'alpha', ['Letters A, D, G, J, M (+3). Numbers 17, 10, 14, 7, 11: −7, +4, −7, +4.'],
    ['✓ J7.', 'K is not 3 after G.', 'J is right but 4 breaks −7.', 'K is not 3 after G.']),
'2024nov.200': ('C', 'series', ['+7, −3, +7, −3: 91, 98, 95, 102, 99, 106, 103, 110.'],
    ['110, 107 skips the −3 first.', '127, 124 jumps too far.', '✓ 103, 110.', '101, 108 subtracts 5.']),
}

# ---------------- scanned answer-key copies (ticks = TNPSC key); text typed from the page ----------------
SQ = {
'2024ni.101': ('A mother divides Rs. 207 into three parts such that the amounts are in AP and gives them to her three children. The product of the two least amounts is Rs. 4623. Find the amount received by each child.', '64, 69, 74', '65, 69, 73', '67, 69, 71', '68, 69, 70'),
'2024ni.102': ('The LCM of 1/3, 5/6, 2/9, 4/27 is', '20/3', '40/81', '10/18', '40/27'),
'2024ni.103': ('Find the single discount in percentage which is equivalent to two successive discounts of 25% and 20% given for an article.', '30%', '50%', '40%', '20%'),
'2024ni.104': ('Find the next term (number) of the series: 1, 5, 29, ____', '71', '259', '73', '257'),
'2024ni.105': ('In a certain code, we denote RED as 1, BLUE as 2, VIOLET as 3; then ORANGE is denoted as', '4', '6', '3', '5'),
'2024ni.106': ('2 dice having face values 2, 2, 3, 4, 5, 6 are rolled. In how many cases are the face values relatively prime to each other?', '12', '16', '20', '24'),
'2024ni.107': ('If the total surface area of a cone of slant height 25 cm is 704 cm², find its radius.', '7 cm', '25 cm', '32 cm', '−32 cm'),
'2024ni.108': ('Two identical cubes of side 5 cm are joined end to end. Find the total surface area of the resulting cuboid.', '225 cm²', '150 cm²', '250 cm²', '200 cm²'),
'2024ni.109': ('If the numerator of a fraction is increased by 50% and the denominator is decreased by 20%, it becomes 3/5. Find the original fraction.', '3/4', '8/25', '24/25', '3/8'),
'2024ni.110': ('Which one pair of the following is such that the product of the pair is equal to their LCM?', '32, 162', '32, 81', '40, 405', '111, 39'),
'2024ni.111': ('Sum of the incomes of A and B is greater than the sum of the incomes of C and D. Sum of the incomes of A and C equals the sum of the incomes of B and D. A gets half the sum of incomes of B and D. Who gets the highest income?', 'A', 'B', 'C', 'D'),
'2024ni.112': ('Find the ratio of the areas of the incircle and circumcircle of a square.', '2 : 1', '4 : 1', '1 : 2', '1 : 4'),
}
A.update({
'2024ni.101': ('C', 'series', ['Middle term = 207 ÷ 3 = 69. Terms 69 − d, 69, 69 + d.', '(69 − d) × 69 = 4623 → 69 − d = 67 → d = 2 → 67, 69, 71.'],
    ['64 × 69 = 4416, not 4623.', '65 × 69 = 4485.', '✓ 67 × 69 = 4623.', '68 × 69 = 4692.']),
'2024ni.102': ('A', 'hcf', ['LCM of fractions = LCM(1, 5, 2, 4) ÷ HCF(3, 6, 9, 27) = 20 ÷ 3.'],
    ['✓ 20/3.', '40/81 multiplies instead.', '10/18 uses the wrong rule.', '40/27 uses LCM of the denominators.']),
'2024ni.103': ('C', 'pct', ['Price after both = 0.75 × 0.80 = 0.60 of the original → single discount 40%.'],
    ['30% is too small.', '50% is too big.', '✓ 1 − 0.6 = 40%.', '20% is only the second discount.']),
'2024ni.104': ('B', 'series', ['TNPSC’s key is 259. One rule that fits: 1 × 5 = 5, 5 × 6 − 1 = 29, 29 × 9 − 2 = 259.', '⚠ The rule is not clear-cut – in the exam, do not spend long on a series like this.'],
    ['71 fits no simple rule.', '✓ TNPSC key.', '73 fits no simple rule.', '257 is close to the key but is not it.']),
'2024ni.105': ('C', 'alpha', ['Code = number of vowels: RED (E) = 1, BLUE (U, E) = 2, VIOLET (I, O, E) = 3.', 'ORANGE (O, A, E) = 3.'],
    ['4 – ORANGE has 3 vowels.', '6 counts all the letters.', '✓ three vowels.', '5 fits no rule.']),
'2024ni.106': ('B', 'puzzle', ['36 ordered pairs. Count those with HCF 1:', 'each 2 → 3, 5 (2 × 2 = 4); 3 → 2, 2, 4, 5 (4); 4 → 3, 5 (2); 5 → 2, 2, 3, 4, 6 (5); 6 → 5 (1).', 'Total 4 + 4 + 2 + 5 + 1 = 16.'],
    ['12 misses some pairs.', '✓ 16 co-prime pairs.', '20 counts too many.', '24 counts too many.']),
'2024ni.107': ('A', 'area', ['TSA = πr(l + r) = 704 → (22/7) r (25 + r) = 704 → r(25 + r) = 224 → r = 7.'],
    ['✓ 7 × 32 = 224.', '25 cm is the slant height.', '32 cm is 25 + 7.', 'A radius cannot be negative.']),
'2024ni.108': ('C', 'area', ['New cuboid 10 × 5 × 5: TSA = 2(50 + 25 + 50) = 250 cm².'],
    ['225 is not from the cuboid.', '150 is one cube’s TSA.', '✓ 250 cm².', '200 misses two faces.']),
'2024ni.109': ('B', 'pct', ['(1.5x)/(0.8y) = 3/5 → x/y = 3/5 × 0.8/1.5 = 8/25.'],
    ['3/4 gives 1.5×3/(0.8×4) = 1.41.', '✓ 8/25 → 12/20 = 3/5.', '24/25 gives 1.8.', '3/8 gives 0.70.']),
'2024ni.110': ('B', 'hcf', ['Product = LCM only when HCF = 1 (co-prime). 32 = 2⁵ and 81 = 3⁴ share no factor.'],
    ['32 and 162 share 2.', '✓ 32 and 81 are co-prime.', '40 and 405 share 5.', '111 and 39 share 3.']),
'2024ni.111': ('B', 'puzzle', ['A + C = B + D and A = (B + D)/2 → A + C = 2A → C = A.', 'A + B > C + D → B > D. A is the average of B and D, so B is the highest.'],
    ['A is only the average of B and D.', '✓ B > A = C > D.', 'C equals A.', 'D is the lowest.']),
'2024ni.112': ('C', 'area', ['Side a: incircle r = a/2, circumcircle R = a/√2.', 'Areas ∝ r² : R² = a²/4 : a²/2 = 1 : 2.'],
    ['Reversed.', '4 : 1 compares radii wrongly.', '✓ 1 : 2.', '1 : 4 compares the wrong lengths.']),
})

# January 2024 (scanned) paper lives in its own file
import apt_2024jan as _j
A.update(_j.A); SQ.update(_j.SQ); IMG |= _j.IMG
MIS = {**globals().get('MIS', {}), **_j.MIS}

# July 2025: answer changed to the TNPSC tentative key
import key_2025jul as _k
A.update(_k.APT); MIS.update(_k.APT_MIS)

# May 2023 (scanned) paper
import apt_2023may as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)

# Aug 2019 (scanned) paper
import apt_2019aug as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)

# May 2018 (scanned) paper
import apt_2018may as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)

# Feb 2018 (scanned) paper
import apt_2018feb as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)

# Oct 2017 (scanned) paper
import apt_2017oct as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)

# Notfn 09/2024 (scanned) paper, Q149-161
import apt_2024ni as _m
A.update(_m.A); SQ.update(_m.SQ); IMG |= _m.IMG; MIS.update(_m.MIS)
MIS['2024ni.104'] = 'TNPSC final key accepts B or C (B/C).'
