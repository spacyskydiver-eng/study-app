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

PAPERS = [('maths-mock-1', 'Maths test mock 1', T1), ('maths-mock-2', 'Maths test mock 2', T2), ('maths-mock-3', 'Maths test mock 3', T3)]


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
        papers.append({'id': pid, 'title': title, 'lecture': 'Week 12 maths test', 'hub': HUB, 'marks': total, 'note': NOTE,
                       'printable': True, 'duration': '40 minutes (2 hours allowed in the real test)', 'code': 'BIO-4008Y',
                       'equations': EQUATIONS, 'questions': qs})
    out = {'subject': 'Professional Skills for Biosciences', 'module': 'BIO-4008Y', 'keep_questions': True, 'papers': papers}
    json.dump(out, open(os.path.join(HERE, 'professional-skills.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in papers:
        print(p['id'], len(p['questions']), 'questions', p['marks'], 'marks')


if __name__ == '__main__':
    build()
