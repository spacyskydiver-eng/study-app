"""The words on the January exam tracker: the explained steps for each Section B question type, and
what to know for each Section A topic. Used by make_prep.py.

STEPS[card] = (what the question is, [(term, meaning)...], [(do this, how and why, example)...])
The number and order of steps must not change: practice questions and saved ticks go by step number.
Each card carries one example the whole way through, with numbers no practice question uses.
"""


def table(head, rows):
    return ('<table><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>')


X3 = table(['Offspring look like', 'Number'], [['X Y Z', 410], ['x y z', 390], ['X y z', 60], ['x Y Z', 50], ['X Y z', 45], ['x y Z', 35], ['X y Z', 6], ['x Y z', 4]])
LAC = table(['', 'No lactose', 'Lactose'], [['Normal cells', '5', '100']])

STEPS = {
'b-chem-buffer': (
    'You are given a buffer, which is a weak acid mixed with its salt. You work out its pH. Then some strong acid or alkali is added and you work out the new pH.',
    [('HA', 'the weak acid, still holding its H⁺. Example: acetic acid'),
     ('A⁻', 'the same acid after it has lost its H⁺. It comes from the salt. Example: acetate'),
     ('Ka', 'how easily the acid lets go of H⁺. Bigger means stronger'),
     ('pKa', 'Ka turned into an easier number. Smaller means stronger')],
    [('Turn Ka into pKa', 'The pH equation needs pKa, but the question often gives Ka. Press log on the Ka, then change the sign: pKa = −log(Ka). To go back the other way, Ka = 10 to the power of −pKa.', 'Ka = 1.0 × 10⁻⁵. log of that is −5.00. Change the sign: <b>pKa = 5.00</b>.'),
     ('Put the two amounts into the buffer equation', 'pH = pKa + log(A⁻ ÷ HA). The salt (A⁻) goes on top and the acid (HA) goes underneath. More A⁻ than HA gives a pH above the pKa. Equal amounts give a pH equal to the pKa, because log(1) is 0.', 'pKa 5.00, A⁻ = 200 mM, HA = 100 mM. 200 ÷ 100 = 2. log(2) = 0.30. pH = 5.00 + 0.30 = <b>5.30</b>.'),
     ('Get both amounts in the same units', 'You are dividing one by the other, so they must both be mM, or both be M, or both be moles. If they give you volumes, multiply concentration by volume in litres to get moles first.', 'HA = 0.1 M and A⁻ = 200 mM. Change 0.1 M to 100 mM. Now 200 ÷ 100 works. 200 ÷ 0.1 would be nonsense.'),
     ('Work out what the added acid or alkali does to each amount', 'Strong acid such as HCl adds H⁺. Every H⁺ joins an A⁻ and turns it into HA. So A⁻ goes down and HA goes up, by the same amount. Alkali such as NaOH does the opposite: it takes H⁺ off HA, so HA goes down and A⁻ goes up.', 'HCl is added to 50 mM. A⁻: 200 − 50 = <b>150 mM</b>. HA: 100 + 50 = <b>150 mM</b>.'),
     ('Use the same equation again with the new amounts', 'The pKa has not changed, because it is still the same acid. Only A⁻ and HA have. Put the new ones in.', '150 ÷ 150 = 1. log(1) = 0. New pH = 5.00 + 0 = <b>5.00</b>.'),
     ('Check it moved the right way', 'Adding acid must make the pH lower. Adding alkali must make it higher. If yours went the other way, you added and subtracted the wrong way round in step 4.', 'It went from 5.30 to 5.00 after adding acid. Lower, so it is right.')]),

'b-chem-thermo': (
    'You are given a reversible reaction and some concentrations. You find the equilibrium constant K, say whether the reaction is favourable, then calculate two energy changes: ΔG and ΔH.',
    [('Equilibrium', 'the point where the amounts stop changing'),
     ('K', 'products divided by reactants at equilibrium. A big K means mostly products'),
     ('ΔG', 'whether a reaction goes by itself. Negative means yes'),
     ('ΔH', 'heat. Negative means heat is given out, positive means heat is taken in'),
     ('ΔS', 'change in disorder')],
    [('Write the expression for K', 'Put the product concentrations on top, multiplied together. Put the reactant concentrations underneath, multiplied together. If there is a number in front of something in the equation, raise it to that power.', 'A + B ⇌ C gives K = [C] ÷ ([A] × [B]). If it were 2A ⇌ C, it would be [C] ÷ [A]².'),
     ('Find the amounts at equilibrium', 'Write three lines: start, change, end. Whatever amount of C is made, the same amount of A and of B is used up. K uses the end line only. If they give you K and want the start, fill in the end line and work backwards.', 'Start: A 50, B 50, C 0 (mM). 40 of C is made. End: A 10, B 10, C 40. In M: 0.040 ÷ (0.010 × 0.010) = <b>400 M⁻¹</b>.'),
     ('Say what K tells you', 'If K is more than 1, there is more product than reactant at equilibrium, so the forward reaction is favourable and ΔG° is negative. If K is less than 1, it is the other way round. K tells you nothing about how fast it goes.', 'K = 400. That is much bigger than 1, so the forward reaction is <b>favourable</b>.'),
     ('Calculate ΔG from K', 'ΔG° = −R × T × ln(K). R is 8.314. T is the temperature in kelvin, so add 273 to the °C. Use the ln button, not log. The answer comes out in joules, so divide by 1,000 for kJ.', '25 °C = 298 K. ln(400) = 5.99. −8.314 × 298 × 5.99 = −14,800 J = <b>−14.8 kJ mol⁻¹</b>.'),
     ('Calculate ΔH from ΔG and ΔS', 'The equation is ΔG = ΔH − TΔS. Rearranged, ΔH = ΔG + TΔS. ΔS is nearly always given in joules and ΔG is in kJ, so divide ΔS by 1,000 first. This is where most marks are lost.', 'ΔS = −50 J, which is −0.050 kJ. ΔH = −14.8 + (298 × −0.050) = −14.8 − 14.9 = <b>−29.7 kJ mol⁻¹</b>.'),
     ('Say whether it is exothermic or endothermic', 'Look only at the sign of ΔH. Negative means heat is given out, which is exothermic. Positive means heat is taken in, which is endothermic. Don\'t use ΔG for this.', 'ΔH = −29.7, which is negative, so it is <b>exothermic</b>.')]),

'b-chem-lewis': (
    'You are given a few small molecules. You draw them showing every electron pair, show where one can hydrogen bond with water, name the functional groups, and work out an oxidation number.',
    [('Lewis structure', 'a drawing with every bond as a line and every unused pair of electrons as two dots'),
     ('Valence electrons', 'the outer electrons, the ones used in bonding. C has 4, N has 5, O has 6, F and Cl have 7, H has 1'),
     ('Lone pair', 'two outer electrons that are not in a bond'),
     ('Electronegative', 'pulls shared electrons towards itself. In order: F, O, Cl and N, C, H')],
    [('Count the electrons, then join the atoms up', 'Add up the valence electrons of every atom, so you know how many you have to place. Put carbon in the middle and draw a line to each neighbour. Each line is 2 electrons. H only ever has one line. C needs 4 lines, N needs 3, O needs 2. If C is short, make a double bond.', 'Chloromethane, CH₃Cl: C 4 + three H 3 + Cl 7 = 14 electrons. C in the middle, four lines out. That uses 8.'),
     ('Add the lone pairs', 'Every atom except H should end up with 8 electrons around it. Put what is left over on as pairs of dots. N usually gets 1 pair, O gets 2, F and Cl get 3. Marks are given for these, so draw every one.', '14 − 8 used = 6 left. They go on Cl as <b>3 lone pairs</b>. Cl now has 8.'),
     ('Find a hydrogen that can hydrogen bond', 'Look for an H joined directly to N, O or F. Those atoms pull the electrons away so strongly that the H is left slightly positive (δ+), and it is attracted to a lone pair on another molecule. An H joined to carbon can\'t do it.', 'Ethanol, CH₃CH₂OH, has six H. Five are on carbon. Only <b>the one on the O</b> can.'),
     ('Draw the hydrogen bond', 'Draw a dashed line from that H to a lone pair on the O, N or F of the other molecule. Mark δ+ on the H and δ− on the atom it points to. It is dashed because it is an attraction, not a real bond.', 'Ethanol with water: CH₃CH₂O–H · · · · OH₂. The dashes end on one of the lone pairs on water\'s O.'),
     ('Name the functional group', 'Find the part that is not just C and H, and match it. –OH is hydroxyl. –COOH is carboxyl. –CHO at the end of a chain is an aldehyde. C=O in the middle of a chain is a ketone. –NH₂ is amino. –SH is thiol. –COO– joining two carbons is an ester.', 'CH₃COCH₃: the C=O has a carbon on both sides, so it is a <b>ketone</b>.'),
     ('Work out the oxidation number', 'Go round each bond on your atom. If your atom is the more electronegative one, it wins: count −1. If the other atom is, it loses: count +1. If both are the same element, count 0. A double bond counts twice. Add them up.', 'Carbon in CH₃Cl. Three C–H bonds, C wins each: −3. One C–Cl bond, Cl wins: +1. Total <b>−2</b>.')]),

'b-chem-redox': (
    'You are given two half-reactions, each with a voltage (E°). You decide which way the overall reaction goes, write it out balanced, and calculate the total voltage.',
    [('Reduction', 'gaining electrons'), ('Oxidation', 'losing electrons'),
     ('Half-reaction', 'one half of the swap. They are all printed as reductions, with the electrons on the left'),
     ('E°', 'how strongly something pulls in electrons. More positive means a stronger pull')],
    [('Find which one gains the electrons', 'Compare the two E° values. The more positive one pulls harder, so it wins the electrons and is reduced. With two negative numbers, the one closer to zero is more positive.', 'Fumarate → succinate is +0.03 V. NAD⁺ → NADH is −0.32 V. +0.03 is more positive, so <b>fumarate is reduced</b>.'),
     ('Turn the other one round', 'The loser has to give electrons away, so it runs backwards. Swap its left and right sides. The electrons should now be on the right.', 'Printed: NAD⁺ + H⁺ + 2e⁻ → NADH. Turned round: <b>NADH → NAD⁺ + H⁺ + 2e⁻</b>.'),
     ('Match the electrons and add the two together', 'The number given away must equal the number taken in. If they differ, multiply a whole half-reaction until they match. Then add the left sides and the right sides, and cross out the electrons. Don\'t multiply the E°, because it is a strength of pull, not an amount.', 'Both have 2 electrons, so nothing to multiply. Fumarate + NADH + H⁺ → succinate + NAD⁺.'),
     ('Calculate the overall voltage', 'ΔE = E° of the one that was reduced − E° of the one that was oxidised. Use both numbers exactly as printed, without changing any signs. A positive answer means it goes by itself. If yours is negative, you have them the wrong way round.', '0.03 − (−0.32) = 0.03 + 0.32 = <b>+0.35 V</b>. Positive, so it is spontaneous.')]),

'b-chem-beer': (
    'You are given how much light a solution absorbs, and you work out how concentrated it is. Then you are asked what happens with a different cuvette, or when the reading is too high.',
    [('Absorbance (A)', 'how much light the sample stops. No units'),
     ('ε', 'how strongly that molecule absorbs. The question gives it, in M⁻¹ cm⁻¹'),
     ('Path length (l)', 'how far the light travels through the sample, in cm. Normally 1'),
     ('Cuvette', 'the small clear box the sample goes in')],
    [('Rearrange to find the concentration', 'The equation is A = ε × c × l. To get concentration, divide: c = A ÷ (ε × l). The answer comes out in M. Multiply by 1,000,000 to get µM.', 'A = 0.50, ε = 10,000, l = 1. 0.50 ÷ 10,000 = 0.00005 M. × 1,000,000 = <b>50 µM</b>.'),
     ('Change the path length', 'Absorbance goes up and down in step with the path length. Half as far through the sample means half the absorbance. The concentration has not changed.', 'The same sample in a 0.5 cm cuvette: 0.50 × 0.5 = <b>0.25</b>.'),
     ('Deal with a reading that is too high', 'Above about 1, very little light gets through and the machine can\'t measure it properly, so the equation stops working. Dilute the sample by a known amount, measure it again, work out the concentration, then multiply by how much you diluted it.', 'Diluted 10 times, it reads 0.21. 0.21 ÷ 10,000 = 21 µM. × 10 = <b>210 µM</b> in the original.')]),

'b-chem-coord': (
    'You are given a line that goes up and down over hills. It shows the energy as a reaction happens. You label it and read things off it.',
    [('Transition state', 'the top of a hill. It exists for an instant and can\'t be collected'),
     ('Intermediate', 'a dip between two hills. A real molecule made in one step and used in the next'),
     ('Activation energy', 'the height of the climb needed to get over a hill'),
     ('Limiting step', 'the slowest step, which sets the speed of the whole reaction')],
    [('Label the axes', 'The side axis is free energy. The bottom axis is called the reaction coordinate, which means how far through the reaction you are. It isn\'t time.', 'Side: <b>free energy (kJ mol⁻¹)</b>. Bottom: <b>reaction coordinate</b>.'),
     ('Count the hills and the dips', 'Each hill is one step, and its top is a transition state. Each dip between two hills is an intermediate. The flat start (reactants) and the flat end (products) are not intermediates.', 'Two hills means two steps, two transition states and <b>one intermediate</b>.'),
     ('Find the limiting step', 'For each hill, measure from the dip just before it up to the top. The biggest climb is the slowest step. The tallest-looking hill is not always the biggest climb, because it might start from higher up.', 'Hill 1 goes from 0 to 60, a climb of 60. Hill 2 goes from 40 to 70, a climb of 30. <b>Step 1</b> is limiting, though hill 2 is taller.'),
     ('Compare the start with the end', 'If the products are lower than the reactants, energy was given out overall. If they are higher, energy was taken in. The hills don\'t affect this.', 'Reactants at 0, products at −25. Lower, so <b>25 kJ mol⁻¹ is released</b>.')]),

'b-gen-cross': (
    'Two pure-breeding parents are crossed, usually flies. You work out which version of each gene is dominant, the chance of getting certain offspring, whether the two genes sit on the same chromosome, and how far apart they are.',
    [('F1', 'the first generation, the children of the two pure parents'),
     ('F2', 'the second generation, made by crossing the F1 with each other'),
     ('Dominant', 'the version that shows even when only one copy is there. Recessive only shows with two copies'),
     ('Heterozygote', 'has two different versions of a gene. A triple heterozygote has two versions of three genes'),
     ('Testcross', 'crossing it with a partner that has only recessive versions, so the offspring show exactly what it passed on'),
     ('Linked', 'two genes on the same chromosome, so they tend to be inherited together'),
     ('Crossing over', 'when a pair of chromosomes swap pieces while making eggs or sperm'),
     ('Recombinant', 'offspring with a new mix of features that neither original parent had'),
     ('cM', 'centimorgan, the unit of distance between genes. 1 cM means 1 % recombinants')],
    [('Work out which version is dominant', 'Look at the F1. Each one got one copy from each parent, so it has both versions. Whichever version you can see is the dominant one.', 'Red-eyed × purple-eyed gives all red-eyed F1. They all carry purple too, but you can\'t see it. <b>Red is dominant.</b>'),
     ('Find the chances for one gene in the F2', 'When two F1 are crossed, 3 out of 4 offspring show the dominant feature and 1 out of 4 shows the recessive one. For a number of offspring, multiply that fraction by the total.', '200 F2 flies. Red: ¾ × 200 = <b>150</b>. Purple: ¼ × 200 = <b>50</b>.'),
     ('Find the chances for two genes together', 'Do each gene on its own, then multiply the two answers. This is only right if the genes are independent, meaning on different chromosomes. The question tells you to assume that.', 'Red eyes (¾) and curved wings, which are recessive (¼): ¾ × ¼ = <b>3/16</b>. Red and straight: ¾ × ¾ = 9/16. Purple and curved: ¼ × ¼ = 1/16.'),
     ('Decide whether the genes are linked', 'Compare the real numbers with what independent genes would give. If two groups are far bigger than they should be, and they look like the original parents, the genes were inherited together. That means they are linked: on the same chromosome.', 'Offspring: 430 like one parent, 440 like the other, 60 and 70 with a new mix. The parent types are far too common, so they are <b>linked</b>.'),
     ('Calculate the distance between two genes', 'The new mixes (recombinants) only appear when crossing over happens between the two genes. The further apart they are, the more often that happens. Add up the recombinants, divide by the total, times 100. That is the distance in cM.', 'Recombinants: 60 + 70 = 130. Total: 1,000. 130 ÷ 1,000 × 100 = <b>13 cM</b>.'),
     ('With three genes, sort the table first', 'You get eight groups in pairs. The two biggest are the parental types, where nothing crossed over. The two smallest are the double crossovers, where it crossed over twice, which is rare. The four in between are single crossovers.', X3 + 'Parental: <b>X Y Z and x y z</b> (410, 390). Double crossovers: <b>X y Z and x Y z</b> (6, 4).'),
     ('Find which gene is in the middle', 'Put a parental type next to the double crossover that is most like it. Two of the letters will match and one will be different. The different one is the gene in the middle, because two crossovers, one each side of it, swap only that gene.', X3 + 'Parental X Y Z. Double crossover X y Z. Only Y changed, so <b>Y is in the middle</b> and the order is X – Y – Z.'),
     ('Calculate each distance', 'Do one gap at a time. Find the two single-crossover groups where a swap happened in that gap. Add them up. Then add both double-crossover groups too, because they also crossed over in that gap. Divide by the total, times 100.', X3 + 'Gap X to Y: X is separated from Y in X y z (60) and x Y Z (50). Add the doubles, 6 + 4. 120 ÷ 1,000 × 100 = <b>12 cM</b>. Gap Y to Z: 45 + 35 + 6 + 4 = 90, so <b>9 cM</b>.')]),

'b-gen-operon': (
    'You are given a table showing how much of an enzyme bacteria make, with and without a sugar. One row is normal cells, the others are mutants. For each mutant you say what is broken, in one short sentence.',
    [('Operon', 'a group of bacterial genes switched on and off together'),
     ('Promoter', 'where RNA polymerase sits down to start copying the genes'),
     ('Operator', 'the switch, next to the promoter. A repressor sits here to block the genes'),
     ('Repressor', 'a protein that sits on the operator and stops the genes. In lac it is made by the lacI gene'),
     ('Inducer', 'the thing that turns the operon on. For lac, that is lactose'),
     ('lacZ', 'the gene for β-galactosidase, the enzyme being measured')],
    [('Read the normal row first', 'This tells you how it is meant to behave. In lac, the repressor sits on the operator and blocks the genes. Lactose sticks to the repressor and pulls it off, so the genes switch on. The small number without lactose is just a bit of leaking.', LAC + 'Low without lactose, high with it. <b>Lactose turns it on.</b>'),
     ('High in both columns: nothing is blocking it', 'The genes are on even with no lactose, so the repressor isn\'t stopping them. Either the repressor is broken and can\'t sit on the operator, or the operator has changed shape so the repressor can\'t stick to it. Those are your two explanations. This is called constitutive.', '100 and 100. Write: "<b>The repressor cannot bind the operator.</b>" and "<b>The operator is mutated so the repressor cannot bind it.</b>"'),
     ('Zero in both columns: nothing is made at all', 'There isn\'t even the small leak. Either the genes are never copied, because the promoter is broken and RNA polymerase can\'t sit down, or the enzyme\'s own gene is broken, so what gets made doesn\'t work.', '0 and 0. Write: "<b>RNA polymerase cannot bind the promoter.</b>" and "<b>lacZ is mutated so the enzyme does not work.</b>"'),
     ('Low in both columns: it can\'t be turned on', 'The leak is still there, so the promoter and the enzyme gene are fine. But lactose makes no difference. The repressor is stuck on the operator, because it can no longer hold lactose, and lactose is what pulls it off.', '5 and 5. Write: "<b>The repressor cannot bind lactose, so it stays on the operator.</b>" The difference from the last step is 5 against 0.'),
     ('If there is glucose as well', 'Bacteria prefer glucose and use it first, so lac stays low while there is any. When the glucose runs out, a signal molecule called cAMP goes up. cAMP joins a protein called CAP, and together they help RNA polymerase sit on the promoter. Then lac switches on properly.', 'Low for a while, then it shoots up. Write: "<b>Glucose has run out, so cAMP rises and CAP switches the operon on.</b>"'),
     ('If it is the trp operon, turn it round', 'trp genes make tryptophan, so the cell only wants them on when there is none. Here the repressor does nothing alone. It has to be holding tryptophan before it can sit on the operator. So tryptophan turns it off. That is the opposite of lac.', 'Normal: high without tryptophan, low with it. High in both means the repressor isn\'t working: "<b>The repressor cannot bind the operator.</b>"'),
     ('If it is the ara operon, AraC does two jobs', 'One protein, AraC, controls it. Without arabinose, AraC holds the genes off. With arabinose, AraC changes shape and turns them on. So AraC is needed to switch it on. A cell without AraC can\'t.', 'No AraC: low without arabinose, and still low with it. Write: "<b>There is no AraC to activate transcription.</b>"')]),

'b-gen-transform': (
    'You put plasmid DNA into bacteria, spread them on a plate and count the colonies. You work out how well it worked.',
    [('Transformation', 'bacteria taking in DNA from outside'),
     ('Colony', 'a visible dot of bacteria that all grew from one cell. So one colony means one cell was there'),
     ('Efficiency', 'colonies you would get from 1 µg of DNA'),
     ('Dilution', '10⁻⁵ means it was made 100,000 times weaker')],
    [('Work out how much DNA went on the plate', 'You don\'t spread the whole tube, only part of it. So only part of the DNA is on the plate. Start with the DNA you added, multiply by any dilution, then by the fraction of the tube you spread. Then change ng to µg by dividing by 1,000.', '100 ng added, 1 mL total, 0.2 mL spread. 0.2 ÷ 1 = one fifth. 100 × 0.2 = 20 ng = <b>0.020 µg</b>.'),
     ('Calculate the efficiency', 'Divide the number of colonies by the µg of DNA on that plate. This tells you how many you would get from a whole µg, so different experiments can be compared.', '240 colonies ÷ 0.020 µg = <b>12,000 colonies per µg</b> (1.2 × 10⁴).'),
     ('Calculate the frequency, if they ask for that instead', 'This is a different question: what fraction of the cells took up DNA? Divide the transformed cells per mL by all the living cells per mL. It is a very small number with no units.', '3,000 transformed per mL out of 300,000,000 per mL. 3 × 10³ ÷ 3 × 10⁸ = <b>1 × 10⁻⁵</b>, or 1 in 100,000.'),
     ('Turn a colony count into cells per mL', 'The plate only shows a weak sample, so scale it back up. Multiply the colonies by how many times it was diluted. Then divide by the mL you spread, because you want a whole mL.', '50 colonies from a 10⁻⁵ dilution, 0.1 mL spread. 50 × 100,000 = 5,000,000. ÷ 0.1 = <b>5 × 10⁷ cells per mL</b>.')]),

'b-gen-pcr': (
    'PCR copies one piece of DNA over and over. You work out how many copies you get, pick the primers that would copy the right piece, and calculate a temperature.',
    [('Template', 'the DNA being copied'),
     ('Primer', 'a short piece of DNA that marks where copying starts. You need two, one for each end'),
     ('5′ and 3′', 'the two ends of a DNA strand. New DNA is only ever added on at the 3′ end'),
     ('Tm', 'melting temperature, where half of the primer has come off the template')],
    [('Work out how many copies', 'Every cycle doubles the DNA. After n cycles you have 2 to the power of n times what you started with. "Fold amplification" means just the 2ⁿ part. "How many copies" means times the starting number too.', '3 copies to start, 6 cycles. 2⁶ = 64-fold. 3 × 64 = <b>192 copies</b>.'),
     ('Pick the two primers', 'The forward primer is the same as the first few letters of the top strand. For the reverse primer, take the last few letters, swap each for its partner (A with T, G with C), then write it backwards. Both are then written 5′ to 3′, and they point towards each other.', 'Top strand: 5′-ACGTTG … GATCCA-3′. Forward: <b>ACGTTG</b>. Last letters GATCCA → partners CTAGGT → backwards <b>TGGATC</b>. That is the reverse.'),
     ('Calculate the melting temperature', 'Count the G and C letters and multiply by 4. Count the A and T letters and multiply by 2. Add them. G and C count for more because they are held by three hydrogen bonds instead of two, so they are harder to pull apart.', 'ACGTTG has 3 G or C and 3 A or T. 3 × 4 + 3 × 2 = 12 + 6 = <b>18 °C</b>. Real primers are longer, so theirs is higher.')]),

'b-bio-four': (
    'You are given a study you have never seen, with a hypothesis and several figures. For every figure you write four things: the aim, the approach, the result and the conclusion. Both past papers asked whether a protein marks the stem cells in the gut.',
    [('Hypothesis', 'the idea the study is testing'),
     ('Marker', 'something you can detect that tells you which type of cell it is'),
     ('Control', 'the comparison that shows the effect is real'),
     ('mRNA', 'the working copy of a gene. More mRNA means the gene is more active'),
     ('Crypt', 'a pit in the gut lining. The stem cells sit at the bottom')],
    [('Aim: what question does this figure answer?', 'Write one sentence starting "To find out whether…". It is the question, before you know the answer. Don\'t put the result or the name of the method in it.', '"<b>To find out whether cells with a lot of protein P also have active stem cell genes.</b>"'),
     ('Approach: what did they do?', 'Name the technique, say what it was done to, and say what was compared with what. Always mention the control, because that is an easy mark.', '"<b>Cells were sorted into high-P and low-P by FACS. qRT-PCR was used to compare stem cell gene mRNA in the two groups, with low-P as the comparison.</b>"'),
     ('Result: what does the figure show?', 'Describe only what you can see. Say which group was higher or lower, and by how much, using numbers from the figure. Don\'t say what it means yet.', '"<b>Stem cell gene mRNA was 8 times higher in high-P cells than in low-P cells.</b>"'),
     ('Conclusion: what does that mean?', 'Say what the result tells you about the hypothesis, in one sentence. Don\'t go further than the evidence. "Suggests" and "is consistent with" are safe. "Proves" isn\'t.', '"<b>This suggests that protein P is found on stem cells, which supports the hypothesis.</b>"'),
     ('Reading a qRT-PCR bar chart', 'The bars show how much mRNA there is for a gene, compared with a reference group that is set to 1. A bar at 8 means 8 times more. It measures mRNA, so don\'t write that there was more protein.', 'Bar at 8: "<b>8-fold more mRNA</b> than the reference group". Bar at 0.5: half as much.'),
     ('Reading a stained tissue picture', 'An antibody that sticks to one protein is made to glow or change colour, so the colour shows where that protein is. Say where the colour is and where it isn\'t. In gut pictures, stem cells are at the bottom of the crypts and older cells are nearer the top.', '"<b>Protein P was seen only at the bottom of the crypts and not at the surface.</b>"'),
     ('Reading a FACS plot', 'FACS shines a laser at cells one at a time. Each dot is one cell, and dots further along have more of the glowing antibody. A box, called a gate, shows which ones count as positive. Compare it with the control antibody plot, which shows how many dots land in the box by accident.', '9 % of cells are in the box with the real antibody and 1 % with the control. So about <b>8 % really have the protein</b>.'),
     ('Reading an organoid-forming experiment', 'An organoid is a tiny ball of gut tissue grown in a dish. Only a stem cell can build one, because it has to keep copying itself and also make all the other cell types. So counting the organoids tells you how many stem cells were there.', '40 organoids from high-P cells and 2 from low-P cells: "<b>High-P cells formed 20 times more organoids, so they contain more stem cells.</b>"')]),

'b-bio-overall': (
    'After the figures, you bring it all together. You say whether the study supports its hypothesis, point out its weaknesses, and may have to design an experiment of your own.',
    [('Hypothesis', 'the idea the study was testing'),
     ('Correlation', 'two things happening together. It doesn\'t show that one causes the other'),
     ('Knockout', 'removing a gene to see what stops working')],
    [('Write the overall conclusion', 'Go through the figures one at a time and say what each adds. Then give one clear verdict: supported, partly supported, or not. Use evidence of different kinds, such as which genes are on, where the protein is, and what the cells can do.', '"A shows the stem cell genes are on. B shows the protein is where stem cells sit. C shows the cells can form organoids. <b>Together these support P being a stem cell marker.</b>"'),
     ('Say what is weak about the study', 'Look for what is missing. Was there only one kind of evidence? Were there enough patients? Was it only in a dish, not a living body? Was it only mRNA, not protein? Did they show the protein does something, or only that it is there? Say why each one matters.', '"<b>Organoids are grown in a dish, so the cells may behave differently in a real gut.</b>" The reason is what gets the mark.'),
     ('Design an experiment', 'Cover six things in order. The question. The samples, including normal tissue to compare with. How you would separate the cells. What test you would do. The controls. What each possible result would mean. Use techniques from the paper itself.', '"Take tumour and normal tissue. Sort cells into high-P and low-P by FACS. Grow equal numbers as organoids. Include a control antibody. <b>If only high-P cells grow, P marks the cancer stem cells.</b>"')]),
}

POINTS = {
'chem-reactions': [
    'Balancing: the number of each atom must be the same on both sides. Change only the big numbers in front, never the small ones inside a formula.',
    'The big numbers (stoichiometry) tell you the ratio that things react in. They say nothing about how fast.',
    'A nucleophile has spare electrons and gives them. An electrophile is short of electrons and accepts them. The false statement usually swaps these.',
    'Acid + alcohol → ester + water is condensation, because water comes out. Ester + water → acid + alcohol is hydrolysis, because water breaks it.'],
'chem-acids': [
    'A conjugate pair is the same molecule with and without one H⁺, such as NH₄⁺ and NH₃. If they differ by two H⁺, they are not a pair.',
    'pH = −log[H₃O⁺]. Change nM or µM into M first.',
    'If the pH is below the pKa, the molecule holds on to its H⁺. If it is above, it loses it.',
    'In the stomach (about pH 2) everything holds its H⁺. An acid drug like aspirin is then neutral. An amine drug like codeine is then positively charged.'],
'chem-structure': [
    'To give a hydrogen bond, a molecule needs an H joined directly to N, O or F. CH₃F has an F, but its H atoms are on carbon, so it can\'t.',
    'A single bond is one σ (sigma) bond. A double bond is one σ and one π (pi) bond. A triple bond is one σ and two π.',
    'Hybridisation means mixing orbitals on the same atom to make new equal ones. One s + three p gives sp³ (single bonds). One s + two p gives sp² (double bonds).'],
'chem-physical': [
    'ΔG negative: goes by itself, called exergonic. ΔG positive: needs energy put in, called endergonic.',
    'ΔH negative: gives out heat, exothermic. ΔH positive: takes in heat, so the surroundings get cold, endothermic.',
    'ΔG = ΔH − TΔS. Temperature in kelvin, and ΔS changed from J to kJ.',
    'When a protein folds, it becomes more ordered, so ΔS is negative. It still folds because ΔH is negative enough. Heat it up and the TΔS part wins, so it unfolds.'],
'chem-atomic': [
    'Valency is how many bonds an atom makes. Groups 1, 2, 3 and 4: the same as the group number. Groups 5, 6 and 7: 8 minus the group number.',
    'The outer electrons tell you the element. The big number is the row. The small raised numbers added together give the group. So 3s² 3p⁴ is row 3, group 6: sulfur.'],
'chem-spec1': [
    'A = ε × c × l. Concentration must be in M, so 14 µM goes in as 14 × 10⁻⁶.',
    'Short wavelength means high frequency and high energy. Long wavelength means low frequency and low energy.',
    'From longest to shortest wavelength: red, orange, yellow, green, blue, violet, then UV.'],
'chem-bonding': [
    'Ionic: a metal gives electrons to a non-metal. Covalent: two non-metals share electrons.',
    'Electronegativity is how strongly an atom pulls shared electrons. It goes up from left to right across the periodic table and down as you go down a group. Fluorine is highest.'],
'chem-buffers': [
    'When pH = pKa there are equal amounts of acid and salt. So a 0.4 M buffer has 0.2 M of each.',
    'A buffer works best within about 1 pH unit of its pKa, so choose the acid with the closest pKa.',
    'The total concentration is acid + salt added together.'],
'chem-redox': [
    'A reductant gives electrons away. An oxidant takes them.',
    'In the table, the strongest reductant is on the right-hand side of the half-reaction with the most negative E°. NADH is the usual answer.',
    'The strongest oxidant is on the left-hand side of the one with the most positive E°. That is usually O₂.'],
'chem-dilution': [
    'C₁ × V₁ = C₂ × V₂. The 1s are the strong stock, the 2s are what you want to end up with.',
    'Rearranged: V₁ = C₂ × V₂ ÷ C₁.',
    'Put both concentrations in the same units before you start. 1 M = 1,000 mM = 1,000,000 µM = 1,000,000,000 nM.'],
'chem-equilibria': [
    'If you change something, the equilibrium shifts to undo it (Le Chatelier\'s principle).',
    'Heating pushes it in the direction that takes heat in. So if heating makes more product, the forward reaction is endothermic and ΔH is positive.',
    'A catalyst gets it there faster, but doesn\'t change where it ends up.'],
'gen-l5': [
    'To translate an mRNA, find the first AUG. Start there and read in threes until UAA, UAG or UGA. Don\'t start from the first letter.',
    'An anticodon pairs with the codon back to front. AUG pairs with UAC read 3′ to 5′, which is written CAU 5′ to 3′.',
    'UGA is normally stop, but it sometimes codes for an extra amino acid called selenocysteine.',
    'Adding or removing one or two bases shifts every codon after it, which is a frameshift. Three keeps the reading in step.'],
'gen-l12': [
    '2n is the normal number of chromosomes in a body cell. Monosomy is one missing (2n − 1). Trisomy is one extra (2n + 1).',
    'The human genome is much bigger than E. coli\'s mainly because most of it doesn\'t code for proteins.',
    'Tortoiseshell cats need two X chromosomes, one with orange and one with black. A male one is XXY.',
    'In humans, having a Y makes you male. In fruit flies it is the number of X chromosomes that counts, so XXY is a female fly.',
    'Yeast is a good model because it is a single cell, grows fast, and can live with one or two sets of chromosomes.'],
'gen-l8': [
    'Restriction enzymes cut DNA at one particular sequence. A circle cut 3 times gives 3 pieces. A straight piece cut 3 times gives 4.',
    'How often an enzyme cuts: 4 to the power of the length of its site. For 6 letters, 4⁶ = once every 4,096 bases on average.',
    'Two cut ends can be joined if their overhanging letters match. DNA ligase then seals them.',
    'Insulin for diabetes is made by putting the human gene into E. coli.',
    'BioBricks are pieces of DNA with standard ends, so any two can be joined.',
    'Colony hybridisation finds one colony among many: copy the colonies onto a membrane, then add a labelled probe that sticks only to the DNA you want.'],
'gen-l2': [
    'The 5′ end of a strand has a phosphate. The 3′ end has an OH. The two strands run in opposite directions.',
    'A pairs with T using 2 hydrogen bonds. G pairs with C using 3.',
    'A and G are the big ones with two rings (purines). C and T are the small ones with one ring (pyrimidines). A big one always pairs with a small one.',
    'The sugar in DNA is deoxyribose. In RNA it is ribose.'],
'gen-l3': [
    'Helicase unzips the DNA. SSB proteins hold the strands apart. Primase makes a short RNA primer.',
    'DNA polymerase III adds the new DNA. DNA polymerase I takes the primers out and fills the gaps. Ligase seals the joins.',
    'New DNA is only made 5′ to 3′. So one strand is made in one go (leading) and the other in short pieces called Okazaki fragments (lagging).',
    'The E. coli chromosome has one starting point, called oriC. Human chromosomes have many.'],
'gen-l24': [
    'X-linked recessive, such as haemophilia: a son gets his only X from his mother. If she is a carrier, each son has a ½ chance.',
    'X-linked dominant, with an affected father: he gives his X to every daughter and his Y to every son. So all daughters are affected and no sons.',
    'Cystic fibrosis is autosomal recessive: you need two faulty copies, and it is not on X or Y.'],
'gen-l18': [
    'Do one gene at a time, then multiply.',
    'From Aa × Aa: AA is ¼, Aa is ½, aa is ¼. Looks dominant is ¾, looks recessive is ¼.',
    'Check whether they are asking what it looks like (phenotype) or which letters it has (genotype). The fractions are different.',
    'For an expected number, multiply the probability by the total.'],
'gen-l16': [
    'Mitosis makes two identical cells with the same number of chromosomes. Meiosis makes four different ones with half the number.',
    'Meiosis in order: crossing over, then the matching pairs separate (meiosis I), then the two halves of each chromosome separate (meiosis II).',
    'Independent assortment: each pair can line up either way round. With n pairs there are 2ⁿ combinations.',
    'One cell going through meiosis gives four sperm.'],
'gen-l10': [
    'One cycle: about 95 °C separates the strands, about 55 °C lets the primers stick, 72 °C lets the polymerase copy.',
    'In the tube: template, two primers, dNTPs (the loose letters), a heat-proof polymerase, Mg²⁺ and buffer. Ligase and helicase are not needed.',
    'The DNA doubles each cycle, so 10 cycles gives 2¹⁰ = 1,024 copies from one.',
    'To copy RNA, use reverse transcriptase first to turn it into DNA.'],
'gen-l20': [
    'Linked genes are on the same chromosome and are usually inherited together.',
    'The most recombination you can ever measure is 50 %. That looks the same as genes on different chromosomes.',
    'The closer two genes are, the fewer recombinants you get.',
    'Three-point mapping needs a parent with two different versions of all three genes, crossed to one that is recessive for all three.'],
'gen-l1': [
    'Griffith: harmless bacteria became deadly when mixed with dead deadly ones. They had taken in DNA from the dead ones.',
    'Avery: destroying the protein or the RNA made no difference. Destroying the DNA, using DNase, stopped it. So DNA is the genetic material.'],
'gen-l6': [
    'The 5′ end of mRNA gets a cap. The 3′ end gets a poly-A tail, a long run of A.',
    'Splicing cuts out the introns and joins up the exons.',
    'Order: the cap goes on first, while the RNA is still being made. Then splicing and the tail. Then it leaves the nucleus.'],
'gen-l17': [
    'Cross two carriers (Aa × Aa): ¾ look dominant and ¼ look recessive.',
    'Inside that, ½ of all the offspring are carriers (Aa). That is twice as many as the recessive ones. So 40 recessive means about 80 carriers.',
    'Pure dominant × recessive gives F1 that all look dominant.'],
'gen-l15': [
    'UV light sticks two neighbouring T (or C) bases together. This is a pyrimidine dimer.',
    'If the copying enzyme slips forward along the template, it misses letters, so the new strand has a deletion. If it slips backward, it copies some twice, so there is an insertion.'],
'gen-l11': [
    'Pyrosequencing gives off a flash of light each time a letter is added.',
    'Sanger sequencing uses special letters (ddNTPs) that stop the chain, then sorts the pieces by length.'],
'gen-l25': [
    'CRISPR has two parts. The guide RNA finds the right place, because its letters pair with the DNA there. Cas9 is the protein that cuts it.'],
'bio-stem': [
    'The two things that make a cell a stem cell: it can copy itself (self-renewal), and it can turn into other cell types (differentiation).',
    'Totipotent: can make everything, including the placenta. Only the fertilised egg and the first few cells. Pluripotent: can make any cell of the body. Multipotent: only the cell types of one tissue.',
    'iPSCs are ordinary adult cells that have been turned back into pluripotent stem cells.',
    'The gut lining is replaced faster than any other tissue, every few days.'],
'bio-infect': [
    'Smallpox is the only human disease wiped out by a vaccine.',
    'There is still no vaccine for HIV.',
    'Non-communicable means you can\'t catch it from someone. Type 2 diabetes, heart disease and cancer are examples.'],
'bio-micro': [
    'A baby\'s gut bacteria depend on how it was born, whether it had breast or formula milk, and whether it was given antibiotics.',
    'Germ-free mice have no bacteria at all. Their immune system doesn\'t develop properly, and they stay lean even when they eat more.',
    'Faecal transplants are proven for C. difficile gut infections that keep coming back. For most other diseases they are not proven.'],
'bio-amr': [
    'Most natural antibiotics come from bacteria living in soil, mainly Streptomyces.',
    'Antibiotics attack things that bacteria have and we don\'t: the cell wall, bacterial ribosomes, the enzymes that copy bacterial DNA, and folic acid making.'],
'bio-cancer': [
    'Most cancers come from mutations picked up during life, not inherited ones. That is why age is the biggest risk.',
    'Known causes include smoking, UV light, alcohol, obesity and some viruses, such as HPV.',
    'Modern treatment includes drugs aimed at one mutation, and immunotherapy, which helps the immune system attack the tumour. No single drug works on every cancer.'],
'bio-ageing': [
    'Eating fewer calories, and less insulin/IGF-1 signalling, make many lab animals live longer.',
    'Telomeres, the ends of chromosomes, get shorter each time a cell divides. In the end the cell stops dividing, which is called senescence.',
    'C. elegans is a tiny worm. It is used because it only lives about three weeks and its genes are easy to change.'],
'bio-obesity': [
    'BMI under 18.5 is underweight, 18.5 to 25 healthy, 25 to 30 overweight, over 30 obese.',
    'GLP-1 is a gut hormone released after eating. It raises insulin, lowers glucagon, slows down stomach emptying and makes you feel full. A statement that it speeds up the stomach or makes you hungrier is false.'],
'bio-lab7': [
    'ELISA measures how much of one protein is in a liquid. You compare its colour with a set of known amounts.',
    'Western blot shows whether a protein is there and how big it is.',
    'To find out what an unknown protein is: pull it out with an antibody (immunoprecipitation), run it on a gel, cut out the band, then identify it by mass spectrometry.'],
'bio-lab3': [
    'Order: fix the tissue so it stays put. Make holes in the cells and block sticky spots. Add the first antibody, which sticks to your protein. Add the second, glowing antibody, which sticks to the first. Then look down the microscope.'],
'bio-lab4': [
    'Flow cytometry sends cells past a laser one at a time and measures each one\'s size and glow.',
    'FACS does the same, but also sorts the cells into separate tubes.',
    'It can\'t show where in the cell a protein is. You need a microscope for that.'],
'bio-lab5': [
    'To look at thousands of genes at once, use RNAseq or a microarray.',
    'qRT-PCR is for a few genes. In situ hybridisation shows which cells in a tissue have the mRNA.'],
'bio-lab6': [
    'Ways to get DNA or RNA into cells: an electric pulse (electroporation), fatty bubbles (lipofection), injecting it, or using a virus.',
    'With a virus it is called transduction. Without one it is called transfection.',
    'Western blotting, ELISA and FACS only measure things. They don\'t put anything in.'],
'bio-pm': [
    'Genomic medicine uses someone\'s DNA to choose their treatment or predict their risk.',
    'Its problems include privacy, cost, making sense of all the data, and finding things nobody was looking for.',
    'Sequencing being impossible is not one of them. It is now fast and fairly cheap.'],
}
