"""Professional Skills for Biosciences (BIO-4008Y): mock maths tests.

The real maths test (assessment brief, Quizzes): week 12, in person, on paper, worth 10 % of the module.
Calculator allowed, no notes or phone; the Useful Equations sheet is given. Marked right or wrong.
About 30 minutes of questions, 2 hours allowed. Topics: the seven Maths for Bioscience lectures.

Every answer here is computed in this file, so the mark scheme cannot drift from the question.
Run:  python3 content/exams/make_maths.py
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_genetics import P, mcq, text, num, Q  # noqa: E402
from make_maths5 import W5  # noqa: E402
from make_maths6 import W6  # noqa: E402

HUB = '01 Year 1/Professional Skills for Biosciences/Professional Skills for Biosciences'
NOTE = ('Same style as the week 12 maths test: calculator allowed, no notes, equations sheet given, '
        'each answer right or wrong. Aim for 30 to 40 minutes. Give numbers only (units are shown); '
        'scientific notation like 5.2e8 or 5.2 × 10^8 is fine.')
EQUATIONS = [
    ('Prefixes', 'G 10⁹ · M 10⁶ · k 10³ · m 10⁻³ · µ 10⁻⁶ · n 10⁻⁹ · p 10⁻¹² · f 10⁻¹⁵'),
    ('Magnification', 'magnification = image size / actual size'),
    ('Colony-forming units', 'CFU mL⁻¹ = (number of colonies × dilution factor) / volume plated (mL)'),
    ('Moles', 'moles (mol) = mass (g) / molar mass (g mol⁻¹)'),
    ('Molarity', 'molarity (mol L⁻¹) = moles / volume (L) = mass / (molar mass × volume (L))'),
    ('Dilution', 'M₁V₁ = M₂V₂'),
    ('Growth', 'N = N₀eᵏᵗ'),
    ('pH', 'pH = −log[H⁺];  pH = pKa + log([A⁻] / [HA])'),
    ('Straight line', 'y = mx + c'),
    ('Quadratic formula', 'x = (−b ± √(b² − 4ac)) / 2a'),
]

R = 0.02  # 2 % tolerance for rounding


def n(stem, value, unit='', working='', rtol=R, marks=1):
    return Q('', num(stem, value, marks=marks, rtol=rtol, unit=unit, working=working))


def m(stem, options, answer, explain):
    return Q('', mcq(stem, options, answer, explain, marks=1))


def sci(x, d=3):
    if x == 0:
        return '0'
    e = int(math.floor(math.log10(abs(x))))
    if -3 <= e <= 4:
        return f'{x:.{d}g}'
    return f'{x / 10 ** e:.{d}g} × 10^{e}'.replace('^', '<sup>') + '</sup>'


ln, log = math.log, math.log10

# ====================================================================== Mock 1
# Balanced to the module's eight question types: 3 unit, 2 magnification, 3 CFU,
# 3 moles/molarity, 3 pH, 2 growth, 2 straight lines, 2 quadratics.
T1 = [
 n('Convert 3.5 \u00b5L into nL.', 3500, 'nL', '3.5 \u00d7 10\u207b\u2076 L \u00f7 10\u207b\u2079 = <b>3500 nL</b> (\u00b5L \u2192 nL is \u00d7 10\u00b3).'),
 n('Convert 250 mm\u00b2 into m\u00b2.', 2.5e-4, 'm\u00b2', '1 m\u00b2 = 10\u2076 mm\u00b2, so 250 \u00f7 10\u2076 = <b>2.5 \u00d7 10\u207b\u2074 m\u00b2</b>.'),
 n('Convert 2.5 \u00d7 10\u207b\u2077 m into nm.', 250, 'nm', '2.5 \u00d7 10\u207b\u2077 \u00f7 10\u207b\u2079 = <b>250 nm</b>.'),
 n('A mitochondrion measures 12 mm on a micrograph taken at \u00d7 15 000 magnification. What is its actual length in \u00b5m?', 0.8, '\u00b5m',
   'actual = image \u00f7 magnification = 12 mm \u00f7 15 000 = 8 \u00d7 10\u207b\u2074 mm = <b>0.8 \u00b5m</b>.'),
 n('A bacterium 2.0 \u00b5m long is drawn 8.0 cm long in a textbook. What is the magnification?', 0.08 / 2e-6, '',
   'image \u00f7 actual = 8.0 \u00d7 10\u207b\u00b2 m \u00f7 2.0 \u00d7 10\u207b\u2076 m = <b>\u00d7 40 000</b>.'),
 n('A culture contains 4.2 \u00d7 10\u2078 cells mL\u207b\u00b9. It goes through three 1 in 10 dilutions. What is the concentration in the last tube (cells mL\u207b\u00b9)?', 4.2e5, 'cells mL\u207b\u00b9',
   '4.2 \u00d7 10\u2078 \u00d7 10\u207b\u00b3 = <b>4.2 \u00d7 10\u2075 cells mL\u207b\u00b9</b>.'),
 n('100 \u00b5L of the 10\u207b\u2075 dilution of a culture gave 72 colonies. What was the concentration of the original culture (CFU mL\u207b\u00b9)?', 72e5 / 0.1, 'CFU mL\u207b\u00b9',
   '(72 \u00d7 10\u2075) \u00f7 0.1 mL = <b>7.2 \u00d7 10\u2077 CFU mL\u207b\u00b9</b>.'),
 n('0.5 g of soil was suspended in 1.0 mL of water and serially diluted. 50 \u00b5L of the 10\u207b\u2074 dilution gave 120 colonies. How many CFU per gram of soil?', 120e4 / 0.05 / 0.5, 'CFU g\u207b\u00b9',
   '(120 \u00d7 10\u2074) \u00f7 0.05 mL = 2.4 \u00d7 10\u2077 CFU mL\u207b\u00b9 of suspension; that mL held 0.5 g, so \u00f7 0.5 = <b>4.8 \u00d7 10\u2077 CFU g\u207b\u00b9</b>.'),
 n('How many moles are in 2.5 g of NaCl (Mr 58.44)?', 2.5 / 58.44, 'mol', '2.5 \u00f7 58.44 = <b>0.0428 mol</b>.'),
 n('What mass of glucose (Mr 180.2) is needed for 250 mL of a 0.2 M solution?', 0.2 * 0.25 * 180.2, 'g', '0.2 mol L\u207b\u00b9 \u00d7 0.25 L \u00d7 180.2 = <b>9.01 g</b>.'),
 n('What volume of a 2 M stock is needed to make 400 mL of 50 mM solution?', 0.05 * 400 / 2, 'mL', 'V\u2081 = M\u2082V\u2082 \u00f7 M\u2081 = 0.05 \u00d7 400 \u00f7 2 = <b>10 mL</b>.'),
 n('What is the pH of a solution with [H\u207a] = 3.2 \u00d7 10\u207b\u2075 M?', -log(3.2e-5), '', '\u2212log(3.2 \u00d7 10\u207b\u2075) = <b>4.49</b>.', rtol=0.005),
 n('What is [H\u207a] for a solution of pH 6.4? Give your answer in \u00b5M.', 10 ** -6.4 * 1e6, '\u00b5M', '[H\u207a] = 10\u207b\u1d56\u1d34 = 10\u207b\u2076\u00b7\u2074 = 3.98 \u00d7 10\u207b\u2077 M = <b>0.398 \u00b5M</b>.'),
 n('A buffer contains 0.1 M acetic acid and 0.4 M sodium acetate (pKa 4.76). What is its pH?', 4.76 + log(4), '', '4.76 + log(0.4/0.1) = 4.76 + 0.60 = <b>5.36</b>.', rtol=0.005),
 n('A population of 400 bacteria grows to 2500 in 6 hours. Using N = N\u2080e\u1d4f\u1d57, what is the growth constant k (h\u207b\u00b9)?', ln(2500 / 400) / 6, 'h\u207b\u00b9',
   'k = ln(N/N\u2080) \u00f7 t = ln(6.25) \u00f7 6 = 1.833 \u00f7 6 = <b>0.305 h\u207b\u00b9</b>.'),
 n('An isotope has a decay constant of \u22120.035 day\u207b\u00b9. What is its half-life in days?', ln(0.5) / -0.035, 'days', 't\u00bd = ln 0.5 \u00f7 k = \u22120.693 \u00f7 \u22120.035 = <b>19.8 days</b>.'),
 n('A standard curve gives A = 0.045 \u00d7 [protein] + 0.012 (protein in \u00b5g mL\u207b\u00b9). A sample reads A = 0.687. What is its protein concentration?', (0.687 - 0.012) / 0.045, '\u00b5g mL\u207b\u00b9',
   '[protein] = (0.687 \u2212 0.012) \u00f7 0.045 = <b>15.0 \u00b5g mL\u207b\u00b9</b>.'),
 n('What is the gradient of a line perpendicular to y = 4x \u2212 3?', -0.25, '', 'm\u2082 = \u22121/m\u2081 = <b>\u22120.25</b>.', rtol=0.001),
 n('Give the positive root of x\u00b2 + 4x \u2212 12 = 0.', 2, '', 'x = (\u22124 \u00b1 \u221a(16 + 48)) \u00f7 2 = (\u22124 \u00b1 8) \u00f7 2 \u2192 <b>2</b> or \u22126 (or factorise: (x + 6)(x \u2212 2)).', rtol=0.001),
 n('A growth curve follows y = 3x\u00b2 \u2212 18x + 7. At what value of x is the turning point?', 3, '', 'x = \u2212b/2a = 18 \u00f7 (2 \u00d7 3) = <b>3</b>.', rtol=0.001),
]

# ====================================================================== Mock 2
T2 = [
 n('Convert 0.075 mg into \u00b5g.', 75, '\u00b5g', '0.075 \u00d7 10\u207b\u00b3 g \u00f7 10\u207b\u2076 = <b>75 \u00b5g</b>.'),
 n('How many \u00b5m are in 2.4 cm?', 24000, '\u00b5m', '2.4 \u00d7 10\u207b\u00b2 m \u00f7 10\u207b\u2076 = <b>2.4 \u00d7 10\u2074 \u00b5m</b>.'),
 n('A tank measures 40 cm \u00d7 30 cm \u00d7 25 cm. What is its volume in litres?', 40 * 30 * 25 / 1000, 'L', '30 000 cm\u00b3 = 30 000 mL = <b>30 L</b>.'),
 n('A cell 25 \u00b5m across appears 50 mm long in a drawing. What is the magnification?', 50e-3 / 25e-6, '', 'image \u00f7 actual = 50 \u00d7 10\u207b\u00b3 m \u00f7 25 \u00d7 10\u207b\u2076 m = <b>\u00d7 2000</b>.'),
 n('A 1.5 cm scale bar on an electron micrograph at \u00d7 30 000 represents what length in \u00b5m?', 1.5e-2 / 30000 / 1e-6, '\u00b5m', '1.5 cm \u00f7 30 000 = 5 \u00d7 10\u207b\u2075 cm = 5 \u00d7 10\u207b\u2077 m = <b>0.5 \u00b5m</b>.'),
 n('You want to go from 10\u2079 cells mL\u207b\u00b9 to 10\u2074 cells mL\u207b\u00b9 using 1 in 10 dilutions. How many dilution steps?', 5, '', '10\u2079 \u2192 10\u2074 is a 10\u207b\u2075 dilution: <b>5</b> ten-fold steps.', rtol=0.001),
 n('10 \u00b5L of the 10\u207b\u2076 dilution of a yoghurt drink gave 48 colonies. CFU mL\u207b\u00b9 in the drink?', 48e6 / 0.01, 'CFU mL\u207b\u00b9', '(48 \u00d7 10\u2076) \u00f7 0.01 mL = <b>4.8 \u00d7 10\u2079 CFU mL\u207b\u00b9</b>.'),
 m('Plates from a serial dilution gave 2104, 312, 41 and 3 colonies for 10\u207b\u00b2, 10\u207b\u00b3, 10\u207b\u2074 and 10\u207b\u2075. Which plate should be used to calculate CFU?',
   ['10\u207b\u00b2', '10\u207b\u00b3', '10\u207b\u2074', '10\u207b\u2075'], 2, 'Use the plate in the countable range of about 30 to 300: 41 colonies at 10\u207b\u2074 (312 is just over 300).'),
 n('What is the molar mass of a compound if 0.25 mol weighs 34.0 g?', 34 / 0.25, 'g mol\u207b\u00b9', '34.0 \u00f7 0.25 = <b>136 g mol\u207b\u00b9</b>.'),
 n('How many \u00b5mol are in 4.5 mg of TRIS (Mr 121.1)?', 4.5e-3 / 121.1 * 1e6, '\u00b5mol', '4.5 \u00d7 10\u207b\u00b3 g \u00f7 121.1 = 3.72 \u00d7 10\u207b\u2075 mol = <b>37.2 \u00b5mol</b>.'),
 n('A drug stock is 20 mM. What volume of stock gives a final concentration of 10 \u00b5M in 5 mL of medium?', 10e-6 * 5 / 20e-3 * 1000, '\u00b5L', 'V\u2081 = (10 \u00d7 10\u207b\u2076 \u00d7 5 mL) \u00f7 20 \u00d7 10\u207b\u00b3 = 2.5 \u00d7 10\u207b\u00b3 mL = <b>2.5 \u00b5L</b>.'),
 n('What is [H\u207a] in mol L\u207b\u00b9 for a solution of pH 8.3? Give it in nM.', 10 ** -8.3 * 1e9, 'nM', '10\u207b\u2078\u00b7\u00b3 = 5.01 \u00d7 10\u207b\u2079 M = <b>5.01 nM</b>.'),
 n('100 mL of 0.2 M acetic acid is mixed with 100 mL of 0.1 M sodium acetate (pKa 4.76). What is the pH?', 4.76 + log(0.05 / 0.1), '',
   'After mixing (200 mL): [HA] = 0.1 M, [A\u207b] = 0.05 M. pH = 4.76 + log(0.05/0.1) = 4.76 \u2212 0.30 = <b>4.46</b>.', rtol=0.005),
 n('A phosphate buffer (pKa 7.21) must be pH 7.51. What ratio [A\u207b]/[HA] is needed?', 10 ** 0.3, '', 'log ratio = 7.51 \u2212 7.21 = 0.30, so ratio = 10\u2070\u00b7\u00b3 = <b>2.0</b>.'),
 n('A yeast population of 5000 has k = 0.25 h\u207b\u00b9. How many cells after 8 hours (N = N\u2080e\u1d4f\u1d57)?', 5000 * math.exp(2), 'cells', '5000 \u00d7 e^(0.25 \u00d7 8) = 5000 \u00d7 e\u00b2 = 5000 \u00d7 7.389 = <b>36 900 cells</b>.'),
 n('A culture falls from 8.0 \u00d7 10\u2076 to 1.0 \u00d7 10\u2076 cells mL\u207b\u00b9 in 5 hours. What is k (h\u207b\u00b9)?', ln(1 / 8) / 5, 'h\u207b\u00b9',
   'k = ln(N/N\u2080) \u00f7 t = ln(0.125) \u00f7 5 = \u22122.079 \u00f7 5 = <b>\u22120.416 h\u207b\u00b9</b> (negative because it is falling).'),
 n('Find the y-intercept of the line 2x \u2212 5y + 10 = 0.', 2, '', '5y = 2x + 10 \u2192 y = 0.4x + 2: <b>c = 2</b>.', rtol=0.001),
 n('A Lineweaver\u2013Burk plot has y-intercept 0.025 (s \u00b5M\u207b\u00b9). What is Vmax (\u00b5M s\u207b\u00b9)?', 40, '\u00b5M s\u207b\u00b9', 'y-intercept = 1/Vmax, so Vmax = 1 \u00f7 0.025 = <b>40 \u00b5M s\u207b\u00b9</b>.'),
 n('Fish numbers follow y = 2x\u00b2 \u2212 24x + 300 (x in months). After how many months is the population lowest?', 6, 'months', 'Turning point at x = \u2212b/2a = 24 \u00f7 4 = <b>6 months</b> (y = 228).', rtol=0.001),
 n('Give the positive root of x\u00b2 \u2212 2x \u2212 15 = 0.', 5, '', 'x = (2 \u00b1 \u221a(4 + 60)) \u00f7 2 = (2 \u00b1 8) \u00f7 2 \u2192 <b>5</b> or \u22123 (or factorise: (x \u2212 5)(x + 3)).', rtol=0.001),
]

# ====================================================================== Mock 3
T3 = [
 n('Convert 0.0042 L into \u00b5L.', 4200, '\u00b5L', '0.0042 \u00f7 10\u207b\u2076 = <b>4200 \u00b5L</b>.'),
 n('Convert 45 ng into \u00b5g.', 0.045, '\u00b5g', '45 \u00d7 10\u207b\u2079 g \u00f7 10\u207b\u2076 = <b>0.045 \u00b5g</b>.'),
 n('How many mm\u00b3 are in 2.5 cm\u00b3?', 2500, 'mm\u00b3', '1 cm\u00b3 = 10\u00b3 mm\u00b3, so 2.5 \u00d7 1000 = <b>2500 mm\u00b3</b>.'),
 n('A structure 500 nm across appears 2.0 cm wide on a micrograph. What is the magnification?', 0.02 / 500e-9, '',
   'image \u00f7 actual = 2.0 \u00d7 10\u207b\u00b2 m \u00f7 5.0 \u00d7 10\u207b\u2077 m = <b>\u00d7 40 000</b>.'),
 n('A 25 mm scale bar on an image taken at \u00d7 8000 represents what length in \u00b5m?', 25e-3 / 8000 / 1e-6, '\u00b5m',
   '25 mm \u00f7 8000 = 3.125 \u00d7 10\u207b\u2076 m = <b>3.13 \u00b5m</b>.'),
 n('A sewage sample: 10 \u00b5L of the 10\u207b\u00b2 dilution gave 80 colonies. What is the CFU mL\u207b\u00b9 of the sample?', 80e2 / 0.01, 'CFU mL\u207b\u00b9', '(80 \u00d7 10\u00b2) \u00f7 0.01 = <b>8 \u00d7 10\u2075 CFU mL\u207b\u00b9</b>.'),
 n('A culture has 3 \u00d7 10\u2077 CFU mL\u207b\u00b9. You plate 100 \u00b5L from a 10\u207b\u2074 dilution. How many colonies do you expect?', 3e7 * 1e-4 * 0.1, 'colonies', '3 \u00d7 10\u2077 \u00d7 10\u207b\u2074 = 3000 mL\u207b\u00b9; \u00d7 0.1 mL = <b>300 colonies</b>.'),
 n('200 \u00b5L of the 10\u207b\u00b3 dilution of a river sample gave 95 colonies. What is the CFU mL\u207b\u00b9 of the river water?', 95e3 / 0.2, 'CFU mL\u207b\u00b9',
   '(95 \u00d7 10\u00b3) \u00f7 0.2 mL = <b>4.75 \u00d7 10\u2075 CFU mL\u207b\u00b9</b>.'),
 n('What mass of CaCl\u2082 (Mr 111) is needed for 50 mL of a 150 mM solution?', 0.15 * 0.05 * 111, 'g', '0.15 \u00d7 0.05 \u00d7 111 = <b>0.833 g</b>.'),
 n('8.0 g of NaOH (Mr 40.0) is dissolved to make 400 mL. What is the molarity?', 8 / 40 / 0.4, 'M', '8.0 \u00f7 40.0 = 0.2 mol; 0.2 \u00f7 0.4 L = <b>0.5 M</b>.'),
 n('10 mL of 50 mM NaCl is diluted to 80 mL. What is the final concentration in mM?', 50 * 10 / 80, 'mM', '50 \u00d7 10 \u00f7 80 = <b>6.25 mM</b>.'),
 n('What is the pH of 0.025 M HCl (fully dissociated)?', -log(0.025), '', '\u2212log(0.025) = <b>1.60</b>.', rtol=0.005),
 n('A buffer of 0.05 M NaH\u2082PO\u2084 and 0.2 M K\u2082HPO\u2084 (pKa 7.21). What is the pH?', 7.21 + log(4), '', '7.21 + log(0.2/0.05) = 7.21 + 0.60 = <b>7.81</b>.', rtol=0.005),
 m('A buffer contains more HA than A\u207b. Its pH is:', ['above the pKa', 'below the pKa', 'equal to the pKa', 'always 7'], 1, 'log([A\u207b]/[HA]) is negative when [HA] > [A\u207b], so pH < pKa.'),
 n('Measles cases rose from 600 to 1500 in 2 years. What is k (year\u207b\u00b9)?', ln(2.5) / 2, 'year\u207b\u00b9', 'ln(1500/600) \u00f7 2 = ln 2.5 \u00f7 2 = <b>0.458 year\u207b\u00b9</b>.'),
 n('A population doubles every 20 minutes. What is k (min\u207b\u00b9)?', ln(2) / 20, 'min\u207b\u00b9', 'ln 2 \u00f7 20 = <b>0.0347 min\u207b\u00b9</b>.'),
 n('DMSP was 2.8 mol L\u207b\u00b9 at 5 min and 5.6 mol L\u207b\u00b9 at 10 min. What is the gradient of the line?', 0.56, 'mol L\u207b\u00b9 min\u207b\u00b9', '(5.6 \u2212 2.8) \u00f7 (10 \u2212 5) = <b>0.56</b>.'),
 n('Line A: y = 0.5x + 3. A parallel line passes through (4, 10). What is its y-intercept?', 8, '', 'same m = 0.5; c = 10 \u2212 0.5 \u00d7 4 = <b>8</b>.', rtol=0.001),
 n('Shrimp numbers follow y = \u22120.064x\u00b2 + 2.4977x + 2.3273 (x = salinity, g L\u207b\u00b9). At what salinity are shrimp highest?', 2.4977 / (2 * 0.064), 'g L\u207b\u00b9', 'x = \u2212b/2a = \u22122.4977 \u00f7 (2 \u00d7 \u22120.064) = <b>19.5 g L\u207b\u00b9</b>.'),
 n('Give the negative root of 2x\u00b2 + 3x \u2212 9 = 0.', -3, '', 'x = (\u22123 \u00b1 \u221a(9 + 72)) \u00f7 4 = (\u22123 \u00b1 9) \u00f7 4 \u2192 1.5 or <b>\u22123</b>.', rtol=0.001),
]


# ================================================= Real workbook questions
# Source: Maths for Bioscience > Resources for Seminars > Maths seminar workbook (27 pp, 9 chapters).
# These are the module's own questions, not reconstructions. Answers computed here.
WNOTE = ('Real questions from the BIO-4008Y Maths Workbook. Official worked answers are on Blackboard under '
         '"Answers for seminar work". Calculator allowed, equations sheet given; where a question needs a '
         'formula that is not on the sheet, the question gives it to you.')

PI = math.pi
sph = lambda r: 4 / 3 * PI * r ** 3

W1 = [  # Chapters 1-2: rearranging, measurements, volumes, density, scaling
 n('Rearrange moles (mol) = mass (g) / molar mass to make molar mass the subject, then state the units. Enter the molar mass of a substance where 2.0 mol has a mass of 112.22 g.', 112.22 / 2, 'g mol\u207b\u00b9',
   'molar mass = mass \u00f7 moles = 112.22 \u00f7 2 = <b>56.11 g mol\u207b\u00b9</b> (this is KOH).'),
 n('The formula to convert \u00b0C to \u00b0F is \u00b0C = (\u00b0F \u2212 32) \u00d7 5/9. What temperature is 25 \u00b0C in Fahrenheit?', 25 * 9 / 5 + 32, '\u00b0F',
   'Rearrange: \u00b0F = \u00b0C \u00d7 9/5 + 32 = 25 \u00d7 1.8 + 32 = <b>77 \u00b0F</b>.'),
 n('How many \u00b5l are in a ml?', 1000, '\u00b5l', '1 ml = <b>1000 \u00b5l</b>.', rtol=0.001),
 n('What is 200 \u00b5l in ml?', 0.2, 'ml', '200 \u00f7 1000 = <b>0.2 ml</b>.'),
 n('How many microns are in 1 cm?', 10000, '\u00b5m', '1 cm = 10\u207b\u00b2 m \u00f7 10\u207b\u2076 = <b>10 000 \u00b5m</b>.'),
 n('The diameter of a yeast cell, which approximates to a sphere, is 4.4 \u00b5m. What is its volume in \u00b5m\u00b3? (V = 4/3 \u03c0r\u00b3)', sph(2.2), '\u00b5m\u00b3',
   'r = 2.2 \u00b5m; V = 4/3 \u00d7 \u03c0 \u00d7 2.2\u00b3 = <b>44.6 \u00b5m\u00b3</b>.'),
 n('A human eye has a diameter of 24 mm. Assuming it is a sphere, what is its volume in cm\u00b3? (V = 4/3 \u03c0r\u00b3)', sph(1.2), 'cm\u00b3',
   'r = 12 mm = 1.2 cm; V = 4/3 \u00d7 \u03c0 \u00d7 1.2\u00b3 = <b>7.24 cm\u00b3</b>.'),
 n('That eye has a typical mass of 7.5 g. Assuming even properties, what is its density in g cm\u207b\u00b3?', 7.5 / sph(1.2), 'g cm\u207b\u00b3',
   'density = mass \u00f7 volume = 7.5 \u00f7 7.24 = <b>1.04 g cm\u207b\u00b3</b>.'),
 n('Calculate the volume, in litres, of a conical flask with a diameter of 95 mm and a height of 150 mm. (V = 1/3 \u03c0r\u00b2h)', 1 / 3 * PI * 4.75 ** 2 * 15 / 1000, 'L',
   'r = 4.75 cm, h = 15 cm; V = 1/3 \u00d7 \u03c0 \u00d7 4.75\u00b2 \u00d7 15 = 354 cm\u00b3 = <b>0.354 L</b>.'),
 n('If there are 30 daisies in a patch of grass measuring 16 cm\u00b2, assuming even distribution, how many would there be in 40 m\u00b2?', 30 * (40 * 10000) / 16, 'daisies',
   '40 m\u00b2 = 400 000 cm\u00b2; 30 \u00d7 400 000 \u00f7 16 = <b>750 000 daisies</b>.'),
 n('If there are 17 amoebae in 15 mm\u00b3 of soil, assuming even distribution, how many would you expect in 180 cm\u00b3?', 17 * (180 * 1000) / 15, 'amoebae',
   '180 cm\u00b3 = 180 000 mm\u00b3; 17 \u00d7 180 000 \u00f7 15 = <b>204 000 amoebae</b>.'),
 n('A puffball mushroom approximates to a sphere. The inner spore chamber is 4.8 cm across and the external diameter is 5.7 cm. What is the volume of tissue in the outer ring, in cm\u00b3? (V = 4/3 \u03c0r\u00b3)', sph(2.85) - sph(2.4), 'cm\u00b3',
   'Outer V = 4/3\u03c0 \u00d7 2.85\u00b3 = 96.97; inner V = 4/3\u03c0 \u00d7 2.4\u00b3 = 57.91; difference = <b>39.1 cm\u00b3</b>.'),
 n('A pingo pond approximates to a cylinder with a diameter of 10 m and a regular depth of 70 cm. Estimate its volume in m\u00b3. (V = \u03c0r\u00b2d)', PI * 25 * 0.7, 'm\u00b3',
   'r = 5 m, d = 0.7 m; V = \u03c0 \u00d7 25 \u00d7 0.7 = <b>55.0 m\u00b3</b>.'),
 n('A bacterium approximates to a cylinder 2 \u00b5m long with a circumference of 0.4 \u00b5m. What is its volume in \u00b5m\u00b3?', PI * (0.4 / (2 * PI)) ** 2 * 2, '\u00b5m\u00b3',
   'r = circumference \u00f7 2\u03c0 = 0.4 \u00f7 6.283 = 0.0637 \u00b5m; V = \u03c0r\u00b2h = \u03c0 \u00d7 0.00405 \u00d7 2 = <b>0.0255 \u00b5m\u00b3</b>.'),
 n('An area of forest 300 km across is represented on a map as 30 cm across. What is the scale of the map? Give the number x in 1 : x.', 300e5 / 30, '',
   '300 km = 3 \u00d7 10\u2077 cm; 3 \u00d7 10\u2077 \u00f7 30 = <b>1 : 1 000 000</b>.'),
]

W2 = [  # Chapters 3-4: dilutions, CFU, moles, molarity
 n('A culture of 6.5 \u00d7 10\u2079 cells ml\u207b\u00b9 is put through four 1 in 10 dilution steps. What is the concentration in the final dilution?', 6.5e9 * 1e-4, 'cells ml\u207b\u00b9',
   '6.5 \u00d7 10\u2079 \u00d7 10\u207b\u2074 = <b>6.5 \u00d7 10\u2075 cells ml\u207b\u00b9</b>.'),
 n('If you started with a culture containing 10\u2077 cells ml\u207b\u00b9 and wanted 10\u00b2 cells ml\u207b\u00b9, what dilution is needed? Give the power of 10 (e.g. \u22124 for 10\u207b\u2074).', -5, '',
   '10\u2077 \u2192 10\u00b2 is a drop of 5 orders of magnitude: a <b>10\u207b\u2075</b> dilution.', rtol=0.001),
 n('0.1 g of soil is suspended in 1.0 ml of sterile water and serially diluted. 50 \u00b5l of each dilution is plated. The 10\u207b\u2075 plate gave 57 colonies. What is the cfu g\u207b\u00b9 of the soil?', 57 / 0.05 * 1e5 / 0.1, 'cfu g\u207b\u00b9',
   '57 \u00f7 0.05 ml = 1140 ml\u207b\u00b9 of that dilution; \u00d7 10\u2075 = 1.14 \u00d7 10\u2078 cfu ml\u207b\u00b9 of suspension; the 1 ml held 0.1 g, so \u00f7 0.1 = <b>1.14 \u00d7 10\u2079 cfu g\u207b\u00b9</b>.'),
 m('In that experiment the counts were 10\u207b\u00b3 7983, 10\u207b\u2074 638, 10\u207b\u2075 57, 10\u207b\u2076 3. Which plate should be used?',
   ['10\u207b\u00b3', '10\u207b\u2074', '10\u207b\u2075', '10\u207b\u2076'], 2,
   'Use the plate in the countable range of roughly 30 to 300. 638 is too many and 3 is too few for confidence, so <b>10\u207b\u2075</b> with 57 colonies.'),
 n('2 g of soil is suspended in 1.0 ml of water and serially diluted; 10 \u00b5l of each is plated. The 10\u207b\u00b3 plate gave 85 colonies. What is the cfu g\u207b\u00b9 of the soil?', 85 / 0.01 * 1e3 / 2, 'cfu g\u207b\u00b9',
   '85 \u00f7 0.01 ml = 8500 ml\u207b\u00b9; \u00d7 10\u00b3 = 8.5 \u00d7 10\u2076 cfu ml\u207b\u00b9; the 1 ml held 2 g, so \u00f7 2 = <b>4.25 \u00d7 10\u2076 cfu g\u207b\u00b9</b>.'),
 n('In electron microscopy, if the magnification of an image is 10 000 \u00d7, what length does a 1.5 cm scale bar represent? Give your answer in \u00b5m.', 1.5e-2 / 10000 / 1e-6, '\u00b5m',
   '1.5 cm \u00f7 10 000 = 1.5 \u00d7 10\u207b\u2076 m = <b>1.5 \u00b5m</b>.'),
 n('If the magnification is 1500 \u00d7, what does a 0.8 cm scale bar represent, in \u00b5m?', 0.8e-2 / 1500 / 1e-6, '\u00b5m',
   '0.8 cm \u00f7 1500 = 5.33 \u00d7 10\u207b\u2076 m = <b>5.33 \u00b5m</b>.'),
 m('You have a 1 ml sample containing 4 \u00d7 10\u2076 cfu ml\u207b\u00b9 and will plate 100 \u00b5l from one of six 1/10 dilutions. Which dilution gives between 20 and 50 colonies?',
   ['10\u207b\u00b3', '10\u207b\u2074', '10\u207b\u2075', '10\u207b\u2076'], 1,
   'You need 20\u201350 colonies in 0.1 ml, so 200\u2013500 cfu ml\u207b\u00b9. From 4 \u00d7 10\u2076, the <b>10\u207b\u2074</b> dilution gives 400 cfu ml\u207b\u00b9 \u2192 40 colonies.'),
 n('0.5 moles of sodium chloride has a mass of 29.22 g. What is the molar mass of NaCl?', 29.22 / 0.5, 'g mol\u207b\u00b9', '29.22 \u00f7 0.5 = <b>58.44 g mol\u207b\u00b9</b>.'),
 n('The molar mass of NaCl is 58.44 g mol\u207b\u00b9. How many moles are there in 3.2 mg?', 3.2e-3 / 58.44, 'mol', '3.2 \u00d7 10\u207b\u00b3 \u00f7 58.44 = <b>5.48 \u00d7 10\u207b\u2075 mol</b>.'),
 n('The molar mass of glucose is 180 g mol\u207b\u00b9. How many moles are there in 1.4 \u00b5g?', 1.4e-6 / 180, 'mol', '1.4 \u00d7 10\u207b\u2076 \u00f7 180 = <b>7.78 \u00d7 10\u207b\u2079 mol</b>.'),
 n('The molar mass of zinc chloride is 136 g mol\u207b\u00b9. What mass of ZnCl\u2082 gives a sample containing 0.25 \u00b5mol? Give your answer in \u00b5g.', 0.25e-6 * 136 * 1e6, '\u00b5g',
   '0.25 \u00d7 10\u207b\u2076 \u00d7 136 = 3.4 \u00d7 10\u207b\u2075 g = <b>34 \u00b5g</b>.'),
 n('A 100 mL solution contains 9.4 g of anhydrous sodium carbonate (molar mass 106 g mol\u207b\u00b9). What is its molarity?', 9.4 / 106 / 0.1, 'M',
   '9.4 \u00f7 106 = 0.0887 mol; \u00f7 0.1 L = <b>0.887 M</b>.'),
 n('A 0.25 mL solution contains 0.58 mg of NaCl (molar mass 58.44). What is its molarity?', 0.58e-3 / 58.44 / 0.25e-3, 'M',
   '0.58 \u00d7 10\u207b\u00b3 \u00f7 58.44 = 9.92 \u00d7 10\u207b\u2076 mol; \u00f7 2.5 \u00d7 10\u207b\u2074 L = <b>0.0397 M</b>.'),
 n('How much 0.25 mol L\u207b\u00b9 stock would you need to make 0.7 L of 0.04 mol L\u207b\u00b9 NaCl? Give your answer in mL.', 0.04 * 0.7 / 0.25 * 1000, 'mL',
   'V\u2081 = M\u2082V\u2082 \u00f7 M\u2081 = 0.04 \u00d7 0.7 \u00f7 0.25 = 0.112 L = <b>112 mL</b>.'),
 n('How much glucose is there in 80 mL of a 15 % (w/v) solution?', 0.15 * 80, 'g',
   '% (w/v) = g per 100 mL, so 15 \u00d7 80 \u00f7 100 = <b>12 g</b>.'),
 n('You have stocks of 3.0 M CaCl\u2082 and 1.5 M MgSO\u2084 and want 30 mL containing 5 mM CaCl\u2082 and 80 mM MgSO\u2084. What volume of the MgSO\u2084 stock is needed, in mL?', 0.08 * 30 / 1.5, 'mL',
   'V\u2081 = (0.08 \u00d7 30) \u00f7 1.5 = <b>1.6 mL</b>. The CaCl\u2082 needs 0.05 mL and water makes up the remaining 28.35 mL.'),
 n('You need 5 mM CaCl\u2082 in 500 ml of incubation buffer and have a 1 M stock. How much stock, in mL?', 0.005 * 500 / 1, 'mL',
   'V\u2081 = (0.005 \u00d7 500) \u00f7 1 = <b>2.5 mL</b>.'),
 n('You have 50 mL of a 30 % (w/v) NaCl solution and dilute it to 175 mL. What is the molarity of the final solution? (molar mass 58.44)', (0.30 * 50) / 58.44 / 0.175, 'M',
   '30 % (w/v) = 30 g per 100 mL, so 50 mL holds 15 g; 15 \u00f7 58.44 = 0.257 mol; \u00f7 0.175 L = <b>1.47 M</b>.'),
 n('A stock of 50 mM NaCl: you take 10 mL and dilute to 80 mL. What mass of NaCl is in the final solution, in g? (molar mass 58.44)', 50e-3 * 10 / 80 * 0.08 * 58.44, 'g',
   'Final molarity = 50 \u00d7 10 \u00f7 80 = 6.25 mM; moles = 6.25 \u00d7 10\u207b\u00b3 \u00d7 0.08 L = 5 \u00d7 10\u207b\u2074 mol; \u00d7 58.44 = <b>0.0292 g</b>.'),
]

W3 = [  # Chapters 5-7: logs, pH, linear and non-linear graphs
 m('Simplify log 5x + log 2x\u00b2 into a single log term.', ['log 10x\u00b3', 'log 7x\u00b3', 'log 10x\u00b2', 'log 3x\u00b3'], 0,
   'Adding logs multiplies the arguments: log(5x \u00d7 2x\u00b2) = <b>log 10x\u00b3</b>.'),
 m('Simplify log 4x + log x\u00b2 \u2212 log 2x into a single log term.', ['log 2x\u00b2', 'log 4x\u00b2', 'log 2x\u00b3', 'log 6x\u00b2'], 0,
   'log(4x \u00d7 x\u00b2 \u00f7 2x) = log(4x\u00b3 \u00f7 2x) = <b>log 2x\u00b2</b>.'),
 n('Simplify log 15 + log 3 \u2212 log 9 to a single number.', log(5), '',
   'log(15 \u00d7 3 \u00f7 9) = log 5 = <b>0.699</b>.', rtol=0.005),
 m('Simplify log y \u2212 3 log y + 2 log 4y.', ['log 16', 'log 16y', 'log 8', 'log 4y\u00b2'], 0,
   'log y \u2212 log y\u00b3 + log 16y\u00b2 = log(y \u00d7 16y\u00b2 \u00f7 y\u00b3) = <b>log 16</b>.'),
 n('Put log\u2081\u2080 1000 = 3 into exponential form and give the value of the base raised to the power.', 1000, '',
   '10\u00b3 = <b>1000</b>.', rtol=0.001),
 n('A solution contains 0.2 mol l\u207b\u00b9 acetic acid (pKa 4.7) and 0.05 mol l\u207b\u00b9 sodium acetate. What is the pH? Estimate first whether it is above or below the pKa.', 4.7 + log(0.05 / 0.2), '',
   'More acid than base, so below the pKa. pH = 4.7 + log(0.05/0.2) = 4.7 \u2212 0.602 = <b>4.10</b>.', rtol=0.005),
 n('What is the pH of 0.05 M sodium dihydrogen phosphate (pKa 7.21) and 0.2 M potassium monohydrogen phosphate?', 7.21 + log(0.2 / 0.05), '',
   'More base than acid, so above the pKa. pH = 7.21 + log(0.2/0.05) = 7.21 + 0.602 = <b>7.81</b>.', rtol=0.005),
 n('What is the pH of 0.4 M sodium dihydrogen phosphate (pKa 7.21) and 0.01 M potassium monohydrogen phosphate?', 7.21 + log(0.01 / 0.4), '',
   'pH = 7.21 + log(0.01/0.4) = 7.21 \u2212 1.602 = <b>5.61</b>.', rtol=0.005),
 n('A buffer of sodium acetate and acetic acid (pKa 4.7) must reach pH 5.1. If the acetic acid is 0.8 mol l\u207b\u00b9, what concentration of sodium acetate is required?', 0.8 * 10 ** 0.4, 'mol l\u207b\u00b9',
   '5.1 = 4.7 + log(ratio), so ratio = 10\u2070\u00b7\u2074 = 2.51; [acetate] = 0.8 \u00d7 2.51 = <b>2.01 mol l\u207b\u00b9</b>.'),
 n('The population of a city follows P\u2099 = 245(1.03)\u207f, where n is years after 2010 and P is in thousands. What is the population in 2015, in thousands?', 245 * 1.03 ** 5, 'thousands',
   'n = 5; 245 \u00d7 1.03\u2075 = 245 \u00d7 1.159 = <b>284 thousand</b>.'),
 n('For that same city, in how many years after 2010 does the population first reach 400 thousand? Give the exact value of n before rounding up.', ln(400 / 245) / ln(1.03), 'years',
   'n = ln(400/245) \u00f7 ln(1.03) = 0.490 \u00f7 0.0296 = <b>16.6 years</b>, so during 2027.'),
 n('UK hedgehogs are declining at 4 % per year from 200 000 in 2022. How many are predicted in 2028?', 200000 * 0.96 ** 6, 'hedgehogs',
   'N = 200 000 \u00d7 0.96\u2076 = 200 000 \u00d7 0.7828 = <b>156 552</b>.'),
 n('A straight line passes through A(8, 2) and B(4, 5). What is its gradient?', (5 - 2) / (4 - 8), '',
   'm = (5 \u2212 2) \u00f7 (4 \u2212 8) = 3 \u00f7 \u22124 = <b>\u22120.75</b>.', rtol=0.005),
 n('For that line through A(8, 2) and B(4, 5), what is the y-intercept?', 2 - (-0.75) * 8, '',
   'c = y \u2212 mx = 2 \u2212 (\u22120.75 \u00d7 8) = <b>8</b>, so y = \u22120.75x + 8.', rtol=0.005),
 n('DMSP was 2.8 mol l\u207b\u00b9 at 5 minutes and 5.6 mol l\u207b\u00b9 at 10 minutes. What is the gradient of the line describing DMSP production?', 0.56, 'mol l\u207b\u00b9 min\u207b\u00b9',
   '(5.6 \u2212 2.8) \u00f7 (10 \u2212 5) = <b>0.56</b>, and c = 0, so y = 0.56x.'),
 n('Methionine is consumed as DMSP is produced, so its line is perpendicular to the DMSP line. Methionine was 18 mol l\u207b\u00b9 at 5 minutes. At what time, in minutes, does methionine reach 0?', (18 + (1 / 0.56) * 5) / (1 / 0.56), 'minutes',
   'Perpendicular gradient = \u22121 \u00f7 0.56 = \u22121.786. c = 18 + 1.786 \u00d7 5 = 26.93. Set y = 0: t = 26.93 \u00f7 1.786 = <b>15.1 minutes</b>.'),
 m('Which of these equations does NOT give a straight line graph?', ['y = 4x + 3', 'y = 2(5x + 2)', 'y = x(3x + 1)', 'y = 4'], 2,
   'y = x(3x + 1) expands to 3x\u00b2 + x, which has an x\u00b2 term, so it is a curve. y = 4 is a horizontal straight line.'),
 m('For bacteria where y = cells ml\u207b\u00b9 and x = time (h), which equation shows the highest initial concentration?',
   ['y = 2.45x + 4.32', 'y = \u22125.82x + 0.76', 'y = 1.73x + 9.51', 'they are equal'], 2,
   'The initial concentration is c, the y-intercept at x = 0. The largest is <b>9.51</b>. The highest growth rate is the largest gradient, 2.45.'),
 n('The Monod equation linearised gives 1/\u00b5 on the y axis and 1/s on the x axis. Two points are (0.50, 0.20) and (0.76, 0.24). What is the value of 1/\u00b5max?', 0.20 - ((0.24 - 0.20) / (0.76 - 0.50)) * 0.50, '',
   'm = (0.24 \u2212 0.20) \u00f7 (0.76 \u2212 0.50) = 0.1538; the y-intercept is 1/\u00b5max = 0.20 \u2212 0.1538 \u00d7 0.50 = <b>0.123</b> (so \u00b5max = 8.13).', rtol=0.01),
 n('For y = ax/(b + x) converted to a straight line with 1/y against 1/x, what is the gradient when a = 4 and b = 6?', 6 / 4, '',
   '1/y = (b/a)(1/x) + 1/a, so the gradient is b/a = 6 \u00f7 4 = <b>1.5</b>.', rtol=0.005),
]

W4 = [  # Chapters 8-9: calculus and further applied questions
 m('Differentiate y = 3x\u00b3 \u2212 2x\u00b2 + 8 with respect to x.', ['9x\u00b2 \u2212 4x', '9x\u00b2 \u2212 4x + 8', '3x\u00b2 \u2212 2x', '9x \u2212 4'], 0,
   'Multiply by the power and reduce it by one: 3x\u00b3 \u2192 9x\u00b2, \u22122x\u00b2 \u2192 \u22124x, and the constant 8 differentiates to 0.'),
 m('Differentiate y = 2x\u207b\u00b2 + 3x with respect to x.', ['\u22124x\u207b\u00b3 + 3', '\u22124x\u207b\u00b3', '4x\u207b\u00b3 + 3', '\u22122x\u207b\u00b3 + 3'], 0,
   '2x\u207b\u00b2 \u2192 2 \u00d7 (\u22122)x\u207b\u00b3 = \u22124x\u207b\u00b3; 3x \u2192 3.'),
 m('Differentiate y = 2e\u00b3\u02e3 with respect to x.', ['6e\u00b3\u02e3', '2e\u00b3\u02e3', '3e\u00b3\u02e3', '6e\u02e3'], 0,
   'd/dx of e^{kx} is ke^{kx}, so 2e\u00b3\u02e3 \u2192 2 \u00d7 3 \u00d7 e\u00b3\u02e3 = <b>6e\u00b3\u02e3</b>.'),
 m('Apply the power rule to N = N\u2080e\u1d4f\u1d57. What is dN/dt?', ['kN\u2080e\u1d4f\u1d57', 'N\u2080e\u1d4f\u1d57', 'ktN\u2080e\u1d4f\u1d57', 'kN\u2080'], 0,
   'dN/dt = kN\u2080e\u1d4f\u1d57, which is just kN: the growth rate is proportional to the population size.'),
 n('Flocks of starlings follow y = \u22126392x\u00b2 + 55627x \u2212 49063, where x is months with August = 0. In which month number were numbers at their peak?', 55627 / (2 * 6392), 'months',
   'Turning point at x = \u2212b/2a = 55627 \u00f7 (2 \u00d7 6392) = <b>4.35</b>, so month 4, December.'),
 n('For those starlings, how many were there at the beginning of the following February (x = 6)?', -6392 * 36 + 55627 * 6 - 49063, 'starlings',
   '\u22126392(36) + 55627(6) \u2212 49063 = \u2212230 112 + 333 762 \u2212 49 063 = <b>54 587 starlings</b>.'),
 n('The growth rate of butterflies is dN/dt = 2t + 2, with N = 5 at t = 0. How many butterflies after 3 weeks?', 3 ** 2 + 2 * 3 + 5, 'butterflies',
   'Integrate: N = t\u00b2 + 2t + C. N(0) = 5 so C = 5. N(3) = 9 + 6 + 5 = <b>20 butterflies</b>.'),
 n('Oxygen consumption follows dR/dt = 3t + 2 (ml min\u207b\u00b9). What is the total oxygen consumed from t = 1 to t = 5 minutes?', (1.5 * 25 + 10) - (1.5 + 2), 'ml',
   'Integrate between the limits: [1.5t\u00b2 + 2t] from 1 to 5 = (37.5 + 10) \u2212 (1.5 + 2) = <b>44 ml</b>.'),
 n('A beach had seals and penguins in a ratio of 1 : 4. There were 160 seals. How many penguins?', 160 * 4, 'penguins', '160 \u00d7 4 = <b>640 penguins</b>.', rtol=0.001),
 n('There were 8 mice in 20 m\u00b2 of woodland. Assuming even distribution, how many in 0.5 km\u00b2?', 8 * (0.5 * 1e6) / 20, 'mice',
   '0.5 km\u00b2 = 500 000 m\u00b2; 8 \u00d7 500 000 \u00f7 20 = <b>200 000 mice</b>.'),
 n('Each goldfish requires 7.5 litres of water. How many goldfish could you keep in a tank 45 cm \u00d7 78 cm \u00d7 150 cm?', math.floor(45 * 78 * 150 / 1000 / 7.5), 'goldfish',
   'Volume = 526 500 cm\u00b3 = 526.5 L; 526.5 \u00f7 7.5 = 70.2, so <b>70 goldfish</b>.', rtol=0.001),
 n('A 2.0 mm length of blood capillary has a diameter of 9 \u00b5m and approximates to a cylinder. What is its volume in \u00b5l?', PI * (4.5e-4) ** 2 * 0.2 * 1e3, '\u00b5l',
   'r = 4.5 \u00b5m = 4.5 \u00d7 10\u207b\u2074 cm, length 0.2 cm; V = \u03c0r\u00b2h = 1.27 \u00d7 10\u207b\u2077 cm\u00b3 = <b>1.27 \u00d7 10\u207b\u2074 \u00b5l</b>.'),
 n('Red blood cells flow through that 2.0 mm capillary at 0.8 cm s\u207b\u00b9. How long does each cell take to pass through, in seconds?', 0.2 / 0.8, 's',
   '0.2 cm \u00f7 0.8 cm s\u207b\u00b9 = <b>0.25 s</b>.'),
 n('If 5000 red blood cells of mean volume 10 femtolitres are in that capillary, what percentage of the capillary volume do they occupy?', (5000 * 10e-15 * 1e6) / (PI * (4.5e-4) ** 2 * 0.2 * 1e3) * 100, '%',
   'Cells = 5000 \u00d7 10 fl = 5 \u00d7 10\u207b\u2075 \u00b5l; capillary = 1.27 \u00d7 10\u207b\u2074 \u00b5l; 5 \u00d7 10\u207b\u2075 \u00f7 1.27 \u00d7 10\u207b\u2074 = <b>39.3 %</b>.'),
 n('In 1900 lead in Barton Broad sediment was 130 \u00b5g g\u207b\u00b9; by 1960 it was 52 \u00b5g g\u207b\u00b9. What was the percentage decrease?', (130 - 52) / 130 * 100, '%',
   '(130 \u2212 52) \u00f7 130 \u00d7 100 = <b>60 %</b>.'),
 n('How many moles of Pb were in a gram of that 1900 sediment? (molar mass Pb 207.2 g mol\u207b\u00b9)', 130e-6 / 207.2, 'mol',
   '130 \u00b5g = 1.3 \u00d7 10\u207b\u2074 g; \u00f7 207.2 = <b>6.27 \u00d7 10\u207b\u2077 mol</b>.'),
 n('To mimic the 1960 lead level in the lab, a flask holds 50 g of sediment. How much Pb, in mg, must be added?', 50 * 52e-6 * 1000, 'mg',
   '52 \u00b5g g\u207b\u00b9 \u00d7 50 g = 2600 \u00b5g = <b>2.6 mg</b>.'),
 n('A bacterium of volume 0.0255 \u00b5m\u00b3: 100 \u00b5l of a 10\u207b\u2075 dilution gave 48 cfu. What was the concentration in the original culture, in cfu ml\u207b\u00b9?', 48 / 0.1 * 1e5, 'cfu ml\u207b\u00b9',
   '48 \u00f7 0.1 ml = 480; \u00d7 10\u2075 = <b>4.8 \u00d7 10\u2077 cfu ml\u207b\u00b9</b>.'),
 n('A tank with a 4.5 litre capacity needs Na\u2083PO\u2084 at 0.36 \u00b5mol l\u207b\u00b9. What mass is required, in mg? (molar mass 163.94)', 0.36e-6 * 4.5 * 163.94 * 1000, 'mg',
   '0.36 \u00d7 10\u207b\u2076 \u00d7 4.5 = 1.62 \u00b5mol; \u00d7 163.94 = 266 \u00b5g = <b>0.266 mg</b>.'),
 n('If that Na\u2083PO\u2084 is supplied as a 0.5 mM solution, what volume must be added to the 4.5 L tank, in mL?', 0.36e-6 * 4.5 / 0.5e-3 * 1000, 'mL',
   'V\u2081 = M\u2082V\u2082 \u00f7 M\u2081 = (0.36 \u00d7 10\u207b\u2076 \u00d7 4.5) \u00f7 (0.5 \u00d7 10\u207b\u00b3) = 3.24 \u00d7 10\u207b\u00b3 L = <b>3.24 mL</b>.'),
]

PAPERS = [('maths-mock-1', 'Maths test mock 1', T1), ('maths-mock-2', 'Maths test mock 2', T2), ('maths-mock-3', 'Maths test mock 3', T3),
          ('maths-book-1', 'Workbook 1: rearranging, measurements and volumes (ch 1-2)', W1),
          ('maths-book-2', 'Workbook 2: dilutions, CFU, moles and molarity (ch 3-4)', W2),
          ('maths-book-3', 'Workbook 3: logs, pH and graphs (ch 5-7)', W3),
          ('maths-book-4', 'Workbook 4: calculus and further applied questions (ch 8-9)', W4),
          ('maths-book-5', 'Workbook 5: 144 mixed questions with figures', W5),
          ('maths-book-6', 'Workbook 6: every workbook question not yet done', W6)]

W6NOTE = ('Every question in the module\'s own Maths Workbook that is not in Workbooks 1-3 '
          'or in Workbook 5 questions 101-120. Chapters 1 to 9, in order, each stem tagged '
          'with its chapter and question number so it can be checked against the official '
          'Chapter answers on Blackboard. Rearrangement and discursive questions are set as '
          'multiple choice so they can be marked. Answers are worked here, not official.')

W5NOTE = ("Written to fill the gap left by Workbooks 1-4: those turn the module workbook's graph "
          'questions into coordinate algebra, so nothing in them rehearses reading a figure. '
          'Twenty-six questions here are built on plotted figures. Part 1 (questions 1-100) is '
          'written in the workbook style rather than taken from it. Part 2 (101-144) covers the '
          'questions the module workbook does contain that Workbooks 1-4 miss, chapter 9 above '
          'all. Answers throughout are worked here, not official: cross-check against the '
          'Chapter answers on Blackboard. Calculator allowed, equations sheet given.')


def build():
    papers = []
    for pid, title, qs in PAPERS:
        for i, q in enumerate(qs):
            q['id'] = f'{pid}-q{i + 1}'
            for j, p in enumerate(q['parts']):
                p['id'] = f'{pid}-q{i + 1}{"abcdefghijkl"[j]}'
                if p['type'] == 'num':
                    v = p['value']
                    p['value'] = float(f'{v:.4g}') if v else 0.0
        total = sum(p['marks'] for q in qs for p in q['parts'])
        note = W6NOTE if pid == 'maths-book-6' else W5NOTE if pid == 'maths-book-5' else (WNOTE if pid.startswith('maths-book') else NOTE)
        dur = '2 hours 30 minutes' if pid in ('maths-book-5', 'maths-book-6') else '40 minutes (2 hours allowed in the real test)'
        papers.append({'id': pid, 'title': title, 'lecture': 'Week 12 maths test', 'hub': HUB, 'marks': total,
                       'printable': True, 'note': note, 'duration': dur, 'code': 'BIO-4008Y',
                       'equations': EQUATIONS, 'questions': qs})
    out = {'subject': 'Professional Skills for Biosciences', 'module': 'BIO-4008Y', 'keep_questions': True, 'papers': papers}
    json.dump(out, open(os.path.join(HERE, 'professional-skills.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in papers:
        print(p['id'], len(p['questions']), 'questions', p['marks'], 'marks')


if __name__ == '__main__':
    build()
