#!/usr/bin/env python3
"""Build data/drills.json: practice questions for every card on the January exam tracker.

Usage:  python3 tools/make_drills.py      (after tools/make_prep.py, whose card ids it checks)

These are written for this site, not by UEA. They copy the style of what the January papers ask but
not their numbers. Every calculated answer is worked out here in code, never typed in.

  N(question, value, unit, working)      a number, marked within 1.5 % unless tol is given
  M(question, right, [wrong...], why)    multiple choice; the order is shuffled once, here
  S(question, model answer)              written answer, compared with the model and self-marked
A Section B card is {step number: [questions]} plus 'full', one exam-style question on all of it.
A Section A topic is just a list.
"""
import json
import math
import os
import random

from drill_stems import STEMS, WHYS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
R = 8.314
log, ln = math.log10, math.log


def N(q, value, unit='', why='', tol=None, ctx=None):
    return {'t': 'num', 'q': q, 'value': value, 'unit': unit, 'why': why,
            'tol': tol if tol is not None else max(abs(value) * .015, 1e-15), 'ctx': ctx}


def M(q, right, wrong, why='', ctx=None):
    return {'t': 'mcq', 'q': q, 'right': right, 'wrong': wrong, 'why': why, 'ctx': ctx}


def S(q, model, ctx=None):
    return {'t': 'self', 'q': q, 'why': model, 'ctx': ctx}


def table(head, rows):
    return ('<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>')


def sci(x, d=2):
    m, e = f'{x:.{d}e}'.split('e')
    return f'{m} × 10<sup>{int(e)}</sup>'.replace('-', '−')


def neg(x, d=2):
    return f'{x:.{d}f}'.replace('-', '−')


C = {}

# ---------------------------------------------------------------- chemistry, Section B
def hh(pka, a, ha):
    return pka + log(a / ha)


def q_hh(pka, a, ha, name, u='mM'):
    v = hh(pka, a, ha)
    return N(f'{name} buffer: {ha} {u} acid (HA) and {a} {u} conjugate base (A⁻). pKa = {pka}. What is the pH?', v, '',
             f'pH = {pka} + log({a} ÷ {ha}) = {pka} + ({neg(log(a/ha))}) = <b>{v:.2f}</b>', .02)


ka = 1.34e-5
pk = round(-log(ka), 2)
C['b-chem-buffer'] = {
    1: [N('Lactic acid has Ka = 1.38 × 10⁻⁴. What is its pKa?', -log(1.38e-4), '', f'−log(1.38 × 10⁻⁴) = <b>{-log(1.38e-4):.2f}</b>', .02),
        N('HEPES has pKa = 7.50. What is its Ka, in M?', 10**-7.5, 'M', f'10<sup>−7.50</sup> = <b>{sci(10**-7.5)}</b>', 10**-7.5 * .03),
        M('Acid X has pKa 3.1 and acid Y has pKa 6.4. Which is stronger?', 'X, because a lower pKa means a bigger Ka', ['Y, because a higher pKa means a bigger Ka', 'Y, because it has more H⁺ to give', 'They are equal at pH 7'], 'pKa = −log Ka, so a small pKa is a large Ka: more of it dissociates.')],
    2: [q_hh(4.76, 150, 100, 'Acetate'), q_hh(7.21, 20, 80, 'Phosphate'),
        M('When is the pH of a buffer exactly equal to its pKa?', 'When [A⁻] = [HA]', ['When [A⁻] = 0', 'When the pH is 7', 'When [HA] is twice [A⁻]'], 'log(1) = 0, so pH = pKa.')],
    3: [N('How many mmol of acetate are in 500 mL of a 0.20 M solution?', 100, 'mmol', '0.20 mol/L × 0.500 L = 0.100 mol = <b>100 mmol</b>'),
        N('A buffer has 0.050 M HA and 40 mM A⁻. What is [A⁻] ÷ [HA]?', .8, '', '0.050 M = 50 mM. 40 ÷ 50 = <b>0.80</b>')],
    4: [N('A buffer has 100 mM A⁻ and 100 mM HA. HCl is added to 20 mM. What is the new [A⁻]?', 80, 'mM', 'H⁺ turns A⁻ into HA: 100 − 20 = <b>80 mM</b>. HA becomes 120 mM.'),
        N('A buffer has 60 mM HA and 90 mM A⁻. NaOH is added to 15 mM. What is the new [HA]?', 45, 'mM', 'OH⁻ takes H⁺ from HA: 60 − 15 = <b>45 mM</b>. A⁻ becomes 105 mM.'),
        M('NaOH is added to a buffer. What happens?', 'HA goes down, A⁻ goes up', ['HA goes up, A⁻ goes down', 'Both go down', 'Only the pKa changes'], 'OH⁻ + HA → H₂O + A⁻. The pKa never changes.')],
    5: [N('After adding HCl a buffer has 80 mM A⁻ and 120 mM HA. pKa = 4.76. What is the pH?', hh(4.76, 80, 120), '', f'4.76 + log(80 ÷ 120) = 4.76 − 0.18 = <b>{hh(4.76,80,120):.2f}</b>', .02),
        N('After adding NaOH a buffer has 105 mM A⁻ and 45 mM HA. pKa = 7.21. What is the pH?', hh(7.21, 105, 45), '', f'7.21 + log(105 ÷ 45) = 7.21 + 0.37 = <b>{hh(7.21,105,45):.2f}</b>', .02)],
    6: [M('A buffer was at pH 4.90. You add HCl and calculate pH 5.06. What went wrong?', 'You added x to A⁻ and took it from HA: the wrong way round', ['Nothing, HCl raises the pH of a buffer', 'You should have used pKb', 'You forgot to convert to kelvin'], 'Acid must lower the pH. Acid: A⁻ down, HA up.')],
    'full': {'intro': f'A buffer contains 120 mM propanoic acid and 180 mM sodium propanoate. Ka of propanoic acid = 1.34 × 10⁻⁵ M. HCl is then added to a final concentration of 40 mM. Ignore the volume change.', 'qs': [
        N('(a) Calculate the pKa.', pk, '', f'−log(1.34 × 10⁻⁵) = <b>{pk}</b>', .02),
        N('(b) Calculate the pH of the buffer before the HCl.', hh(pk, 180, 120), '', f'{pk} + log(180 ÷ 120) = <b>{hh(pk,180,120):.2f}</b>', .02),
        N('(c) What is the concentration of propanoate after the HCl?', 140, 'mM', '180 − 40 = <b>140 mM</b>'),
        N('(d) And of propanoic acid?', 160, 'mM', '120 + 40 = <b>160 mM</b>'),
        N('(e) Calculate the new pH.', hh(pk, 140, 160), '', f'{pk} + log(140 ÷ 160) = <b>{hh(pk,140,160):.2f}</b>. Lower than before, as it must be.', .02)]},
}

dG = lambda K, T: -R * T * ln(K) / 1000
g75 = dG(75, 310)
C['b-chem-thermo'] = {
    1: [M('A + B ⇌ C. What is K?', '[C] ÷ ([A][B])', ['([A][B]) ÷ [C]', '[C] ÷ ([A] + [B])', '[C] − [A][B]'], 'Products over reactants, multiplied together.'),
        M('2A ⇌ B. What is K?', '[B] ÷ [A]²', ['[B] ÷ 2[A]', '[A]² ÷ [B]', '[B] ÷ [A]'], 'The coefficient becomes the power.')],
    2: [N('A + B ⇌ C starts with 10 mM A, 10 mM B and no C. At equilibrium [C] = 4 mM. What is [A]?', 6, 'mM', 'Each C made uses one A: 10 − 4 = <b>6 mM</b>'),
        N('A ⇌ B, K = 4. You start with 100 mM A and no B. What is [B] at equilibrium?', 80, 'mM', 'B = x, A = 100 − x. x ÷ (100 − x) = 4, so x = 400 − 4x, x = <b>80 mM</b>'),
        N('A + B ⇌ C, K = 50 M⁻¹. A and B started equal. At equilibrium [C] = 20 mM. What was the starting [A]?', 40, 'mM', '[A]² = [C] ÷ K = 0.020 ÷ 50 = 0.0004, so [A] = 0.020 M = 20 mM at equilibrium. Start = 20 + 20 = <b>40 mM</b>')],
    3: [M('K = 0.02. What does that tell you?', 'Reactants are favoured and ΔG° is positive', ['Products are favoured and ΔG° is negative', 'Reactants are favoured and ΔG° is negative', 'The reaction is slow'], 'K below 1: ln K is negative, so −RT ln K is positive. K says nothing about speed.'),
        M('What is ΔG° when K = 1?', 'Zero', ['Positive', 'Negative', 'Equal to ΔH°'], 'ln 1 = 0.')],
    4: [N('Convert 37 °C to kelvin.', 310, 'K', '37 + 273 = <b>310 K</b>', .3),
        N('K = 25 at 25 °C. Calculate ΔG° in kJ mol⁻¹.', dG(25, 298), 'kJ mol⁻¹', f'−8.314 × 298 × ln 25 = −8.314 × 298 × 3.219 = {neg(dG(25,298)*1000,0)} J = <b>{neg(dG(25,298))} kJ mol⁻¹</b>'),
        N('K = 0.002 at 37 °C. Calculate ΔG° in kJ mol⁻¹.', dG(.002, 310), 'kJ mol⁻¹', f'−8.314 × 310 × ln 0.002 = −8.314 × 310 × (−6.215) = <b>+{dG(.002,310):.2f} kJ mol⁻¹</b>')],
    5: [N('ΔG = −12.0 kJ mol⁻¹, ΔS = −40 J mol⁻¹ K⁻¹, T = 298 K. Calculate ΔH in kJ mol⁻¹.', -12 - 298 * .04, 'kJ mol⁻¹', f'ΔS = −0.040 kJ. ΔH = −12.0 + 298 × (−0.040) = −12.0 − 11.92 = <b>{neg(-12-298*.04)} kJ mol⁻¹</b>'),
        N('ΔG = +5.0 kJ mol⁻¹, ΔS = +60 J mol⁻¹ K⁻¹, T = 310 K. Calculate ΔH in kJ mol⁻¹.', 5 + 310 * .06, 'kJ mol⁻¹', '5.0 + 310 × 0.060 = 5.0 + 18.6 = <b>+23.6 kJ mol⁻¹</b>')],
    6: [M('ΔH = −24 kJ mol⁻¹. The reaction is', 'exothermic', ['endothermic', 'endergonic', 'at equilibrium'], 'Negative ΔH gives out heat.'),
        M('A reaction makes its beaker go cold. What is it, and what is the sign of ΔH?', 'Endothermic, ΔH positive', ['Endothermic, ΔH negative', 'Exothermic, ΔH negative', 'Exothermic, ΔH positive'], 'It takes heat in from the surroundings.')],
    'full': {'intro': 'A + B ⇌ C at 37 °C. A and B start at equal concentrations with no C. At equilibrium [C] = 30 mM and K = 75 M⁻¹. For the forward reaction ΔS = +25 J mol⁻¹ K⁻¹.', 'qs': [
        N('(a) What is [A] at equilibrium?', 20, 'mM', '[A]² = 0.030 ÷ 75 = 0.0004, so [A] = 0.020 M = <b>20 mM</b>'),
        N('(b) What was the starting concentration of A?', 50, 'mM', '20 left + 30 used = <b>50 mM</b>'),
        M('(c) Is the forward reaction feasible under standard conditions?', 'Yes: K is above 1, so ΔG° is negative', ['No: K is above 1, so ΔG° is positive', 'Yes: K is above 1, so ΔH is negative', 'It cannot be told from K'], 'ΔG° = −RT ln K.'),
        N('(d) Calculate ΔG° in kJ mol⁻¹.', g75, 'kJ mol⁻¹', f'−8.314 × 310 × ln 75 = <b>{neg(g75)} kJ mol⁻¹</b>'),
        N('(e) Calculate ΔH in kJ mol⁻¹.', g75 + 310 * .025, 'kJ mol⁻¹', f'{neg(g75)} + 310 × 0.025 = {neg(g75)} + 7.75 = <b>{neg(g75+7.75)} kJ mol⁻¹</b>', .06),
        M('(f) Exothermic or endothermic?', 'Exothermic', ['Endothermic'], 'ΔH is negative.')]},
}

C['b-chem-lewis'] = {
    1: [N('How many valence electrons in total does methanol, CH₃OH, have?', 14, '', 'C 4 + O 6 + four H = 4 + 6 + 4 = <b>14</b>', .1),
        N('And methanal, CH₂O?', 12, '', 'C 4 + O 6 + two H = <b>12</b>', .1),
        M('How is carbon joined to oxygen in methanal, CH₂O?', 'A double bond', ['A single bond', 'A triple bond', 'An ionic bond'], 'Carbon has two C–H bonds, so it needs two more bonds to fill its octet.')],
    2: [N('How many lone pairs are there in dichloromethane, CH₂Cl₂?', 6, '', 'Three on each Cl: <b>6</b>. None on C or H.', .1),
        N('How many lone pairs are there in ethanol?', 2, '', 'Both on the O: <b>2</b>', .1),
        N('How many lone pairs are on the nitrogen of methylamine, CH₃NH₂?', 1, '', 'N has 5 valence electrons and uses 3 in bonds, leaving <b>1</b> pair.', .1)],
    3: [M('Which hydrogen in CH₃CH₂OH can hydrogen bond to water\'s oxygen?', 'The one on the O', ['Any of the CH₃ ones', 'Either of the CH₂ ones', 'All six'], 'Only H on N, O or F is δ+ enough. C–H is hardly polar.'),
        M('Which molecule has no H it can donate to a hydrogen bond?', 'CH₃OCH₃', ['CH₃OH', 'CH₃NH₂', 'HF'], 'Every H is on carbon. Its O can still accept one.')],
    4: [M('A hydrogen bond between methanol and water runs between', 'the H on methanol\'s O and a lone pair on water\'s O', ['an H on methanol\'s C and water\'s O', 'methanol\'s O and water\'s O directly', 'the two hydrogens'], 'δ+ H to a lone pair, drawn dashed.'),
        S('Draw a hydrogen bond between methylamine and water, with methylamine donating.', 'CH₃–N(H)–H · · · · :OH₂. Dashed line from an H on the N to a lone pair on water\'s O. Lone pairs shown (1 on N, 2 on O). δ+ on the H, δ− on the O.')],
    5: [M('Name the functional group in CH₃CHO.', 'Aldehyde', ['Ketone', 'Carboxyl', 'Hydroxyl'], 'C=O with an H on the same carbon, at the end of the chain.'),
        M('Name the functional group in CH₃SH.', 'Thiol', ['Hydroxyl', 'Amino', 'Ester'], 'It is –SH.'),
        M('Which of these has an ester group?', 'CH₃COOCH₃', ['CH₃COOH', 'CH₃COCH₃', 'CH₃OCH₃'], 'C(=O)–O–C. The acid ends in O–H, the ketone has no second O, the ether no C=O.')],
    6: [N('Oxidation number of carbon in CH₄?', -4, '', 'C is more electronegative than H, so it takes all 8: 4 − 8 = <b>−4</b>', .1),
        N('Oxidation number of carbon in CO₂?', 4, '', 'O takes everything: 4 − 0 = <b>+4</b>', .1),
        N('Oxidation number of carbon in CH₂Cl₂?', 0, '', 'It wins 2 H bonds (−2) and loses 2 Cl bonds (+2): <b>0</b>', .1),
        N('Oxidation number of nitrogen in NH₃?', -3, '', 'It wins three N–H bonds: <b>−3</b>', .1)],
    'full': {'intro': 'Answer on paper for methylamine (CH₃NH₂), methanal (CH₂O) and fluoroethane (CH₃CH₂F).', 'qs': [
        S('(a) Draw all three Lewis structures in full.', 'Methylamine: C with three H, single bond to N, N with two H and <b>1</b> lone pair.<br>Methanal: C with two H, double bond to O, O with <b>2</b> lone pairs.<br>Fluoroethane: C–C, five C–H, one C–F, F with <b>3</b> lone pairs.'),
        M('(b) Which can donate a hydrogen bond to water?', 'Methylamine only', ['Methanal only', 'Fluoroethane only', 'All three'], 'Only its H atoms are on N, O or F. In fluoroethane the H atoms are on carbon, not on F.'),
        M('(c) What functional group is in methylamine?', 'Amino', ['Amide', 'Aldehyde', 'Hydroxyl'], '–NH₂. An amide would need a C=O next to it.'),
        N('(d) Oxidation number of carbon in methylamine?', -2, '', 'Wins three C–H (−3), loses one C–N (+1): <b>−2</b>', .1),
        N('(e) Oxidation number of carbon in methanal?', 0, '', 'Wins two C–H (−2), loses the double bond to O (+2): <b>0</b>', .1)]},
}

E = table(['Half-reaction', 'E°′ (V)'], [['O₂ + 4H⁺ + 4e⁻ → 2H₂O', '+0.82'], ['cytochrome c (Fe³⁺) + e⁻ → cytochrome c (Fe²⁺)', '+0.25'], ['fumarate + 2H⁺ + 2e⁻ → succinate', '+0.03'], ['oxaloacetate + 2H⁺ + 2e⁻ → malate', '−0.17'], ['pyruvate + 2H⁺ + 2e⁻ → lactate', '−0.19'], ['NAD⁺ + H⁺ + 2e⁻ → NADH', '−0.32']])
C['b-chem-redox'] = {
    1: [M('Pyruvate/lactate and NAD⁺/NADH are mixed. Which runs as the reduction?', 'pyruvate → lactate', ['NAD⁺ → NADH', 'lactate → pyruvate', 'Neither, both are negative'], '−0.19 is more positive than −0.32.', E),
        M('Cytochrome c and fumarate. Which gets reduced?', 'Cytochrome c', ['Fumarate', 'Succinate', 'Both'], '+0.25 beats +0.03.', E)],
    2: [M('Write the NAD⁺ half-reaction as an oxidation.', 'NADH → NAD⁺ + H⁺ + 2e⁻', ['NAD⁺ + H⁺ + 2e⁻ → NADH', 'NADH + 2e⁻ → NAD⁺ + H⁺', 'NAD⁺ → NADH + 2e⁻'], 'Reverse the whole thing. Oxidation loses electrons, so they are on the right.', E)],
    3: [N('How many cytochrome c are reduced by one NADH?', 2, '', 'NADH gives 2 electrons, each cytochrome c takes 1: <b>2</b>', .1, E),
        M('You double the cytochrome c half-reaction to balance electrons. Its E°′ becomes', '+0.25 V, unchanged', ['+0.50 V', '+0.125 V', '−0.25 V'], 'E° is a potential, not an amount. Never multiply it.', E)],
    4: [N('NADH reduces pyruvate. What is ΔE°′?', .13, 'V', '−0.19 − (−0.32) = <b>+0.13 V</b>', .005, E),
        N('NADH reduces O₂. What is ΔE°′?', 1.14, 'V', '0.82 − (−0.32) = <b>+1.14 V</b>', .01, E),
        N('Succinate reduces cytochrome c. What is ΔE°′?', .22, 'V', '0.25 − 0.03 = <b>+0.22 V</b>', .005, E)],
    'full': {'intro': 'Malate, oxaloacetate, NAD⁺ and NADH are mixed under standard conditions.' + E, 'qs': [
        M('(a) Which reaction is spontaneous?', 'oxaloacetate + NADH + H⁺ → malate + NAD⁺', ['malate + NAD⁺ → oxaloacetate + NADH + H⁺', 'malate + NADH → oxaloacetate + NAD⁺', 'oxaloacetate + NAD⁺ → malate + NADH'], '−0.17 is more positive than −0.32, so oxaloacetate is reduced and NADH oxidised.'),
        S('(b) Explain the direction in one sentence.', 'Oxaloacetate has the more positive reduction potential, so it has the greater affinity for electrons and is reduced, while NADH is oxidised.'),
        N('(c) Calculate ΔE°′.', .15, 'V', '−0.17 − (−0.32) = <b>+0.15 V</b>', .005)]},
}

C['b-chem-beer'] = {
    1: [N('A = 0.42, ε = 6,220 M⁻¹ cm⁻¹, l = 1 cm. What is the concentration in µM?', .42 / 6220 * 1e6, 'µM', f'0.42 ÷ 6,220 = 6.75 × 10⁻⁵ M = <b>{.42/6220*1e6:.1f} µM</b>'),
        N('A protein with ε = 43,800 M⁻¹ cm⁻¹ reads 0.55 in a 1 cm cuvette. Concentration in µM?', .55 / 43800 * 1e6, 'µM', f'0.55 ÷ 43,800 = <b>{.55/43800*1e6:.1f} µM</b>'),
        N('What absorbance does 25 µM of something with ε = 12,000 M⁻¹ cm⁻¹ give in 1 cm?', .3, '', '12,000 × 25 × 10⁻⁶ × 1 = <b>0.30</b>')],
    2: [N('A sample reads 0.60 in a 1 cm cuvette. What does it read in a 0.5 cm one?', .3, '', 'Half the path, half the absorbance: <b>0.30</b>'),
        N('A sample reads 0.24 in a 0.2 cm cuvette. What would it read in 1 cm?', 1.2, '', 'Five times the path: 0.24 × 5 = <b>1.2</b>')],
    3: [M('A sample reads 2.3. What next?', 'Dilute it, measure again, multiply by the dilution factor', ['Use 2.3 in Beer-Lambert as it is', 'Halve the reading', 'Use a longer cuvette'], 'At high absorbance almost no light gets through, so the reading is no longer proportional to concentration.'),
        N('A sample is diluted 10-fold and reads 0.34. ε = 11,000 M⁻¹ cm⁻¹, l = 1 cm. What was the original concentration in µM?', .34 / 11000 * 1e7, 'µM', f'0.34 ÷ 11,000 = 30.9 µM in the cuvette. × 10 = <b>{.34/11000*1e7:.0f} µM</b>')],
    'full': {'intro': 'A protein has ε₂₈₀ = 28,000 M⁻¹ cm⁻¹. Solution 1 reads 0.70 in a 1 cm cuvette. Solution 2 reads 2.1.', 'qs': [
        N('(a) Concentration of solution 1 in µM?', 25, 'µM', '0.70 ÷ 28,000 = 2.5 × 10⁻⁵ M = <b>25 µM</b>'),
        M('(b) In a 0.5 cm cuvette solution 1 would read', 'lower', ['higher', 'the same'], '0.35: A is proportional to l.'),
        S('(c) What two extra steps does solution 2 need, and why?', 'Dilute it by a known factor so the reading falls in the linear range, then multiply the concentration by that factor. At 2.1 less than 1 % of the light gets through, so Beer-Lambert no longer holds.')]},
}


def coord_svg():
    pts = [(0, 0), (1, 50), (2, 20), (3, 90), (4, -10), (5, 25), (6, -30)]
    X = lambda i: 60 + i * 75
    Y = lambda e: 170 - e * 1.4
    d = f'M{X(0)-20},{Y(0)} L{X(0)},{Y(0)}'
    for (a, ea), (b2, eb) in zip(pts, pts[1:]):
        d += f' C{X(a)+38},{Y(ea)} {X(b2)-38},{Y(eb)} {X(b2)},{Y(eb)}'
    d += f' L{X(6)+20},{Y(-30)}'
    lab = ''.join(f'<text x="{X(i)}" y="{Y(e)-8 if i%2 else Y(e)+18}" text-anchor="middle">{n} ({neg(e,0)})</text>' for (i, e), n in zip(pts, ['R', '1', '2', '3', '4', '5', 'P']))
    return f'<svg viewBox="0 0 570 240" role="img" aria-label="Reaction coordinate diagram"><path d="{d}" fill="none" stroke="currentColor" stroke-width="2.5"/><g fill="currentColor" font-size="13">{lab}</g></svg>'


CO = coord_svg() + '<p>Energies in kJ mol⁻¹ are in brackets.</p>'
C['b-chem-coord'] = {
    1: [M('What goes on the axes of a reaction coordinate diagram?', 'Free energy up the side, reaction coordinate along the bottom', ['Rate up the side, time along the bottom', 'Concentration up the side, time along the bottom', 'Temperature up the side, reaction coordinate along the bottom'], '')],
    2: [N('A diagram has three peaks. How many intermediates are there?', 2, '', 'The dips between the peaks: <b>2</b>. Reactants and products do not count.', .1),
        M('What is at the top of a peak?', 'A transition state', ['An intermediate', 'A product', 'A catalyst'], 'It cannot be isolated. An intermediate, in a dip, can sometimes be.')],
    3: [M('Three steps climb 40, 65 and 30 kJ mol⁻¹. Which limits the rate?', 'The second', ['The first', 'The third', 'All equally'], 'Biggest climb, slowest step.'),
        M('Which step here limits the rate?', '2 → 4 (over peak 3)', ['R → 2 (over peak 1)', '4 → P (over peak 5)', 'They are equal'], 'Climbs: R to 1 is 50, 2 to 3 is 70, 4 to 5 is 35. Measure from the dip before, not from R.', CO)],
    4: [M('Products sit below reactants. The reaction', 'The reaction releases energy overall', ['The reaction takes in energy overall', 'The reaction is fast', 'The reaction has no activation energy'], 'How fast depends on the peaks, not on the products.')],
    'full': {'intro': CO, 'qs': [
        N('(a) How many intermediates?', 2, '', 'Points 2 and 4: <b>2</b>', .1), N('(b) How many transition states?', 3, '', 'Points 1, 3 and 5: <b>3</b>', .1),
        N('(c) What is the activation energy of the limiting step?', 70, 'kJ mol⁻¹', '90 − 20 = <b>70</b>'),
        N('(d) What is the overall energy change?', -30, 'kJ mol⁻¹', '−30 − 0 = <b>−30</b>'),
        M('(e) Which single step takes in energy overall?', 'R → 2', ['2 → 4', '4 → P', 'None'], 'It ends at 20, above R at 0. The other two end lower than they start.')]},
}

# ---------------------------------------------------------------- genetics, Section B
T3 = '<p>One parent has both versions of three genes: A and a, B and b, C and c. The other has only the recessive versions, a b c. These are their 1,000 offspring:</p>' + table(['Phenotype', 'Number'], [['A B C', 370], ['a b c', 380], ['A b c', 90], ['a B C', 80], ['A B c', 35], ['a b C', 33], ['A b C', 7], ['a B c', 5]])
T4 = '<p>One parent has both versions of three genes: D and d, E and e, F and f. The other has only the recessive versions, d e f. These are their 1,000 offspring:</p>' + table(['Phenotype', 'Number'], [['D E F', 400], ['d e f', 390], ['d E f', 62], ['D e F', 58], ['D E f', 38], ['d e F', 42], ['d E F', 4], ['D e f', 6]])
C['b-gen-cross'] = {
    1: [M('Pure tall × pure dwarf gives all tall F1. Which allele is dominant?', 'Tall', ['Dwarf', 'Neither', 'It needs the F2'], 'Every F1 is a heterozygote, so what it shows is dominant.'),
        M('Pure red-eyed × pure purple-eyed flies give all red F1. Genotype of the F1?', 'pr⁺ pr', ['pr⁺ pr⁺', 'pr pr', 'Half pr⁺ pr⁺, half pr pr'], 'One allele from each pure parent.')],
    2: [N('Tall is dominant. Of 480 F2 plants, how many should be dwarf?', 120, '', '¼ × 480 = <b>120</b>', .5),
        N('Of 640 F2 plants, how many should show the dominant trait?', 480, '', '¾ × 640 = <b>480</b>', .5)],
    3: [N('Independent genes. Probability an F2 plant is dominant for both?', 9 / 16, '', '¾ × ¾ = <b>9/16</b>', .004),
        N('Of 320 F2 plants, how many should be dominant for gene 1 and recessive for gene 2?', 60, '', '¾ × ¼ = 3/16. 3/16 × 320 = <b>60</b>', .5),
        N('Probability an F2 plant is recessive for both?', 1 / 16, '', '¼ × ¼ = <b>1/16</b>', .002)],
    4: [M('A testcross gives 420, 410, 90, 90. The genes are', 'The genes are linked, on the same chromosome', ['The genes are on different chromosomes', 'They are the same gene', 'Both genes are on the X'], 'Unlinked genes would give about 250 of each.'),
        M('An F2 of 1,000 comes out 562 : 188 : 187 : 63. The genes are', 'The genes are inherited independently', ['The genes are completely linked', 'The genes are linked, 37 cM apart', 'The genes are linked, 6 cM apart'], 'That is 9 : 3 : 3 : 1 exactly.')],
    5: [N('800 testcross offspring, 52 and 48 are recombinant. Distance in cM?', 12.5, 'cM', '100 ÷ 800 × 100 = <b>12.5 cM</b>', .1),
        N('Classes: 455, 461, 39, 45. Distance in cM?', 8.4, 'cM', 'Total 1,000. Small classes 39 + 45 = 84. <b>8.4 cM</b>', .1)],
    6: [M('Which are the double crossovers?', 'A b C and a B c', ['A B C and a b c', 'A b c and a B C', 'A B c and a b C'], 'Smallest two classes: 7 and 5.', T3),
        M('Which are the parental types?', 'D E F and d e f', ['d E f and D e F', 'd E F and D e f', 'D E f and d e F'], 'Biggest two classes.', T4)],
    7: [M('Which gene is in the middle?', 'b', ['a', 'c', 'It cannot be told'], 'Parental A B C against double crossover A b C: only b has swapped.', T3),
        M('Which gene is in the middle?', 'd', ['e', 'f', 'It cannot be told'], 'Parental D E F against double crossover d E F: only d has swapped. The order written in the table means nothing.', T4)],
    8: [N('Distance between a and b in cM?', 18.2, 'cM', 'Singles between a and b: A b c and a B C, 90 + 80. Plus doubles 7 + 5. 182 ÷ 1,000 × 100 = <b>18.2 cM</b>', .1, T3),
        N('Distance between b and c in cM?', 8.0, 'cM', 'Singles A B c and a b C, 35 + 33. Plus 12. 80 ÷ 1,000 × 100 = <b>8.0 cM</b>', .1, T3),
        N('Order is e – d – f. Distance between e and d in cM?', 13, 'cM', 'Singles d E f and D e F, 62 + 58. Plus doubles 4 + 6. 130 ÷ 1,000 × 100 = <b>13 cM</b>', .1, T4)],
    'full': {'intro': 'Pure grey-bodied, long-winged flies are crossed with pure black-bodied, short-winged flies. All F1 are grey and long.', 'qs': [
        M('(a) Which alleles are dominant?', 'Grey and long', ['Black and short', 'Grey and short', 'Black and long'], 'The F1 shows them.'),
        N('(b) F1 × F1. Probability an F2 fly is grey?', .75, '', '<b>¾</b>', .004),
        N('(c) Assuming independent assortment, probability of grey and short?', 3 / 16, '', '¾ × ¼ = <b>3/16</b>', .003),
        M('(d) F1 females are testcrossed to black, short males. Offspring: 412 grey long, 408 black short, 88 grey short, 92 black long. What does this show?', 'The genes are linked, on the same chromosome', ['They are on different chromosomes', 'Grey is not dominant after all', 'The genes are more than 50 cM apart'], 'Far more parental types than the 250 each expected.'),
        N('(e) Distance between the genes in cM?', 18, 'cM', '(88 + 92) ÷ 1,000 × 100 = <b>18 cM</b>', .1),
        N('(f) Now use the three-gene table. Distance between d and f in cM?', 9, 'cM', 'd is in the middle. Singles D E f and d e F, 38 + 42. Plus doubles 10. 90 ÷ 1,000 × 100 = <b>9 cM</b>', .1, T4)]},
}

OP = table(['Strain', 'No lactose', 'Lactose'], [['Normal', 5, 100], ['1', 100, 100], ['2', 0, 0], ['3', 5, 5]]) + '<p>β-galactosidase made by E. coli with and without lactose. Strains 1 to 3 are mutants. There is no glucose.</p>'
TRP = table(['Strain', 'No tryptophan', 'Tryptophan'], [['Normal', 100, 5], ['4', 100, 100]]) + '<p>Activity of a tryptophan-making enzyme.</p>'
ARA = table(['Strain', 'No arabinose', 'Arabinose'], [['Normal', 2, 100], ['5', 2, 2]]) + '<p>Activity of an arabinose-breaking enzyme. Strain 5 has no AraC protein, and shows a low basal level.</p>'
C['b-gen-operon'] = {
    1: [M('What does the normal strain show?', 'Lactose switches the operon on', ['Lactose switches it off', 'It is always on', 'It is always off'], '5 goes to 100. The 5 is leaky basal expression.', OP)],
    2: [M('Which mutation could explain strain 1?', 'A repressor that cannot bind the operator', ['A repressor that cannot bind lactose', 'A promoter that cannot bind RNA polymerase', 'A broken lacZ gene'], 'With nothing on the operator, RNA polymerase is never blocked.', OP),
        S('Give two possible explanations for strain 1, one very short sentence each.', '1. The repressor (lacI) is mutated and cannot bind the operator.<br>2. The operator is mutated (Oᶜ) and cannot be bound by the repressor.', OP)],
    3: [M('Which mutation could explain strain 2?', 'A promoter that cannot bind RNA polymerase', ['A repressor that cannot bind the operator', 'A mutated operator (Oᶜ)', 'A repressor that cannot bind lactose'], 'Not even the basal 5 is made.', OP),
        S('Give two possible explanations for strain 2.', '1. The promoter is mutated, so RNA polymerase cannot bind and there is no transcription.<br>2. lacZ itself is mutated, so no working β-galactosidase is made.', OP)],
    4: [M('Which mutation could explain strain 3?', 'A repressor that cannot bind lactose', ['A repressor that cannot bind the operator', 'A deleted operator', 'A broken lacZ gene'], 'The repressor (Iˢ) never lets go. Basal expression is still there, so the gene works.', OP)],
    5: [M('Cells have glucose and lactose. Which is used first?', 'Glucose', ['Lactose', 'Both together', 'Neither'], 'lac stays low while glucose is there.'),
        M('What switches lac on when the glucose runs out?', 'cAMP rises, and CAP with cAMP binds and helps RNA polymerase', ['cAMP falls, and CAP lets go', 'The repressor binds glucose', 'Lactose binds CAP'], 'Lactose must also be there to take the repressor off.'),
        M('Growth stops for a few minutes between the two sugars. Why?', 'The cells are making the enzymes to use lactose', ['The cells are dying', 'The lactose has run out', 'The DNA is replicating'], 'Transcribing and translating the lac genes takes time.')],
    6: [M('What does tryptophan do to the trp operon?', 'Tryptophan binds the repressor, which then sits on the operator, so the genes go off', ['Tryptophan binds the repressor, which then lets go, so the genes go on', 'Tryptophan binds RNA polymerase, so the genes go on', 'Nothing changes'], 'The cell stops making what it already has.', TRP),
        M('What could explain strain 4?', 'The repressor cannot bind the operator', ['The promoter is broken', 'The enzyme gene is deleted', 'The repressor binds without tryptophan'], 'Always on, so the block is never applied.', TRP)],
    7: [M('What does AraC do when arabinose is present?', 'Activates transcription', ['Represses transcription', 'Breaks down arabinose', 'Nothing'], 'One protein, both jobs.', ARA),
        M('Why can strain 5 not be switched on?', 'There is no AraC to activate transcription', ['The repressor is stuck on', 'Arabinose cannot be made', 'Glucose is present'], 'Losing an activator gives always low. Losing a repressor gives always high.', ARA)],
    'full': {'intro': OP, 'qs': [
        S('(a) Strain 1: two possible explanations, very short sentences.', 'The repressor cannot bind the operator. / The operator is mutated so the repressor cannot bind it.'),
        S('(b) Strain 2: two possible explanations.', 'The promoter cannot bind RNA polymerase. / lacZ is mutated so the enzyme does not work.'),
        S('(c) Strain 3: one possible explanation.', 'The repressor cannot bind lactose, so it never leaves the operator.'),
        M('(d) Normal cells get lactose plus one other sugar. Activity stays near 5 for 30 minutes, then climbs to 100. What is the other sugar?', 'Glucose', ['Arabinose', 'Galactose', 'More lactose'], 'It keeps lac off until it is used up.'),
        S('(e) What happens at 30 minutes?', 'The glucose runs out, so cAMP rises and CAP–cAMP activates transcription of the lac operon.')]},
}

C['b-gen-transform'] = {
    1: [N('50 ng of plasmid goes into cells, final volume 1 mL. You plate 100 µL. How much DNA is on the plate, in ng?', 5, 'ng', '100 µL is 1/10 of 1 mL. 50 × 1/10 = <b>5 ng</b>'),
        N('20 ng in 1 mL, diluted 1 in 10, then 100 µL plated. DNA on the plate in ng?', .2, 'ng', '20 × 1/10 × 1/10 = <b>0.2 ng</b>'),
        N('Convert 5 ng to µg.', .005, 'µg', '÷ 1,000 = <b>0.005 µg</b>')],
    2: [N('150 colonies from 0.005 µg of DNA. Efficiency in colonies per µg?', 30000, 'per µg', '150 ÷ 0.005 = <b>30,000</b> (3.0 × 10⁴)'),
        N('84 colonies from 0.2 ng of DNA. Efficiency in colonies per µg?', 420000, 'per µg', '0.2 ng = 0.0002 µg. 84 ÷ 0.0002 = <b>4.2 × 10⁵</b>')],
    3: [N('4 × 10³ transformed cells per mL out of 2 × 10⁸ cells per mL. Frequency?', 2e-5, '', '4 × 10³ ÷ 2 × 10⁸ = <b>2 × 10⁻⁵</b>')],
    4: [N('64 colonies on the 10⁻⁵ plate, 0.1 mL plated. Cells per mL in the original?', 6.4e7, 'per mL', '64 × 10⁵ ÷ 0.1 = <b>6.4 × 10⁷</b>'),
        N('38 colonies on the 10⁻⁶ plate, 0.1 mL plated. Cells per mL in the original?', 3.8e8, 'per mL', '38 × 10⁶ × 10 = <b>3.8 × 10⁸</b>')],
    'full': {'intro': '10 ng of plasmid is added to competent cells. The final volume is 1 mL. It is diluted 1 in 10 and 0.1 mL is spread on ampicillin: 120 colonies. A 10⁻⁶ dilution on plain agar, 0.1 mL spread, gives 40 colonies.', 'qs': [
        N('(a) How much DNA is on the ampicillin plate, in ng?', .1, 'ng', '10 × 1/10 × 1/10 = <b>0.1 ng</b>'),
        N('(b) Transformation efficiency, colonies per µg?', 1.2e6, 'per µg', '0.1 ng = 10⁻⁴ µg. 120 ÷ 10⁻⁴ = <b>1.2 × 10⁶</b>'),
        N('(c) Transformed cells per mL in the undiluted mix?', 12000, 'per mL', '120 × 10 ÷ 0.1 = <b>1.2 × 10⁴</b>'),
        N('(d) Total cells per mL?', 4e8, 'per mL', '40 × 10⁶ ÷ 0.1 = <b>4 × 10⁸</b>'),
        N('(e) Frequency of transformation?', 3e-5, '', '1.2 × 10⁴ ÷ 4 × 10⁸ = <b>3 × 10⁻⁵</b>')]},
}


def rc(s):
    return s[::-1].translate(str.maketrans('ACGT', 'TGCA'))


def tm(s):
    gc = s.count('G') + s.count('C')
    at = len(s) - gc
    v = 2 * at + 4 * gc
    return N(f'Tm of 5′-{s}-3′?', v, '°C', f'{gc} G or C, {at} A or T. 4 × {gc} + 2 × {at} = <b>{v} °C</b>', .5)


L1, R1 = 'ATGCGTAC', 'TTCAGGCA'
L2, R2 = 'GGATCTTGCA', 'CCGTAAGTCA'
C['b-gen-pcr'] = {
    1: [N('5 copies of a template, 10 cycles. How many copies?', 5120, '', '5 × 2¹⁰ = 5 × 1,024 = <b>5,120</b>', 1),
        N('What fold amplification do 25 perfect cycles give?', 2**25, '-fold', f'2²⁵ = 33,554,432 = <b>{sci(2**25)}</b>'),
        N('How many cycles give at least 1,000-fold amplification?', 10, 'cycles', '2⁹ = 512, 2¹⁰ = 1,024: <b>10</b>', .1)],
    2: [M(f'Top strand: 5′-{L1}........{R1}-3′. What is the reverse primer, 5′ to 3′?', rc(R1), [R1, rc(R1)[::-1], rc(L1)], f'Take the last bases, {R1}. Complement and reverse: <b>{rc(R1)}</b>'),
        M(f'Top strand: 5′-{L1}........{R1}-3′. What is the forward primer, 5′ to 3′?', L1, [rc(L1), L1[::-1], R1], 'It is the same as the start of the top strand, because it binds the bottom one.')],
    3: [tm('ATGCGTACCTGA'), tm('GGCATTCGACCTTAGC')],
    'full': {'intro': f'You want to amplify everything between and including the ends of this top strand: 5′-{L2}........{R2}-3′.', 'qs': [
        M('(a) Which primer pair works? All are written 5′ to 3′.', f'{L2} and {rc(R2)}', [f'{L2} and {R2}', f'{rc(L2)} and {rc(R2)}', f'{rc(L2)} and {R2}'], 'Forward = the start of the top strand. Reverse = reverse complement of its end. Then their 3′ ends point at each other.'),
        dict(tm(L2), q='(b) Tm of the forward primer?'), dict(tm(rc(R2)), q='(c) Tm of the reverse primer?'),
        N('(d) You start with 200 copies and run 20 cycles. How many copies?', 200 * 2**20, '', f'200 × 2²⁰ = 200 × 1,048,576 = <b>{sci(200*2**20)}</b>')]},
}

# ---------------------------------------------------------------- Biomedicine, Section B
BG = '<p><b>Made-up study.</b> Hypothesis: a surface protein called TMX marks stem cells in the human colon.</p>'
FA = BG + '<p><b>Figure A.</b> Colon cells were sorted into TMX-high and TMX-low by FACS. mRNA was measured by qRT-PCR.</p>' + table(['Gene', 'TMX-low', 'TMX-high'], [['LGR5 (stem cell)', 1, 12], ['KRT20 (differentiated)', 1, 0.1]])
FB = BG + '<p><b>Figure B.</b> Colon sections were stained with an antibody to TMX. Signal was at the bottom of the crypts and absent from the surface. A control antibody gave no signal.</p>'
FC = BG + '<p><b>Figure C.</b> Sorted cells were grown in 3D culture. Organoids formed per 1,000 cells:</p>' + table(['TMX-negative', 'TMX-low', 'TMX-high'], [[1, 6, 58]])
C['b-bio-four'] = {
    1: [M('Best aim for Figure A?', 'To find out whether TMX-high cells express stem cell genes', ['To show that TMX is a stem cell marker', 'To use qRT-PCR on colon cells', 'TMX-high cells had 12 times more LGR5'], 'An aim is a question. The others are the conclusion, the method and the result.', FA),
        S('Write the aim of Figure B in one line.', 'To find out where in the colon lining TMX protein is found, and whether that is where stem cells sit.', FB)],
    2: [S('Write the approach for Figure C.', 'Colon cells were sorted by FACS into TMX-negative, low and high groups, equal numbers were grown in 3D culture, and the organoids formed by each group were counted. TMX-negative cells are the comparison.', FC),
        M('What is the control antibody in Figure B for?', 'To show the signal comes from TMX, not from antibody sticking non-specifically', ['To stain the nuclei', 'To make the TMX signal brighter', 'To show where LGR5 is'], '', FB)],
    3: [M('Best result statement for Figure A?', 'LGR5 mRNA was 12-fold higher and KRT20 10-fold lower in TMX-high cells', ['TMX-high cells are stem cells', 'LGR5 changed in TMX-high cells', 'qRT-PCR was done on both groups'], 'Direction and size, no interpretation.', FA),
        S('Describe the result of Figure C.', 'TMX-high cells formed 58 organoids per 1,000 cells, against 6 for TMX-low and 1 for TMX-negative: about 10 times more than low and nearly 60 times more than negative.', FC)],
    4: [M('Best conclusion for Figure C?', 'TMX-high cells are enriched for cells with stem cell activity', ['TMX makes cells into stem cells', 'Every TMX-high cell is a stem cell', 'TMX-high cells formed 58 organoids'], 'Only 58 of 1,000 made one, and nothing here shows TMX causes it.', FC),
        S('Write the conclusion of Figure B in one line.', 'TMX protein is found at the crypt base, where intestinal stem cells sit, which fits it being a stem cell marker.', FB)],
    5: [M('Figure A shows more LGR5. More what?', 'LGR5 mRNA', ['LGR5 protein', 'LGR5 gene copies', 'LGR5 mutations'], 'RT-PCR starts from RNA. Protein would need a western, staining or FACS.', FA)],
    6: [M('Where in the gut are the stem cells?', 'At the base of the crypts', ['At the tips of the villi', 'In the muscle layer', 'In the gut contents'], 'New cells move up from there and are shed at the top.')],
    7: [M('On a FACS plot, what is one dot?', 'One cell', ['One antibody', 'One protein', 'One tissue sample'], ''),
        M('With the control antibody 0.5 % of cells fall in the positive gate. With the TMX antibody it is 6 %. Real TMX-positive cells are about', '5.5 %', ['6.5 %', '12 %', '0.5 %'], 'Take off the background.')],
    8: [M('Why does an organoid assay test for stem cells?', 'Only a cell that self-renews and differentiates can build an organoid', ['Any cell will grow into an organoid', 'Organoids contain only stem cells', 'It measures mRNA'], 'It tests both hallmarks at once.')],
    'full': {'intro': 'Four parts for each figure: aim, approach, result, conclusion. Write them out, then compare.', 'qs': [
        S('Figure A.', '<b>Aim:</b> to find out whether TMX-high cells express stem cell genes.<br><b>Approach:</b> cells sorted by FACS on TMX, mRNA for a stem cell marker and a differentiation marker compared by qRT-PCR, TMX-low as reference.<br><b>Result:</b> LGR5 12-fold higher, KRT20 10-fold lower in TMX-high.<br><b>Conclusion:</b> TMX-high cells have a stem-like expression pattern.', FA),
        S('Figure B.', '<b>Aim:</b> to find out where TMX protein is in the colon.<br><b>Approach:</b> immunostaining of tissue sections with a TMX antibody, against a control antibody.<br><b>Result:</b> signal at the crypt base only, none at the surface, none with the control.<br><b>Conclusion:</b> TMX is where stem cells are found.', FB),
        S('Figure C.', '<b>Aim:</b> to find out whether TMX-high cells behave as stem cells.<br><b>Approach:</b> equal numbers of FACS-sorted cells grown in 3D culture, organoids counted.<br><b>Result:</b> 58 per 1,000 from TMX-high, 6 from low, 1 from negative.<br><b>Conclusion:</b> stem cell activity is concentrated in the TMX-high cells.', FC)]},
}
ALL = BG + '<p>A: TMX-high cells have 12-fold more LGR5 mRNA and less KRT20. B: TMX protein is only at the crypt base. C: TMX-high cells form 58 organoids per 1,000, TMX-negative cells 1.</p>'
C['b-bio-overall'] = {
    1: [S('Do A, B and C support the hypothesis?', 'Yes. A: TMX-high cells express a known stem cell gene and little of a differentiation gene. B: the protein is where stem cells sit. C: TMX-high cells do what stem cells do, forming organoids. Expression, position and function all agree, so TMX is a good candidate marker of colon stem cells.', ALL)],
    2: [M('Which is a fair criticism?', 'TMX-high cells are not all stem cells: only 58 in 1,000 formed organoids', ['qRT-PCR cannot measure mRNA', 'FACS cannot sort living cells', 'Organoids do not come from stem cells'], 'The other three are simply false.', ALL),
        S('Give three criticisms of the study.', 'Any three: a marker is a correlation, it does not show what TMX does. mRNA in A is not protein. Organoids in a dish are not a living gut, and no transplant or lineage tracing was done. Number of patients not given. Only one stem cell gene tested.', ALL)],
    3: [M('You want to test whether TMX is needed for stem cell activity. Best experiment?', 'Knock TMX out in organoids and count how many form', ['Stain more sections for TMX', 'Measure TMX mRNA again', 'Sort more TMX-high cells'], 'Only taking it away tests whether it is needed.', ALL),
        S('Design an experiment to find out whether TMX marks stem cells in colorectal cancer.', '<b>Question:</b> are TMX-high tumour cells the ones that can regrow a tumour?<br><b>Samples:</b> tumour and matched normal tissue from several patients.<br><b>Method:</b> separate the cells, sort by FACS into TMX-high and TMX-negative, grow equal numbers as organoids and transplant equal numbers into immunodeficient mice.<br><b>Measure:</b> organoids formed, tumours formed, and whether they can be passed on again.<br><b>Controls:</b> control antibody, unsorted cells, normal tissue.<br><b>Meaning:</b> if only TMX-high cells regrow tumours, it marks cancer stem cells. If both do, it does not.', ALL)],
    'full': {'intro': ALL, 'qs': [
        S('(a) Overall conclusion. Do the data support the hypothesis?', 'Name each figure, say what it adds, then one verdict: gene expression (A), position (B) and function (C) all support TMX as a marker, with function the strongest evidence.'),
        S('(b) Give two weaknesses and how you would fix each.', 'For example: organoids are not a living gut, so transplant sorted cells into mice. Correlation only, so knock TMX out and see whether organoid formation falls.')]},
}

# ---------------------------------------------------------------- Section A
C['chem-reactions'] = [
    M('Balance: Al + Fe₂O₃ → Al₂O₃ + Fe. The coefficients in order are', '2, 1, 1, 2', ['1, 1, 1, 1', '2, 1, 1, 3', '4, 2, 1, 2'], 'Al 2 = 2, Fe 2 = 2, O 3 = 3.'),
    N('KOH neutralises H₂SO₄. How many KOH per H₂SO₄?', 2, '', '2KOH + H₂SO₄ → K₂SO₄ + 2H₂O', .1),
    M('Which statement about nucleophiles is false?', 'They accept a pair of electrons', ['They have a lone pair or negative charge', 'They attack δ+ atoms', 'They donate a pair of electrons'], 'Electrophiles accept.'),
    M('Ethyl acetate + water → ethanoic acid + ethanol is', 'hydrolysis', ['condensation', 'reduction', 'addition'], 'Water breaks the ester. The reverse is condensation (esterification).')]
C['chem-acids'] = [
    M('Which is not a conjugate acid-base pair?', 'H₃O⁺ and OH⁻', ['NH₄⁺ and NH₃', 'H₂CO₃ and HCO₃⁻', 'H₂O and OH⁻'], 'A pair differs by one H⁺. These differ by two.'),
    N('[H₃O⁺] = 2.5 × 10⁻⁴ M. What is the pH?', -log(2.5e-4), '', f'−log(2.5 × 10⁻⁴) = <b>{-log(2.5e-4):.2f}</b>', .02),
    M('A carboxylic acid drug has pKa 4.5. In the stomach at pH 2 it is mostly', 'neutral (COOH)', ['negative (COO⁻)', 'positive', 'half and half'], 'pH below pKa: protonated. A protonated acid is neutral.'),
    M('An amine drug has pKa 8.5 for its conjugate acid. At pH 2 it is mostly', 'positive (NH⁺)', ['neutral', 'negative', 'half and half'], 'pH below pKa: protonated. A protonated amine is charged.')]
C['chem-structure'] = [
    M('Which cannot hydrogen bond with another molecule of itself?', 'CH₃F', ['H₂O', 'NH₃', 'CH₃OH'], 'It has an F, but every H is on carbon, so nothing to donate.'),
    M('A C=C double bond is', 'one σ and one π bond', ['two σ bonds', 'two π bonds', 'one ionic and one covalent bond'], ''),
    M('An sp² orbital forms by mixing', 'one s and two p orbitals', ['one s and three p orbitals', 'two s and one p orbital', 'two s orbitals'], 'On the same atom. Three sp² orbitals at 120°, one p left over for the π bond.')]
C['chem-physical'] = [
    M('For an endergonic change', 'ΔG is positive and it needs energy put in', ['ΔG is negative and it is spontaneous', 'ΔH must be positive', 'ΔS must be positive'], 'ΔG depends on both ΔH and ΔS.'),
    M('A protein folds with ΔH = −200 kJ mol⁻¹ and ΔS = −600 J mol⁻¹ K⁻¹. At 27 °C is folding spontaneous?', 'Yes, ΔG = −20 kJ mol⁻¹', ['No, ΔG = +20 kJ mol⁻¹', 'Yes, ΔG = −380 kJ mol⁻¹', 'No, because ΔS is negative'], '−200 − 300 × (−0.6) = −200 + 180 = −20.'),
    N('Above what temperature in °C would that protein unfold (ΔG = 0)?', 200 / .6 - 273, '°C', 'T = ΔH ÷ ΔS = 200 ÷ 0.600 = 333 K = <b>60 °C</b>', .6)]
C['chem-atomic'] = [
    M('What is the valency of magnesium?', '2', ['1', '3', '6'], 'Group 2: it loses two electrons.'),
    M('Which element has outer configuration 3s² 3p⁴?', 'Sulfur', ['Oxygen', 'Phosphorus', 'Chlorine'], 'Six outer electrons in shell 3. Oxygen is 2s² 2p⁴.'),
    M('What is the usual valency of nitrogen in NH₃?', '3', ['1', '2', '5'], 'It needs three more electrons for an octet.')]
C['chem-spec1'] = [
    N('ε of NADH at 340 nm is 6,220 M⁻¹ cm⁻¹. What absorbance does 50 µM give in 1 cm?', .311, '', '6,220 × 50 × 10⁻⁶ = <b>0.31</b>', .006),
    M('Compared with 600 nm light, 300 nm light has', 'higher frequency and higher energy', ['higher frequency and lower energy', 'lower frequency and higher energy', 'lower frequency and lower energy'], 'E = hc ÷ λ: half the wavelength, twice the energy.'),
    M('Which has the longest wavelength?', 'Red light', ['Violet light', 'Green light', 'UV'], '')]
C['chem-bonding'] = [
    M('Which compound is ionic?', 'KCl', ['CO₂', 'CH₄', 'HCl'], 'Metal with non-metal, big electronegativity gap.'),
    M('Which is least electronegative?', 'Na', ['C', 'N', 'F'], 'Electronegativity rises across a period and falls down a group.'),
    M('Which pair would not form a covalent bond?', 'Ca and F', ['C and H', 'N and O', 'Cl and Cl'], 'Electrons transfer rather than share.')]
C['chem-buffers'] = [
    N('You need a 0.4 M acetate buffer at pH 4.76 (pKa 4.76). What concentration of acetate ion does it have?', .2, 'M', 'pH = pKa, so half and half: <b>0.2 M</b> of each.'),
    M('Which acid makes the best buffer at pH 7.4?', 'pKa 7.2', ['pKa 4.8', 'pKa 9.3', 'pKa 2.1'], 'Buffers work within about 1 unit of the pKa.'),
    M('You mix equal concentrations of acid and salt to make a pH 5.06 buffer from pKa 4.76. The volume of salt to acid is', '2 : 1', ['1 : 2', '1 : 1', '3 : 1'], '5.06 − 4.76 = 0.30, and 10^0.30 = 2.')]
C['chem-redox'] = [
    M('Which is the strongest reductant?', 'NADH', ['succinate', 'lactate', 'H₂O'], 'Most negative E°′, reduced side of the arrow.', E),
    M('Which is the strongest oxidant?', 'O₂', ['NAD⁺', 'fumarate', 'pyruvate'], 'Most positive E°′, oxidised side.', E),
    M('Which is the weakest reductant?', 'H₂O', ['NADH', 'malate', 'succinate'], 'It is the reduced form of the strongest oxidant.', E)]
C['chem-dilution'] = [
    N('What volume of 5 M NaCl makes 500 mL of 150 mM? Answer in mL.', 15, 'mL', '150 × 500 ÷ 5,000 = <b>15 mL</b>'),
    N('What volume of 10 µM stock makes 2 mL of 50 nM? Answer in µL.', 10, 'µL', '50 nM × 2,000 µL ÷ 10,000 nM = <b>10 µL</b>'),
    N('2 mL of 0.6 M is made up to 30 mL. New concentration in mM?', 40, 'mM', '600 × 2 ÷ 30 = <b>40 mM</b>')]
C['chem-equilibria'] = [
    M('Heating shifts an equilibrium towards products. The forward reaction is', 'endothermic', ['exothermic', 'exergonic', 'at equilibrium'], 'Heat acts like a reactant. ΔH is positive.'),
    M('N₂ + 3H₂ ⇌ 2NH₃, ΔH negative. Which gives more NH₃?', 'Lower temperature', ['Higher temperature', 'A catalyst', 'Removing H₂'], 'Exothermic forward. A catalyst only gets there faster.')]

C['gen-l5'] = [
    M('What peptide does 5′-GCAUGGCUUUUAAAGGCUGA-3′ code for?', 'Met-Ala-Phe-Lys-Gly', ['Ala-Trp-Leu-Leu-Lys', 'Ala-Met-Phe-Lys-Gly', 'Met-Ala-Phe-Lys-stop'], 'Find AUG first: AUG GCU UUU AAA GGC UGA. Met Ala Phe Lys Gly, stop.'),
    M('The anticodon that pairs with the start codon, 5′ to 3′?', 'CAU', ['UAC', 'AUG', 'GUA'], 'Antiparallel to 5′-AUG-3′. Written 3′ to 5′ it is UAC.'),
    M('Which stop codon sometimes codes for selenocysteine?', 'UGA', ['UAA', 'UAG', 'AUG'], ''),
    M('Two bases are inserted early in a coding sequence. The result is', 'a frameshift: every codon after it changes', ['two extra amino acids', 'one changed amino acid', 'no change'], 'Only multiples of three keep the frame.')]
C['gen-l12'] = [
    N('A pig has 2n = 38. How many chromosomes in a body cell of a trisomic pig?', 39, '', '38 + 1 = <b>39</b>', .1),
    N('Humans: 2n = 46. A body cell of a person with monosomy?', 45, '', '46 − 1 = <b>45</b>', .1),
    M('Main reason the human genome is so much bigger than E. coli\'s?', 'Far more non-coding DNA', ['Far more genes in proportion', 'Bigger bases', 'Human DNA is single-stranded'], 'About 700 times the DNA for only about 5 times the genes.'),
    M('A male tortoiseshell cat is usually', 'XXY', ['XY', 'XYY', 'X0'], 'Two X chromosomes to carry both colours, and a Y to be male.'),
    M('XXY is male in humans. In Drosophila it is', 'female', ['male', 'not viable', 'intersex'], 'Flies go by the number of X chromosomes, humans by the Y.')]
C['gen-l8'] = [
    N('A circular plasmid has three sites for an enzyme. How many fragments?', 3, '', 'Circular: n cuts, n pieces. Linear would be 4.', .1),
    N('How often on average does a 6 bp cutter cut? One site every how many bp?', 4096, 'bp', '4⁶ = <b>4,096</b>', 1),
    M('BamHI cuts G^GATCC. Which leaves a compatible end?', 'BglII, A^GATCT', ['EcoRI, G^AATTC', 'PstI, CTGCA^G', 'SmaI, CCC^GGG'], 'Both leave 5′-GATC overhangs.'),
    M('What does DNA ligase make?', 'Phosphodiester bonds', ['Hydrogen bonds', 'Peptide bonds', 'Glycosidic bonds'], ''),
    M('First step in screening a library by colony hybridisation?', 'Copy the colonies onto a membrane', ['Add the probe to the agar', 'Sequence every colony', 'Run a gel'], 'Then lyse, fix the DNA, probe, and go back to the matching colony on the plate.'),
    M('What is a BioBrick?', 'A DNA part with standard ends, so parts can be joined in any order', ['A bacterial cell wall protein', 'A type of ribosome', 'A sequencing machine'], '')]
C['gen-l2'] = [
    M('What is free at the 3′ end of a DNA strand?', 'A hydroxyl group', ['A phosphate group', 'A methyl group', 'An amino group'], 'The 5′ end has the phosphate.'),
    M('A pair is held by three hydrogen bonds and the left base is a purine. The right base is', 'cytosine', ['guanine', 'thymine', 'adenine'], 'Three bonds: G–C. Purine on the left is G.'),
    M('What sugar is in a DNA nucleotide?', '2′-deoxyribose', ['Ribose', 'Glucose', '3′-deoxyribose'], '')]
C['gen-l3'] = [
    M('Which is true of E. coli DNA replication?', 'DNA polymerase III makes most of the new DNA', ['DNA polymerase I unwinds the helix', 'Primase makes DNA primers', 'Ligase removes RNA primers'], 'Helicase unwinds, primase makes RNA, polymerase I removes the primers.'),
    M('What does ligase do in replication?', 'Seals the nicks between Okazaki fragments', ['Removes primers', 'Adds nucleotides', 'Relieves supercoiling'], ''),
    N('How many origins are on the E. coli chromosome?', 1, '', 'oriC. Eukaryotes have many.', .1),
    M('Which protein keeps the separated strands apart?', 'SSB', ['Helicase', 'Primase', 'Topoisomerase'], 'Single-strand binding protein.')]
C['gen-l24'] = [
    N('A carrier mother and an unaffected father. X-linked recessive. Probability that a given son is affected?', .5, '', 'He gets his only X from her: <b>½</b>', .004),
    M('A father has an X-linked dominant disorder, the mother does not. Who is affected?', 'All daughters, no sons', ['All sons, no daughters', 'Half of each', 'Everyone'], 'His X goes to every daughter and no son.'),
    M('Haemophilia A is', 'X-linked recessive', ['autosomal recessive', 'autosomal dominant', 'X-linked dominant'], ''),
    M('Cystic fibrosis is', 'autosomal recessive', ['X-linked recessive', 'autosomal dominant', 'mitochondrial'], 'Two faulty CFTR alleles.')]
C['gen-l18'] = [
    N('F2 of a dihybrid cross, 1,600 plants. How many recessive for both?', 100, '', '1/16 × 1,600 = <b>100</b>', .5),
    N('AaBb × AaBb. Probability of AaBb?', .25, '', '½ × ½ = <b>¼</b>', .003),
    N('AaBbCc × AaBbCc. Probability of AaBbCc?', .125, '', '½ × ½ × ½ = <b>1/8</b>', .002),
    N('AaBb × AaBb. Probability of aaBB?', 1 / 16, '', '¼ × ¼ = <b>1/16</b>', .002)]
C['gen-l16'] = [
    N('A diploid animal has 2n = 24. How many chromosomes per gamete?', 12, '', '', .1),
    N('And in each daughter cell after mitosis?', 24, '', 'Mitosis keeps the number: <b>24</b>', .1),
    N('Seven pairs of chromosomes. How many combinations from independent assortment alone?', 128, '', '2⁷ = <b>128</b>', .5),
    M('Correct order in meiosis?', 'Crossing over, homologues separate, sister chromatids separate', ['Homologues separate, crossing over, sister chromatids separate', 'Sister chromatids separate, homologues separate, crossing over', 'Crossing over, sister chromatids separate, homologues separate'], 'Prophase I, anaphase I, anaphase II.')]
C['gen-l10'] = [
    M('Order of one PCR cycle?', 'Denature 95 °C, anneal about 55 °C, extend 72 °C', ['Anneal, denature, extend', 'Extend 95 °C, denature 72 °C, anneal 55 °C', 'Denature 55 °C, anneal 72 °C, extend 95 °C'], ''),
    M('Which is not needed for PCR?', 'DNA ligase', ['dNTPs', 'Primers', 'Mg²⁺'], 'Also needed: template and a heat-stable polymerase.'),
    N('One molecule, 8 cycles. Maximum number of copies?', 256, '', '2⁸ = <b>256</b>', .5),
    M('Which enzyme copies RNA into DNA?', 'Reverse transcriptase', ['RNA polymerase', 'Taq polymerase', 'Primase'], '')]
C['gen-l20'] = [
    M('The most recombination you can observe between two genes?', '50 %', ['100 %', '25 %', '75 %'], 'Beyond that they look unlinked.'),
    M('Two genes on different chromosomes are', 'unlinked', ['completely linked', 'partly linked', '100 cM apart'], ''),
    M('Two genes on the same chromosome always show under 50 % recombination.', 'False: far apart they reach 50 %', ['True', 'True only in flies', 'False: they reach 100 %'], 'Same chromosome does not guarantee they look linked.')]
C['gen-l1'] = [
    M('In Griffith\'s experiment, what did the harmless strain take up?', 'DNA from the heat-killed strain', ['Protein from the heat-killed strain', 'Living virulent cells', 'RNA from the mouse'], ''),
    M('Avery treated the extract with enzymes. Which stopped transformation?', 'DNase', ['Protease', 'RNase', 'Lipase'], 'So the transforming material is DNA.')]
C['gen-l6'] = [
    M('What is at the 5′ end of mature eukaryotic mRNA?', 'A 7-methylguanosine cap', ['A poly-A tail', 'The stop codon', 'A TATA box'], ''),
    M('What is at the 3′ end?', 'A poly-A tail', ['A cap', 'The start codon', 'An intron'], ''),
    M('What happens first?', 'Capping', ['Polyadenylation', 'Export to the cytoplasm', 'Translation'], 'The cap goes on while transcription is still running.')]
C['gen-l17'] = [
    N('60 white F2 plants appear, white is recessive. About how many F2 are heterozygous?', 120, '', 'White is ¼, heterozygotes are ½, so twice as many: <b>120</b>', .5),
    M('Pure tall (dominant) × dwarf. What proportion of the F1 is dwarf?', '0', ['¼', '½', '¾'], 'All are Tt.'),
    N('Rr × Rr, round is dominant. Of 200 seeds, how many round?', 150, '', '¾ × 200 = <b>150</b>', .5)]
C['gen-l15'] = [
    M('Two neighbouring thymines are joined covalently. The cause is', 'UV light', ['polymerase slipping', 'X-rays only', 'a missing repair enzyme'], 'A pyrimidine dimer.'),
    M('Polymerase slips forward on the template. The new strand has', 'a deletion', ['an insertion', 'a dimer', 'a substitution'], 'It skips template bases. Slipping back would give an insertion.')]
C['gen-l11'] = [
    M('Which method reads a pulse of light as each nucleotide is added?', 'Pyrosequencing', ['Sanger sequencing', 'Restriction mapping', 'Southern blotting'], 'Pyrophosphate released → ATP → luciferase → light.'),
    M('What stops the chain in Sanger sequencing?', 'A dideoxynucleotide', ['A primer', 'Ligase', 'A stop codon'], 'No 3′ OH, so nothing can be added.')]
C['gen-l25'] = [
    M('How does CRISPR find its target?', 'The guide RNA base pairs with the DNA', ['Cas9 recognises the gene\'s protein', 'An antibody leads it there', 'It cuts at random'], 'Next to a PAM sequence.'),
    M('What does Cas9 do?', 'Cuts both strands of the DNA', ['Copies the RNA', 'Joins the DNA', 'Unwinds the ribosome'], 'The cell then repairs the cut.')]

C['bio-stem'] = [
    M('The two hallmarks of stem cells?', 'Self-renewal and differentiation', ['Migration and invasion', 'Rapid division and small size', 'Differentiation and apoptosis'], ''),
    M('Which is totipotent?', 'The zygote', ['An embryonic stem cell', 'An iPSC', 'A bone marrow stem cell'], 'It can make the placenta too. ES cells and iPSCs are pluripotent.'),
    M('What is an iPSC?', 'An adult cell reprogrammed to be pluripotent', ['A stem cell from an embryo', 'A cancer stem cell', 'A stem cell from bone marrow'], 'Made by adding a few transcription factors.'),
    M('Which tissue renews fastest?', 'The lining of the intestine', ['Brain', 'Bone', 'Heart muscle'], 'Every few days.')]
C['bio-infect'] = [
    M('Which human disease has vaccination eradicated?', 'Smallpox', ['Polio', 'Measles', 'Tuberculosis'], 'Polio is close, but not gone.'),
    M('Which has no licensed vaccine?', 'HIV', ['Measles', 'Hepatitis B', 'Yellow fever'], ''),
    M('Which is non-communicable?', 'Type 2 diabetes', ['Tuberculosis', 'Influenza', 'Malaria'], '')]
C['bio-micro'] = [
    M('Which is least likely to shape a newborn\'s gut flora?', 'Eye colour', ['Vaginal or caesarean birth', 'Breast or formula milk', 'Antibiotics'], ''),
    M('Germ-free mice', 'have an underdeveloped immune system', ['get fatter on less food', 'have a normal gut flora', 'cannot be kept alive'], 'They are also leaner, and need more food to keep their weight.'),
    M('For which are faecal transplants an established treatment?', 'Recurrent C. difficile infection', ['Smallpox', 'Type 1 diabetes', 'Cystic fibrosis'], '')]
C['bio-amr'] = [
    M('Most natural antibiotics come from', 'soil bacteria, mainly Streptomyces', ['viruses', 'human cells', 'plants'], ''),
    M('Which is not a target of antibiotics used in patients?', 'Mitochondria', ['The cell wall', 'The bacterial ribosome', 'Folic acid synthesis'], 'Bacteria have none. Targets have to be unique to bacteria.')]
C['bio-cancer'] = [
    M('Which statement about cancer is false?', 'Most cancers are caused by one inherited mutation', ['Risk rises with age', 'Smoking causes mutations', 'Some viruses can cause cancer'], 'Most come from somatic mutations built up over time.'),
    M('Which statement about modern treatment is false?', 'One drug now works for every cancer', ['Immunotherapy uses the immune system', 'Some drugs target one mutation', 'Tumours can become resistant'], '')]
C['bio-ageing'] = [
    M('Which has not been shown to extend lifespan in model organisms?', 'Eating more calories', ['Calorie restriction', 'Lower insulin/IGF-1 signalling', 'Rapamycin'], ''),
    M('Why is C. elegans good for ageing research?', 'It lives about three weeks and its genes are easy to change', ['It never ages', 'It has a human-like brain', 'It is a mammal'], '')]
C['bio-obesity'] = [
    M('A BMI of 27 is', 'overweight', ['healthy', 'obese', 'underweight'], '25 to 30. Obese starts at 30.'),
    M('Which is not an effect of GLP-1?', 'It speeds up stomach emptying', ['It increases insulin release', 'It lowers appetite', 'It lowers glucagon'], 'It slows it down.')]
C['bio-lab7'] = [
    M('Best way to measure how much of one protein is in a solution?', 'ELISA', ['PCR', 'Light microscopy', 'Southern blot'], 'Read from a standard curve.'),
    M('You want to identify an unknown protein that binds yours. Best order?', 'Immunoprecipitate, run a gel, cut out the band, mass spectrometry', ['Mass spectrometry, gel, immunoprecipitate', 'PCR, gel, mass spectrometry', 'ELISA, PCR, gel'], ''),
    M('What does a western blot add to a gel?', 'An antibody shows which band is your protein', ['It shows the sequence', 'It measures mRNA', 'It shows where in the cell it is'], '')]
C['bio-lab3'] = [
    M('Order for immunofluorescence on a tissue section?', 'Fix, permeabilise and block, primary antibody, labelled secondary antibody, image', ['Primary antibody, fix, block, image, secondary', 'Labelled secondary, primary, fix, block, image', 'Block, image, fix, primary, secondary'], 'Wash after each antibody.'),
    M('Why use a labelled secondary antibody?', 'It binds the primary and amplifies the signal', ['It binds the DNA', 'It fixes the tissue', 'It blocks the primary'], '')]
C['bio-lab4'] = [
    M('Which does not describe flow cytometry?', 'It shows where in the cell a protein is', ['It measures one cell at a time', 'It uses fluorescent antibodies', 'It can count cell types in blood'], 'For position you need microscopy.'),
    M('What can FACS do that a plain flow cytometer cannot?', 'Separate the cells into tubes', ['Measure fluorescence', 'Measure cell size', 'Count cells'], ''),
    M('What does forward scatter tell you?', 'Cell size', ['Granularity', 'Protein level', 'DNA sequence'], 'Side scatter gives granularity.')]
C['bio-lab5'] = [
    M('Best way to compare expression of thousands of genes at once?', 'RNAseq', ['Western blot', 'ELISA', 'Ordinary PCR'], 'Or a microarray, for genes already known.'),
    M('What does in situ hybridisation show?', 'Which cells in a tissue have an mRNA', ['Protein size', 'Number of chromosomes', 'Enzyme activity'], '')]
C['bio-lab6'] = [
    M('Which does not get DNA into cells?', 'Western blotting', ['Electroporation', 'Lipofection', 'A viral vector'], ''),
    M('Getting genes in with a virus is called', 'transduction', ['transfection', 'transcription', 'translation'], 'Transfection is without a virus.')]
C['bio-pm'] = [
    M('Which is an issue facing genomic medicine?', 'Privacy of genetic data', ['Genomes cannot be sequenced', 'DNA differs between a person\'s organs', 'There is no reference genome'], 'Also cost, incidental findings and who gets access.'),
    M('What does genomic medicine do?', 'Uses a person\'s genome to guide diagnosis and treatment', ['Replaces every patient\'s genes', 'Treats everyone the same way', 'Only studies bacteria'], '')]

# ---------------------------------------------------------------- write it out
prep = json.load(open(D('prep.json'), encoding='utf-8'))
cards = {}
for e in prep['exams']:
    for t in e['sectionB']:
        cards[t['id']] = {'title': t['title'], 'exam': e['id'], 'method': t['method'], 'words': t['words'], 'try': t['try']}
    for t in e['topics']:
        cards[t['id']] = {'title': t['title'], 'exam': e['id'], 'method': None, 'points': t['points'], 'try': None}
if set(C) != set(cards):
    raise SystemExit(f'cards without drills {set(cards) - set(C)}, drills without cards {set(C) - set(cards)}')


left, whys = dict(STEMS), dict(WHYS)


def finish(q, qid):
    q = {k: v for k, v in q.items() if v not in (None, '')}
    q['id'] = qid
    q['q'] = left.pop(qid, q['q'])
    q['why'] = whys.pop(qid, q.get('why', ''))
    if not q['why']:
        del q['why']
    if q['t'] == 'mcq':
        o = [q.pop('right')] + q.pop('wrong')
        assert len(set(o)) == len(o), qid
        right = o[0]
        random.Random(qid).shuffle(o)
        q['options'], q['answer'] = o, o.index(right)
    return q


out, total = {}, 0
for cid, card in cards.items():
    src, groups = C[cid], []
    if card['method']:
        for i, text in enumerate(card['method'], 1):
            if not src.get(i):
                raise SystemExit(f'{cid} step {i} has no questions')
            groups.append({'key': str(i), 'step': text, 'qs': [finish(q, f'{cid}.{i}.{n}') for n, q in enumerate(src[i], 1)]})
        assert set(src) == set(range(1, len(card['method']) + 1)) | {'full'}, cid
        groups.append({'key': 'full', 'step': {'t': 'All the steps on one question', 'how': 'This is how the exam asks it. Do the parts in order. Each part uses one or two of the steps, and later parts often need an earlier answer.', 'eg': ''}, 'intro': src['full']['intro'],
                       'qs': [finish(q, f'{cid}.full.{n}') for n, q in enumerate(src['full']['qs'], 1)]})
    else:
        groups.append({'key': '1', 'points': card['points'], 'qs': [finish(q, f'{cid}.1.{n}') for n, q in enumerate(src, 1)]})
    total += sum(len(x['qs']) for x in groups)
    out[cid] = {'title': card['title'], 'exam': card['exam'], 'steps': bool(card['method']), 'try': card['try'], 'words': card.get('words'), 'groups': groups}
if left or whys:
    raise SystemExit(f'wording for questions that do not exist: {list(left) + list(whys)}')
json.dump(out, open(D('drills.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# how many each step holds, for the counts on the tracker
for e in prep['exams']:
    for t in e['sectionB'] + e['topics']:
        t['drill'] = {g['key']: len(g['qs']) for g in out[t['id']]['groups']}
    for t in e['topics']:
        n = t['drill']['1']
        t['steps'] = [s for s in t['steps'] if s['k'] != 'quiz'] + [{'k': 'quiz', 'label': f'{n} questions right', 'est': max(3, n)}]
json.dump(prep, open(D('prep.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'cards,', total, 'questions')
