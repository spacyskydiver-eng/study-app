"""Professional Skills for Biosciences (BIO-4008Y): Workbook 6.

Every question in the module's own Maths Workbook that is not already in Workbook 1, 2 or 3
(the papers Alex has completed) or in Workbook 5 questions 101-120 (the ones he has attempted).
Read from the workbook .docx on 6 Dec 2026. Each stem is tagged with its chapter and question
number so it can be checked against the official Chapter answers on Blackboard.

Answers are worked here, not official. Every value is computed in this file.
Run:  python3 content/exams/make_maths.py
"""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_genetics import mcq, num, Q, text, P  # noqa: E402

IMG = 'assets/exam-img/'

W6 = [
# ---------------------------------------------------------------- Chapter 1
 Q('', mcq('Ch1 Q1b. Make x the subject of y = mx.',
     ['x = y/m', 'x = ym', 'x = m/y', 'x = y - m'], 0,
     'Divide both sides by m.')),
 Q('', mcq('Ch1 Q1c. Make x the subject of y/d = dx/a.',
     ['x = ay/d²', 'x = ya/d', 'x = yd/a', 'x = d²/(ay)'], 0,
     'Multiply both sides by a: ay/d = dx. Divide by d: x = ay/d².')),
 Q('', mcq('Ch1 Q1d. Make x the subject of a² + xy = 5b.',
     ['x = (5b − a²)/y', 'x = 5b/y − a²', 'x = (5b + a²)/y', 'x = y(5b − a²)'], 0,
     'Subtract a² from both sides, then divide the whole of the remaining side by y.')),
 Q('', mcq('Ch1 Q2a. Make s the subject of v² = u² + 2as.',
     ['s = (v² − u²)/2a', 's = (v² + u²)/2a', 's = 2a/(v² − u²)', 's = v²/2a − u²'], 0,
     'Subtract u², then divide the whole numerator by 2a.')),
 Q('', mcq('Ch1 Q2b. Make a the subject of 2s = 2ut + at².',
     ['a = (2s − 2ut)/t²', 'a = 2s/t² − 2ut', 'a = (2s + 2ut)/t²', 'a = t²/(2s − 2ut)'], 0,
     'Subtract 2ut from both sides, then divide by t².')),
 Q('', mcq('Ch1 Q2c. Make u the subject of s = ut + ½at².',
     ['u = (s − ½at²)/t', 'u = s/t − ½at²', 'u = (s + ½at²)/t', 'u = t(s − ½at²)'], 0,
     'Subtract ½at², then divide by t.')),
 Q('', mcq('Ch1 Q2d. Make y the subject of (y − x)/2x = 3z.',
     ['y = 6xz + x', 'y = 6xz − x', 'y = 3z/2x + x', 'y = 2x(3z − x)'], 0,
     'Multiply both sides by 2x: y − x = 6xz. Add x: y = 6xz + x.')),
 Q('', mcq('Ch1 Q3. Rearrange xy = rt to make t the subject.',
     ['t = xy/r', 't = xyr', 't = r/xy', 't = x/(yr)'], 0,
     'Divide both sides by r.')),
 Q('', mcq('Ch1 Q4. Rearrange y = s/(rt) to make t the subject.',
     ['t = s/(yr)', 't = sy/r', 't = yr/s', 't = s/(y + r)'], 0,
     'Multiply both sides by rt: yrt = s. Divide by yr.')),
 Q('', mcq('Ch1 Q6. Rearrange molarity = mass / (molar mass × volume) to make volume the subject.',
     ['volume = mass / (molar mass × molarity)', 'volume = mass × molarity / molar mass',
      'volume = molar mass × molarity / mass', 'volume = mass − molar mass × molarity'], 0,
     'Multiply both sides by volume, then divide by molarity.')),
 Q('', mcq('Ch1 Q7. Rearrange M₁V₁ = M₂V₂ to make V₂ the subject.',
     ['V₂ = M₁V₁/M₂', 'V₂ = M₂/(M₁V₁)', 'V₂ = M₁M₂/V₁', 'V₂ = M₂V₁/M₁'], 0,
     'Divide both sides by M₂.')),
 Q('', mcq('Ch1 Q8a. Rearrange C = 2πr to make r the subject.',
     ['r = C/2π', 'r = 2π/C', 'r = 2πC', 'r = C²/2π'], 0,
     'Divide both sides by 2π. This is the step the bacterium and mushroom questions depend on.')),
 Q('', mcq('Ch1 Q8b. Rearrange A = πr² to make r the subject.',
     ['r = √(A/π)', 'r = A/π²', 'r = √(Aπ)', 'r = A²/π'], 0,
     'Divide by π, then take the square root of the whole of what is left.')),
 Q('', mcq('Ch1 Q9. Rearrange A = ½bh to make h the subject.',
     ['h = 2A/b', 'h = A/2b', 'h = 2Ab', 'h = b/2A'], 0,
     'Multiply both sides by 2, then divide by b.')),

# ---------------------------------------------------------------- Chapter 2
 Q('', num('Ch2 Q3. How many cm are there in 1 m?', 100, unit='cm', rtol=0.001,
     working='1 m = <b>100 cm</b>. Worth knowing cold: centi is not on the equations sheet.')),
 Q('', num('Ch2 Q10. A boletus mushroom approximates to a half sphere with a cylindrical stalk. '
     'The circumference of the top is 32 cm, the stalk is 14 cm long, and the stalk’s circumference '
     'is 7 cm. What is the total volume of the mushroom, in cm³?',
     (2/3)*math.pi*(32/(2*math.pi))**3 + math.pi*(7/(2*math.pi))**2*14, unit='cm³', rtol=0.03,
     working='Cap: r = C/2π = 32 ÷ 6.283 = 5.093 cm. A half sphere is ½ × 4/3 πr³ = 2/3 πr³ = '
             '2/3 × π × 132.1 = 276.7 cm³.<br>Stalk: r = 7 ÷ 6.283 = 1.114 cm. V = πr²h = '
             'π × 1.241 × 14 = 54.6 cm³.<br>Total = <b>331 cm³</b>. Both radii come from a '
             'circumference, which is Ch1 Q8a in use.')),
 Q('', num('Ch2 Q12. A ciliate cell approximates to an ellipsoid, V = 4/3 πabc, with mean axes '
     '10.1, 3.7 and 4.2 µm. A culture contained 4 × 10³ cells ml⁻¹ and the carbon conversion factor '
     'is 150 fg C µm⁻³. What mass of carbon is in the cells of a 50 ml culture? Give the answer in µg.',
     ((4/3)*math.pi*10.1*3.7*4.2)*150*4e3*50/1e9, unit='µg', rtol=0.04,
     working='Volume of one cell = 4/3 π × 10.1 × 3.7 × 4.2 = 657.4 µm³.<br>'
             'Carbon per cell = 657.4 × 150 = 98 610 fg.<br>'
             'Cells in 50 ml = 4 × 10³ × 50 = 2 × 10⁵.<br>'
             'Total = 98 610 × 2 × 10⁵ = 1.97 × 10¹⁰ fg. f is 10⁻¹⁵, so that is 1.97 × 10⁻⁵ g = '
             '<b>19.7 µg</b>.')),

# ---------------------------------------------------------------- Chapter 3
 Q('', num('Ch3 Q3. If your culture had 10⁸ cells ml⁻¹ and you performed a 10⁻⁵ dilution, how many '
     'cells ml⁻¹ are in that dilution?', 1e3, unit='cells ml⁻¹', rtol=0.02,
     working='10⁸ × 10⁻⁵ = <b>10³ cells ml⁻¹</b>.')),
 Q('', num('Ch3 Q4b. In that soil experiment the counts were 10⁻³ 7983, 10⁻⁴ 638, 10⁻⁵ 57, 10⁻⁶ 3, '
     'with 50 µl plated and 0.1 g of soil in 1.0 ml. Using the 10⁻⁴ plate instead of the 10⁻⁵ one, '
     'what cfu g⁻¹ would you calculate?',
     (638/0.05*1e4)*1.0/0.1, unit='cfu g⁻¹', rtol=0.02,
     working='(638 ÷ 0.05) × 10⁴ = 1.276 × 10⁸ cfu ml⁻¹. The 1.0 ml holds 0.1 g, so × 1.0 ÷ 0.1 = '
             '<b>1.28 × 10⁹ cfu g⁻¹</b>. The 10⁻⁵ plate gives 1.14 × 10⁹. The difference is counting '
             'error: 638 is near the top of the countable range where colonies merge, and 57 is low '
             'enough for chance to matter. Plating several replicates at each dilution raises confidence.')),
 Q('', num('Ch3 Part B Q1a. Daphnia are diluted 1/1, 1/2, 1/4 and 1/6, where the 1/1 dilution was '
     '400 Daphnia l⁻¹. What is the prey concentration at the 1/6 dilution?',
     400/6, unit='Daphnia l⁻¹', rtol=0.02,
     working='400 ÷ 6 = <b>66.7 Daphnia l⁻¹</b>. The other three are 400, 200 and 100.')),
 Q('', mcq('Ch3 Part B Q1b. Feeding rates of 48, 26, 12 and 8 Daphnia minnow⁻¹ h⁻¹ were measured at '
     '400, 200, 100 and 66.7 Daphnia l⁻¹. How should the relationship be plotted?',
     ['Feeding rate on y against Daphnia concentration on x',
      'Daphnia concentration on y against feeding rate on x',
      'Feeding rate on y against time on x',
      'Dilution factor on y against feeding rate on x'], 0,
     'The question asks whether feeding rate depends on prey density, so density is the independent '
     'variable and goes on x. The points curve and begin to level off, which is a saturation '
     'relationship rather than a straight line.')),

# ---------------------------------------------------------------- Chapter 4
 Q('', num('Ch4 Q1. Two moles of potassium hydroxide has a mass of 112.22 g. What is the molar mass of KOH?',
     112.22/2, unit='g mol⁻¹', rtol=0.02,
     working='M = m/n = 112.22 ÷ 2 = <b>56.11 g mol⁻¹</b>.')),
 Q('', mcq('Ch4 Q6. When molarity is given the unit M, what does this mean?',
     ['mol per litre of solution', 'mol per kg of solvent', 'mass per litre', 'mass per mole'], 0,
     '1 M = 1 mol l⁻¹, moles of solute per litre of final solution.')),
 Q('', num('Ch4 Q12. You are making 25 mL containing 0.4 mol L⁻¹ (NH₄)₂SO₄ and 0.3 mol L⁻¹ NaCl, '
     'from 2.0 mol L⁻¹ and 1.5 mol L⁻¹ stocks. What volume of the ammonium sulphate stock is needed, in mL?',
     0.4*25/2.0, unit='mL', rtol=0.02,
     working='V₁ = M₂V₂/M₁ = (0.4 × 25) ÷ 2.0 = <b>5 mL</b>. The NaCl works out at 5 mL too, so 15 mL of water.')),
 Q('', num('Ch4 Q13a. 1 L of TRIS-buffered saline contains 87.7 g NaCl (Mr 58.44) and 74.2 g TRIS '
     '(Mr 121.1). What is the molarity of the TRIS?',
     74.2/121.1, unit='M', rtol=0.02,
     working='n = 74.2 ÷ 121.1 = 0.6127 mol in 1 L, so <b>0.613 M</b>. The NaCl is 87.7 ÷ 58.44 = 1.50 M.')),
 Q('', num('Ch4 Q13b(i). How much powdered TRIS (Mr 121.1) is needed for 200 mL of 1 M TRIS? Give the answer in g.',
     1*0.2*121.1, unit='g', rtol=0.02,
     working='n = 1 × 0.2 = 0.2 mol. m = 0.2 × 121.1 = <b>24.2 g</b>.')),
 Q('', num('Ch4 Q13b(ii). How much TRIS is needed for 1 litre of 0.5 M TRIS? Give the answer in g.',
     0.5*121.1, unit='g', rtol=0.02,
     working='n = 0.5 mol. m = 0.5 × 121.1 = <b>60.55 g</b>.')),
 Q('', num('Ch4 Q13b(iii). How much TRIS is needed for 5 mL of 1 mM TRIS? Give the answer in mg.',
     1e-3*5e-3*121.1*1000, unit='mg', rtol=0.03,
     working='n = 1 × 10⁻³ × 5 × 10⁻³ = 5 × 10⁻⁶ mol. m = 5 × 10⁻⁶ × 121.1 = 6.06 × 10⁻⁴ g = '
             '<b>0.61 mg</b>.')),
 Q('', num('Ch4 Q13c. A western blot sample buffer needs TRIS at 0.2 mol L⁻¹. You have a 0.5 mol L⁻¹ '
     'TRIS solution. How much of it do you need to make 50 ml at 0.2 mol l⁻¹? Give the answer in mL.',
     0.2*50/0.5, unit='mL', rtol=0.02,
     working='V₁ = (0.2 × 50) ÷ 0.5 = <b>20 mL</b>, made up to 50 mL.')),

# ---------------------------------------------------------------- Chapter 5
 Q('', mcq('Ch5 Q1a. What is a logarithm?',
     ['The power a base must be raised to in order to give a number',
      'The number a base must be multiplied by to give a number',
      'The root of a number', 'The reciprocal of a number'], 0,
     'logₐ b = c means aᶜ = b. It answers "what power?".')),
 Q('', mcq('Ch5 Q1c. Which two bases are used in biology, and where?',
     ['Base 10 for pH and scales; base e for growth and decay',
      'Base 2 for pH; base 10 for growth', 'Base e for pH; base 2 for growth',
      'Base 10 for everything'], 0,
     'log₁₀ for pH, log scales and orders of magnitude; ln (base e) for exponential growth and '
     'decay, where N = N₀eᵏᵗ linearises to ln N = ln N₀ + kt.')),
 Q('', mcq('Ch5. Simplify log x + log 4 into a single log term.',
     ['log 4x', 'log (x + 4)', '4 log x', 'log x⁴'], 0,
     'Adding logs multiplies the arguments.')),
 Q('', mcq('Ch5. Simplify log a − log ab into a single log term.',
     ['−log b', 'log b', 'log a²b', 'log (a − ab)'], 0,
     'log a − log ab = log(a/ab) = log(1/b) = −log b.')),
 Q('', num('Ch5 Q3 (pH). A solution contains 0.08 mol l⁻¹ acetic acid (pKa 4.7) and 0.03 mol l⁻¹ '
     'sodium acetate. What is the pH? Estimate first whether it is above or below the pKa.',
     4.7+math.log10(0.03/0.08), unit='', rtol=0.02,
     working='More acid than base, so the pH sits below the pKa. pH = 4.7 + log(0.03 ÷ 0.08) = '
             '4.7 + log 0.375 = 4.7 − 0.426 = <b>4.27</b>.')),
 Q('', mcq('Ch5 Q5c. A city grows as Pₙ = 245(1.03)ⁿ at 3 % per year. For a population growing at '
     '5 % per year, how does the equation change?',
     ['Pₙ = 245(1.05)ⁿ', 'Pₙ = 245(0.05)ⁿ', 'Pₙ = 245(5)ⁿ', 'Pₙ = 245 + 1.05n'], 0,
     'The multiplier is 1 + the rate as a decimal, so 3 % is 1.03 and 5 % is 1.05.')),
 Q('', mcq('Ch5 Part B Q1b. Simplify log 6x² − log 3x.',
     ['log 2x', 'log 3x', 'log 2x²', 'log 18x³'], 0,
     'Subtracting logs divides: 6x² ÷ 3x = 2x.')),
 Q('', num('Ch5 Part B Q2. On the log₁₀ scale, where would length C = 4.9 m be placed?',
     math.log10(4.9), unit='', rtol=0.05,
     working='log₁₀ 4.9 = <b>0.69</b>, just under 1.'), img=IMG+'mb5_logscale.png'),
 Q('', num('Ch5 Part B Q2. Where would D = 592 m be placed on that scale?',
     math.log10(592), unit='', rtol=0.04,
     working='log₁₀ 592 = <b>2.77</b>.'), img=IMG+'mb5_logscale.png'),
 Q('', num('Ch5 Part B Q2. Where would E = 3 × 10⁶ m be placed on that scale?',
     math.log10(3e6), unit='', rtol=0.04,
     working='log₁₀(3 × 10⁶) = log 3 + 6 = 0.477 + 6 = <b>6.48</b>.'), img=IMG+'mb5_logscale.png'),

# ---------------------------------------------------------------- Chapter 6
 Q('', mcq('Ch6 Q1. Which of these does NOT give a straight line graph?',
     ['y = x(3x + 1)', 'y = 4x + 3', 'y = 2(5x + 2)', 'y = 4'], 0,
     'y = x(3x + 1) expands to 3x² + x, a quadratic. y = 2(5x + 2) is 10x + 4 with c = 4; '
     'y = 4x + 3 has c = 3; y = 4 is a horizontal line with c = 4.')),
 Q('', mcq('Ch6 Q2. With y = cells ml⁻¹ and x = time (h), which equation shows the highest growth rate?',
     ['y = 2.45x + 4.32', 'y = −5.82x + 0.76', 'y = 1.73x + 9.51', 'They are equal'], 0,
     'Growth rate is the gradient. 2.45 is the largest; −5.82 is a decline. The highest starting '
     'concentration is the largest intercept, which is 9.51.')),
 Q('', num('Ch6 Q3a. For y = x/3 + 1, what is y when x = 0?', 1, unit='', rtol=0.02,
     working='y = 0/3 + 1 = <b>1</b>, which is the y-intercept.')),
 Q('', num('Ch6 Q3c. For y = x/3 + 1, what is x when y = 0?', -3, unit='', rtol=0.02,
     working='0 = x/3 + 1, so x/3 = −1 and x = <b>−3</b>.')),
 Q('', num('Ch6 Q4a. A straight line passes through A(3, 6) and B(0.2, 4). What is the gradient?',
     (6-4)/(3-0.2), unit='', rtol=0.03,
     working='m = (6 − 4) ÷ (3 − 0.2) = 2 ÷ 2.8 = <b>0.71</b>.')),
 Q('', num('Ch6 Q4b. For that line, what is the y-intercept?',
     6-((6-4)/(3-0.2))*3, unit='', rtol=0.04,
     working='c = y − mx = 6 − (0.714 × 3) = <b>3.86</b>, so y = 0.71x + 3.86.')),
 Q('', num('Ch6 Q5a. A straight line passes through A(0.4, 5) and B(3, 1). What is the gradient?',
     (1-5)/(3-0.4), unit='', rtol=0.03,
     working='m = (1 − 5) ÷ (3 − 0.4) = −4 ÷ 2.6 = <b>−1.54</b>.')),
 Q('', num('Ch6 Q5b. For that line, what is the y-intercept?',
     5-((1-5)/(3-0.4))*0.4, unit='', rtol=0.03,
     working='c = 5 − (−1.538 × 0.4) = 5 + 0.615 = <b>5.62</b>, so y = −1.54x + 5.62.')),
 Q('', num('Ch6 Q6b. A line passes through A(8, 2) and B(4, 5). What is its y-intercept?',
     2-(-0.75)*8, unit='', rtol=0.02,
     working='m = (5 − 2) ÷ (4 − 8) = −0.75. c = 2 − (−0.75 × 8) = <b>8</b>, so y = −0.75x + 8.')),
 Q('', num('Ch6 Q7b. DMSP follows y = 0.56x. Methionine is consumed as DMSP is produced, so its line is '
     'perpendicular, and at 5 minutes Met was 18 mol l⁻¹. What is the y-intercept of the Met line?',
     18+(1/0.56)*5, unit='', rtol=0.03,
     working='Perpendicular gradient = −1/0.56 = −1.786. c = 18 − (−1.786 × 5) = <b>26.9</b>, so '
             'y = −1.79x + 26.9.')),
 Q('', num('Ch6 Q7c. At what time, in minutes, will the methionine concentration reach 0?',
     (18+(1/0.56)*5)/(1/0.56), unit='min', rtol=0.03,
     working='0 = −1.786x + 26.93, so x = 26.93 ÷ 1.786 = <b>15.1 minutes</b>.')),
 Q('', num('Ch6 Q8a. Rabbits numbered 23 at the start and 29 after 60 days. What is the gradient of the '
     'rabbit population line, in rabbits per day?',
     (29-23)/60, unit='rabbits day⁻¹', rtol=0.03,
     working='m = (29 − 23) ÷ 60 = <b>0.1 rabbits per day</b>, so y = 0.1x + 23. The foxes’ line is '
             'parallel, so y = 0.1x + 2.')),
 Q('', num('Ch6 Q8b. How many rabbits would be eaten by foxes after 60 days?',
     0.1*60+2, unit='rabbits', rtol=0.03,
     working='y = 0.1 × 60 + 2 = <b>8 rabbits</b>.')),
 Q('', mcq('Ch6 Q8c. Would you expect that parallel relationship to continue as the rabbit population '
     'grows much larger?',
     ['No — predation would be expected to rise faster, or level off at the foxes’ capacity',
      'Yes — parallel lines always continue', 'Yes — predation is independent of prey numbers',
      'No — the rabbit line would become negative'], 0,
     'Two points can always be joined by a straight line, but there is no biological reason for '
     'predation to stay a fixed 21 behind. With more prey, foxes eat more, until they saturate.')),

# ---------------------------------------------------------------- Chapter 7
 Q('', mcq('Ch7 Q1. Which of these is NOT a non-linear relationship commonly met in biology?',
     ['Beer–Lambert absorbance against concentration', 'Michaelis–Menten, v against [S]',
      'Exponential growth, N against t', 'A dose–response curve'], 0,
     'Beer–Lambert gives a straight line through the origin, which is why standard curves are linear. '
     'The others are a rectangular hyperbola, an exponential and a sigmoid.')),
 Q('', mcq('Ch7 Q2. Linearise N = N₀eᵏᵗ using logarithms.',
     ['ln N = ln N₀ + kt', 'ln N = N₀ + kt', 'log N = N₀ × kt', 'N = ln N₀ + kt'], 0,
     'Take natural logs of both sides: ln N = ln N₀ + kt, a straight line of ln N against t with '
     'gradient k and intercept ln N₀.')),
 Q('', num('Ch7 Q3a. Sketch y = x² + 3x − 4. Give the larger value of x where it crosses the x-axis.',
     1, unit='', rtol=0.02,
     working='x² + 3x − 4 = (x + 4)(x − 1), so the roots are −4 and <b>1</b>. The turning point is at '
             'x = −b/2a = −1.5.')),
 Q('', num('Ch7 Q3b. Sketch y = x² + 5x + 6. Give the larger value of x where it crosses the x-axis.',
     -2, unit='', rtol=0.02,
     working='x² + 5x + 6 = (x + 3)(x + 2), so the roots are −3 and <b>−2</b>.')),
 Q('', mcq('Ch7 Part B Q1. On a Hanes–Woolf plot, what is plotted on each axis?',
     ['[S]/v on y against [S] on x', '1/v on y against 1/[S] on x',
      'v on y against v/[S] on x', 'v on y against [S] on x'], 0,
     'Hanes–Woolf: y-intercept Km/Vmax, x-intercept −Km. Lineweaver–Burk is 1/v against 1/[S]; '
     'Eadie–Hofstee is v against v/[S].')),
 Q('', mcq('Ch7 Part B Q1. On a Lineweaver–Burk plot, what does the gradient represent?',
     ['Km/Vmax', '1/Vmax', '−1/Km', 'Vmax/Km'], 0,
     '1/v = (Km/Vmax)(1/[S]) + 1/Vmax, so the gradient is Km/Vmax, the y-intercept 1/Vmax and the '
     'x-intercept −1/Km.')),
 Q('', mcq('Ch7 Part B Q1. On an Eadie–Hofstee plot, what is the x-intercept?',
     ['Vmax/Km', '−Km', '1/Vmax', 'Km/Vmax'], 0,
     'Eadie–Hofstee plots v against v/[S]: y-intercept Vmax, gradient −Km, x-intercept Vmax/Km.')),
 Q('', mcq('Ch7 Part B Q2. The saturation equation b/B = D/(K + D) rearranges to the Scatchard equation, '
     'a straight line of b/D against b. What are its slope, y-intercept and x-intercept?',
     ['slope −1/K, y-intercept B/K, x-intercept B',
      'slope −1/B, y-intercept K/B, x-intercept K',
      'slope B/K, y-intercept −1/K, x-intercept B',
      'slope −K, y-intercept B, x-intercept B/K'], 0,
     'b(K + D) = BD, so bK = D(B − b) and b/D = (B − b)/K = B/K − b/K. Comparing with y = mx + c '
     'gives slope −1/K and y-intercept B/K; setting b/D = 0 gives b = B.')),

# ---------------------------------------------------------------- Chapter 8
 Q('', mcq('Ch8 Q1. Where does calculus come up in the biological sciences?',
     ['Rates of change — growth rates, reaction rates, clearance, and areas under curves',
      'Only in physics, not biology', 'Only in counting cells', 'Only in statistics'], 0,
     'Differentiation gives a rate at an instant (population growth, enzyme velocity, drug clearance); '
     'integration gives a total from a rate, such as total oxygen consumed or the area under a '
     'concentration-time curve.')),
 Q('', num('Ch8 Q2a. Differentiate y = 3x³ − 2x² + 8 and give dy/dx at x = 2.',
     9*4-4*2, unit='', rtol=0.02,
     working='dy/dx = 9x² − 4x. At x = 2: 36 − 8 = <b>28</b>. The constant 8 differentiates to zero.')),
 Q('', num('Ch8 Q2b. Differentiate y = 2x⁻² + 3x and give dy/dx at x = 1.',
     -4*1+3, unit='', rtol=0.02,
     working='dy/dx = −4x⁻³ + 3. At x = 1: −4 + 3 = <b>−1</b>.')),
 Q('', mcq('Ch8 Q3a. Differentiate y = e³ˣ.',
     ['3e³ˣ', 'e³ˣ', '3xe³ˣ', 'e³'], 0,
     'd/dx e^(kx) = k e^(kx). So e³ˣ gives 3e³ˣ, 4eˣ gives 4eˣ, and 2e³ˣ gives 6e³ˣ.')),
 Q('', mcq('Ch8 Q4. Integrating y = 3x² with respect to x gives:',
     ['x³ + C, the equation of a curve', '6x, a gradient', 'x³, the area under a line',
      '3x³ + C, the equation of a curve'], 0,
     'An indefinite integral gives an equation (with the constant C); a definite integral, between '
     'limits, gives the area under the line.')),
 Q('', num('Ch8 Q4. If dy/dx = 12x⁴, what is y when x = 1, taking C = 0?',
     12/5, unit='', rtol=0.02,
     working='y = 12x⁵/5 + C = 2.4x⁵. At x = 1, y = <b>2.4</b>.')),
 Q('', mcq('Ch8 Q5. Apply the power rule to N = N₀eᵏᵗ. What is dN/dt?',
     ['kN₀eᵏᵗ, which is kN', 'N₀eᵏᵗ', 'ktN₀eᵏᵗ', 'N₀k'], 0,
     'dN/dt = kN₀eᵏᵗ = kN: the growth rate is proportional to the population, which is what makes '
     'the growth exponential.')),
 Q('', num('Ch8 Q6a. Starling numbers follow y = −6392x² + 55627x − 49063, with x in months and '
     'August = 0. In which month, as a number, were numbers at their peak?',
     55627/(2*6392), unit='months after August', rtol=0.03,
     working='Peak at x = −b/2a = 55627 ÷ (2 × 6392) = <b>4.35</b>. August = 0, so month 4 is '
             'December: the peak falls in December.')),
 Q('', num('Ch8 Q6b. How many starlings were there at the beginning of the following February?',
     -6392*36+55627*6-49063, unit='starlings', rtol=0.03,
     working='August = 0, so February = 6. y = −6392(36) + 55627(6) − 49063 = −230 112 + 333 762 '
             '− 49 063 = <b>54 587</b>.')),
 Q('', num('Ch8 Q7. Butterfly growth is dN/dt = 2t + 2, with 5 butterflies at t = 0. How many are there '
     'after 3 weeks?',
     3**2+2*3+5, unit='butterflies', rtol=0.02,
     working='N = t² + 2t + C. At t = 0, N = 5, so C = 5. At t = 3: 9 + 6 + 5 = <b>20</b>.')),
 Q('', num('Ch8 Q8. Oxygen consumption follows dR/dt = 3t + 2, with R = 5 at t = 0. What is the total '
     'oxygen consumed from t = 1 to t = 5 minutes, in ml?',
     (1.5*25+10+5)-(1.5+2+5), unit='ml', rtol=0.02,
     working='R = 1.5t² + 2t + 5. R(5) = 37.5 + 10 + 5 = 52.5; R(1) = 1.5 + 2 + 5 = 8.5. '
             'Total = 52.5 − 8.5 = <b>44 ml</b>.')),

# ---------------------------------------------------------------- Chapter 9
 Q('', num('Ch9 Q5. From the seedling graph, what is the growth rate of seedling B, in cm day⁻¹?',
     0.2, unit='cm day⁻¹', rtol=0.1,
     working='Line B rises from 5 cm at day 0 to 9 cm at day 20, so m = 4 ÷ 20 = <b>0.2 cm day⁻¹</b> '
             'and y = 0.2x + 5. Line A starts at the origin and grows faster, y = 0.6x. B starts larger '
             'but A overtakes it at day 12.5. <i>Note: the workbook’s own figure could not be read from '
             'the file, so this uses the version drawn in the app.</i>'),
   img=IMG+'mb5_seedlings.png'),
 Q('', mcq('Ch9 Q6a. Simplify log 4 + log 3 into a single log term.',
     ['log 12', 'log 7', 'log 4/3', '12 log'], 0,
     'Adding logs multiplies the arguments.')),
 Q('', num('Ch9 Q6b. Simplify log 2x − log 6x to a single number.',
     math.log10(1/3), unit='', rtol=0.03,
     working='log(2x ÷ 6x) = log(1/3) = −log 3 = <b>−0.477</b>. The x cancels.')),
 Q('', mcq('Ch9 Q6c. Simplify 3 log x − 2 log 3x + log x².',
     ['log (x³/9)', 'log (x³/3)', 'log 9x³', 'log (x⁷/9)'], 0,
     '3 log x = log x³, 2 log 3x = log 9x². So log x³ − log 9x² + log x² = '
     'log(x³ × x² ÷ 9x²) = log(x³/9).')),
 Q('', num('Ch9 Q8. What is the pH of a solution containing 0.02 mol l⁻¹ sodium dihydrogen phosphate '
     'and 0.03 mol l⁻¹ potassium monohydrogen phosphate (pKa 7.21)?',
     7.21+math.log10(0.03/0.02), unit='', rtol=0.02,
     working='The monohydrogen form is the conjugate base. pH = 7.21 + log(0.03 ÷ 0.02) = '
             '7.21 + 0.176 = <b>7.39</b>.')),
 Q('', num('Ch9 Q9. A solution contains 0.03 g NaCl in 100 ml (Mr 58.44). You take 50 ml and dilute it '
     'to 500 ml. What is the molarity of the final solution?',
     ((0.03/58.44)/0.1)/10, unit='M', rtol=0.02,
     working='n = 0.03 ÷ 58.44 = 5.133 × 10⁻⁴ mol in 0.1 l = 5.133 × 10⁻³ M. Taking 50 ml to 500 ml '
             'is a ten-fold dilution: <b>5.13 × 10⁻⁴ M</b>.')),
 Q('', num('Ch9 Q10d. A 2.0 mm capillary of diameter 9 µm holds 5000 red blood cells of mean volume '
     '10 fl. What percentage of the capillary volume do they occupy?',
     (5000*10e-15)/((math.pi*4.5**2*2000)*1e-15)*100, unit='%', rtol=0.04,
     working='Capillary: π × 4.5² × 2000 = 1.272 × 10⁵ µm³. 1 µm³ = 10⁻¹⁵ l, so 1.272 × 10⁻¹⁰ l. '
             'Cells: 5000 × 10⁻¹⁴ = 5 × 10⁻¹¹ l. (5 × 10⁻¹¹ ÷ 1.272 × 10⁻¹⁰) × 100 = <b>39 %</b>.')),
 Q('', num('Ch9 Q11a. 4.93 × 10⁴ kg of copper sulphate was added to a lake of volume 4.29 × 10⁶ m³. '
     'What is the concentration of CuSO₄ in mol l⁻¹? (Mr 159.6)',
     (4.93e7/159.6)/4.29e9, unit='mol l⁻¹', rtol=0.02,
     working='4.93 × 10⁴ kg = 4.93 × 10⁷ g. n = 4.93 × 10⁷ ÷ 159.6 = 3.089 × 10⁵ mol. '
             '1 m³ = 1000 l, so the lake is 4.29 × 10⁹ l. c = <b>7.20 × 10⁻⁵ mol l⁻¹</b>.')),
 Q('', num('Ch9 Q11b. By how much, in mg l⁻¹, was the copper above the 0.02 mg l⁻¹ limit? (Ar Cu 63.55)',
     ((4.93e7/159.6)/4.29e9)*63.55*1000-0.02, unit='mg l⁻¹', rtol=0.03,
     working='7.20 × 10⁻⁵ mol l⁻¹ × 63.55 = 4.58 × 10⁻³ g l⁻¹ = 4.58 mg l⁻¹. '
             '4.58 − 0.02 = <b>4.56 mg l⁻¹ above</b>, about 230 times the limit.')),
 Q('', num('Ch9 Q12a. Shrimp numbers follow y = −0.064x² + 2.4977x + 2.3273, x being salinity in '
     'g l⁻¹. Determine mathematically the salinity at which shrimp were most concentrated.',
     2.4977/(2*0.064), unit='g l⁻¹', rtol=0.03,
     working='The maximum is the turning point, x = −b/2a = 2.4977 ÷ 0.128 = <b>19.5 g l⁻¹</b>.'),
   img=IMG+'mb5_shrimp.png'),
 Q('', num('Ch9 Q12b. Determine mathematically the highest concentration of shrimp.',
     -0.064*(2.4977/0.128)**2+2.4977*(2.4977/0.128)+2.3273, unit='shrimps l⁻¹', rtol=0.04,
     working='Substitute x = 19.51: −0.064(380.8) + 2.4977(19.51) + 2.3273 = −24.4 + 48.7 + 2.3 = '
             '<b>26.7 shrimps l⁻¹</b>.'),
   img=IMG+'mb5_shrimp.png'),
 Q('', mcq('Ch9 Q13a. Rearrange µ = µmax·s/(Ks + s) into a straight line with 1/µ on y and 1/s on x.',
     ['1/µ = (Ks/µmax)(1/s) + 1/µmax', '1/µ = (µmax/Ks)(1/s) + Ks',
      '1/µ = µmax(1/s) + 1/Ks', '1/µ = (1/µmax)(1/s) + Ks/µmax'], 0,
     'Invert: 1/µ = (Ks + s)/(µmax·s) = Ks/(µmax·s) + s/(µmax·s) = (Ks/µmax)(1/s) + 1/µmax. '
     'Same shape as Lineweaver–Burk.')),
 Q('', num('Ch9 Q15a. Differentiate y = 3x² + 4x − 2 and give dy/dx at x = 2.',
     6*2+4, unit='', rtol=0.02,
     working='dy/dx = 6x + 4. At x = 2: <b>16</b>.')),
 Q('', num('Ch9 Q15b. Differentiate y = x⁻² − 9x + 2 and give dy/dx at x = 1.',
     -2-9, unit='', rtol=0.02,
     working='dy/dx = −2x⁻³ − 9. At x = 1: −2 − 9 = <b>−11</b>.')),
 Q('', mcq('Ch9 Q15c. Differentiate y = e⁴ˣ.',
     ['4e⁴ˣ', 'e⁴ˣ', '4xe⁴ˣ', '4eˣ'], 0,
     'd/dx e^(kx) = k e^(kx).')),
 Q('', num('Ch9 Q19a. Lead in sediment was 130 µg g⁻¹ in 1900 (Ar Pb 207.2). How many moles of Pb '
     'were in a gram of sediment?',
     130e-6/207.2, unit='mol', rtol=0.02,
     working='130 µg = 1.30 × 10⁻⁴ g. n = 1.30 × 10⁻⁴ ÷ 207.2 = <b>6.27 × 10⁻⁷ mol</b>.')),
 Q('', num('Ch9 Q19b. Levels fell from 130 to 52 µg g⁻¹ over 60 years. What was the percentage decrease?',
     (130-52)/130*100, unit='%', rtol=0.02,
     working='(130 − 52) ÷ 130 × 100 = <b>60 %</b>.')),
 Q('', num('Ch9 Q19c. If that were a steady decrease, what was the decrease in g Pb per gram of '
     'sediment per year?',
     (130-52)*1e-6/60, unit='g y⁻¹', rtol=0.03,
     working='78 µg over 60 years = 1.3 µg y⁻¹ = <b>1.3 × 10⁻⁶ g y⁻¹</b>.')),
 Q('', num('Ch9 Q19d. To mimic the 1960 concentration, a flask holds 50 g of sediment. How much Pb, '
     'in mg, would need to be added?',
     52e-6*50*1000, unit='mg', rtol=0.02,
     working='52 µg g⁻¹ × 50 g = 2600 µg = <b>2.6 mg</b>.')),
 Q('', num('Ch9 Q20b. A population follows N = N₀eʳᵗ. With N₀ = 200 and r = 8, what is N at t = 4? '
     'Scientific notation is accepted.',
     200*math.exp(32), unit='', rtol=0.03,
     working='N = 200 × e³² = 200 × 7.896 × 10¹³ = <b>1.58 × 10¹⁶</b>. Biologically absurd, which is '
             'the point: unconstrained exponential growth runs away.')),
 Q('', mcq('Ch9 Q20c. Convert y = ax/(b + x) into a straight line with 1/y against 1/x.',
     ['1/y = (b/a)(1/x) + 1/a', '1/y = (a/b)(1/x) + b', '1/y = a(1/x) + 1/b',
      '1/y = (1/a)(1/x) + b/a'], 0,
     'Invert: 1/y = (b + x)/(ax) = b/(ax) + 1/a = (b/a)(1/x) + 1/a. Gradient b/a, intercept 1/a.')),
 Q('', num('Ch9 Q21a. A fish tank has a circumference of 28 m and a depth of 4.3 m. What mass of '
     'penicillin G (Mr 334.4) gives a molarity of 40 µmol l⁻¹? Give the answer in g.',
     40e-6*(math.pi*(28/(2*math.pi))**2*4.3*1000)*334.4, unit='g', rtol=0.04,
     working='r = C/2π = 28 ÷ 6.283 = 4.456 m. V = πr²h = π × 19.86 × 4.3 = 268.2 m³. '
             '1 m³ = 1000 l, so 268 200 l. n = 40 × 10⁻⁶ × 268 200 = 10.73 mol. '
             'm = 10.73 × 334.4 = <b>3588 g</b>, about 3.6 kg.')),
 Q('', num('Ch9 Q21b. Fish numbers followed y = 38x² − 300x + 690, x in months. What was the minimum '
     'number of fish?',
     38*(300/76)**2-300*(300/76)+690, unit='fish', rtol=0.05,
     working='Minimum at x = 300 ÷ 76 = 3.95 months. y = 38(15.58) − 300(3.947) + 690 = '
             '592 − 1184 + 690 = <b>98 fish</b>.')),
 Q('', num('Ch9 Q21c. What was the percentage decrease in fish numbers from the start of the period to '
     'maximum infection?',
     (690-(38*(300/76)**2-300*(300/76)+690))/690*100, unit='%', rtol=0.03,
     working='At x = 0, y = 690. (690 − 97.9) ÷ 690 × 100 = <b>85.8 %</b>.')),
 Q('', num('Ch9 Q22b. A 4.5 litre tank needs Na₃PO₄ at 0.36 µmol l⁻¹ (Mr 163.94). What mass is '
     'required, in mg?',
     0.36e-6*4.5*163.94*1000, unit='mg', rtol=0.03,
     working='n = 0.36 × 10⁻⁶ × 4.5 = 1.62 × 10⁻⁶ mol. m = 1.62 × 10⁻⁶ × 163.94 = '
             '2.66 × 10⁻⁴ g = <b>0.27 mg</b>.')),
 Q('', num('Ch9 Q22c. If the Na₃PO₄ is supplied as a 0.5 mM solution, what volume must be added to the '
     '4.5 litre tank to reach 0.36 µmol l⁻¹? Give the answer in ml.',
     (0.36e-6*4.5/0.5e-3)*1000, unit='ml', rtol=0.03,
     working='V₁ = M₂V₂/M₁ = (0.36 × 10⁻⁶ × 4.5) ÷ (0.5 × 10⁻³) = 3.24 × 10⁻³ l = <b>3.24 ml</b>.')),
]
