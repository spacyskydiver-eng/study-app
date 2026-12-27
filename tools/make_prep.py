#!/usr/bin/env python3
"""Build data/prep.json: the January exam progress tracker.

Usage:  python3 tools/make_prep.py && python3 tools/make_drills.py
        (the second adds each card's practice questions to prep.json)

The plan is built from what UEA's own January papers ask, not from the lecture list. Each Section A
topic carries how many questions it had in each past paper; each Section B question type carries the
papers it was in and a method. Topics no paper has asked about sit in `unseen` and are not counted
as work. The papers are UEA's, linked to UEA's hosted copies and never copied into this repo.

Topic ids and the `read` / `recall` step keys match the earlier tracker, so old ticks still count.
Every note link is checked against data/vault.json and the build fails on a missing one.
"""
import json
import os
import re

from prep_text import STEPS, POINTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)

cards = json.load(open(D('cards.json'), encoding='utf-8'))
vault = json.load(open(D('vault.json'), encoding='utf-8'))
exams = json.load(open(D('exams.json'), encoding='utf-8'))
deck_ids = {d['id'] for d in cards['decks']}
count = {}
for c in cards['cards']:
    count[c['deck']] = count.get(c['deck'], 0) + 1
practice = {p['id']: p['title'] for s in exams['subjects'] for p in s['papers']}

UEA = 'https://assets.uea.ac.uk/f/185899/x/'
CH = 'Biological Chemistry/Lectures/'
GN = 'Molecular Biology and Genetics/Lectures/'
GP = 'Molecular Biology and Genetics/Practicals/'
BL = 'Introduction to Biomedicine/Lectures/'
BT = 'Introduction to Biomedicine/Laboratory Techniques/'
MB = 'Professional Skills for Biosciences/Lectures/02 Maths for Biologists/'


def notes(folder, *nums):
    """The numbered notes of one lecture folder, as [{id, title}]."""
    out = []
    keys = [k for k in vault['notes'] if k.startswith('01 Year 1/' + folder)]
    for n in nums:
        hit = [k for k in keys if re.match(r'%02d ' % n, k.split('/')[-1])]
        if len(hit) != 1:
            raise SystemExit(f'note {n:02d} under "{folder}": {len(hit)} matches')
        out.append({'id': hit[0], 'title': re.sub(r'^\d+ ', '', hit[0].split('/')[-1])})
    return out


def topic(tid, title, asked, pages, deck=None, extra=(), missing=None):
    """asked: questions per paper, in the order of the exam's PAPERS list."""
    if deck and deck not in deck_ids:
        raise SystemExit('no deck ' + deck)
    n = count.get(deck, 0) if deck else 0
    steps = [{'k': 'read', 'label': 'Know these pages', 'est': max(8, 4 * len(pages))}]
    if n:
        steps.append({'k': 'recall', 'label': f'{n} flashcards', 'est': max(5, round(n * .35))})
    return {'id': tid, 'title': title, 'asked': list(asked), 'points': POINTS[tid], 'pages': pages, 'deck': deck,
            'cards': n, 'practice': [{'id': p, 'title': practice[p]} for p in extra], 'missing': missing, 'steps': steps}


def sectionb(tid, title, marks, pages, est, missing=None, tryit=None):
    """marks: marks per paper (0 = not in it), same order as PAPERS.
    tryit: (words, path of the paper) naming the older-paper question to practise on."""
    return {'id': tid, 'title': title, 'try': {'text': tryit[0], 'url': UEA + tryit[1]} if tryit else None, 'marks': list(marks),
            'asks': STEPS[tid][0], 'words': STEPS[tid][1], 'method': [{'t': t, 'how': h, 'eg': e} for t, h, e in STEPS[tid][2]], 'pages': pages,
            'missing': missing, 'steps': [{'k': 'cold', 'label': 'Can do it with no notes', 'est': est}]}


def past(pid, label, path, phase, sit, note=''):
    return {'id': pid, 'label': label, 'url': UEA + path, 'phase': phase, 'note': note, 'steps': [
        {'k': 'sit', 'label': 'Sat, timed', 'est': sit}, {'k': 'fix', 'label': 'Marked, wrong ones redone', 'est': 30}]}


c = 'biological-chemistry-'
g = 'molecular-biology-and-genetics-'
b = 'introduction-to-biomedicine-'

CHEM = {
    'id': 'chem', 'code': 'BIO-4017Y', 'title': 'Biological Chemistry', 'short': 'Chemistry', 'weight': 35,
    'format': 'In person, handwritten, 2 hours. 20 MCQs (50 marks) and 5 short-answer questions (50 marks). Equation list given. Working and units are marked.',
    'years': ['Jan 2024', 'Jan 2026'],
    'past': [
        past('past-chem-2324', 'January 2023-24', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf', 'learn', 120,
             'Under the code BIO-4117Y. Section B was worth 60 that year.'),
        past('past-chem-2526', 'January 2025-26', '05662987b5/bio-4017y-biological-chemistry-2025-6-sem1.pdf', 'final', 120,
             'Same format as yours.'),
    ],
    'toget': 'No January paper is published for 2022-23 or 2024-25: the files listed under those years are the summer exam (enzymes and metabolism). Blackboard has an "Extra Practice Quiz for Jan Exams".',
    'sectionB': [
        sectionb('b-chem-buffer', 'Buffer pH, and pH after adding acid or alkali', (20, 10),
                 notes(CH + '08', 7, 8) + notes(CH + '09', 2, 3, 9, 10), 45,
                 tryit=('question 23, 2023-24 paper', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf')),
        sectionb('b-chem-thermo', 'K, ΔG and ΔH', (20, 15),
                 notes(CH + '07', 3, 4, 5, 7, 8, 9) + notes(CH + '06', 14), 50,
                 tryit=('question 22, 2023-24 paper', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf')),
        sectionb('b-chem-lewis', 'Lewis structures, H-bonds, functional groups, oxidation numbers', (10, 14),
                 notes(CH + '02', 6, 9) + notes(CH + '03', 2) + notes(CH + '04', 5, 6, 9, 10, 12) + notes(CH + '10', 3), 40,
                 tryit=('question 21, 2023-24 paper', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf')),
        sectionb('b-chem-redox', 'Which way a redox reaction goes, and its cell potential', (4, 5),
                 notes(CH + '10', 1, 2, 4, 5), 25,
                 tryit=('question 24, 2023-24 paper', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf')),
        sectionb('b-chem-beer', 'Beer-Lambert', (0, 6),
                 notes(CH + '11', 7, 8), 20),
        sectionb('b-chem-coord', 'Reaction coordinate diagram', (6, 0),
                 notes(CH + '05', 14) + notes(CH + '07', 11, 12), 15,
                 tryit=('question 25, 2023-24 paper', '247a89797d/bio-4117y-biological-chemistry-2023-24.pdf')),
    ],
    'topics': [
        topic('chem-reactions', 'Reactions and stoichiometry', (2, 4),
              notes(CH + '05', 1, 2, 7, 8, 13), c + 'chemical-reactions-in-biology'),
        topic('chem-acids', 'Acids, pH and ionisation', (3, 3),
              notes(CH + '08', 5, 6, 12, 13), c + 'acids-and-bases'),
        topic('chem-structure', 'Hydrogen bonds, hybridisation, double bonds', (3, 2),
              notes(CH + '03', 1, 2, 3, 4, 5), c + 'molecular-structure'),
        topic('chem-physical', 'ΔG, ΔH and ΔS', (3, 2),
              notes(CH + '06', 9, 12, 13, 14), c + 'basic-principles-of-physical-chemistry'),
        topic('chem-atomic', 'Valency and electron configuration', (2, 2),
              notes(CH + '02', 2, 3), missing='The atomic structure lecture itself (Lecture 1) is not in the notes. These two pages cover what was asked.'),
        topic('chem-spec1', 'Absorbance and light', (2, 2),
              notes(CH + '11', 2, 7), c + 'biological-spectroscopy-i'),
        topic('chem-bonding', 'Ionic, covalent, electronegativity', (2, 1),
              notes(CH + '02', 5, 6, 8, 9), c + 'how-atoms-form-molecules'),
        topic('chem-buffers', 'Making a buffer', (1, 1),
              notes(CH + '09', 3, 6, 10), c + 'buffers'),
        topic('chem-redox', 'Strongest and weakest reductant', (1, 1),
              notes(CH + '10', 2, 5), c + 'redox-chemistry'),
        topic('chem-dilution', 'Dilutions', (1, 1),
              notes(MB, 3, 4)),
        topic('chem-equilibria', 'Shifting an equilibrium', (0, 1),
              notes(CH + '07', 6), c + 'chemical-energy-and-equilibria'),
    ],
    'unseen': ['Fluorescence, Jablonski diagrams and FRET (Spectroscopy II)', 'Free radicals', 'Hess\'s law and calorimetry',
               'Reaction orders', 'Naming alkanes, sugars and lipids'],
    'extra': ['chem-mock-1', 'chem-mock-2'],
}

GEN = {
    'id': 'gen', 'code': 'BIO-4018A', 'title': 'Molecular Biology and Genetics', 'short': 'Genetics', 'weight': 50,
    'format': 'In person, handwritten, 2 hours. 25 MCQs (50 marks) and two 25-mark problems. No notes. Be there 30 minutes early.',
    'years': ['Jan 2023', '2024', 'Jan 2025', 'Jan 2026'],
    'past': [
        past('past-gen-2223', 'January 2022-23', 'c171ed6289/bio-4018a-molecular-biology-and-genetics-2022-23.pdf', 'learn', 120),
        past('past-gen-2324', '2023-24', '89252b6eda/bio-4018a-molecular-biology-and-genetics-jan-2023-24.pdf', 'learn', 120,
             'UEA lists it as January. The cover says May-June. Same module, same exam.'),
        past('past-gen-2425', 'January 2024-25', '2b8e8ed630/bio-4018a-molecular-biology-and-genetics-2024-25.pdf', 'final', 120),
        past('past-gen-2526', 'January 2025-26', '1ffc4c64c8/bio-4018a-molecular-biology-and-genetics-2025-6.pdf', 'final', 120,
             'The distance question says pr and b, but the data is for pr and c. It looks like a typo.'),
    ],
    'toget': 'Every year UEA has published is here. Blackboard also has January 2020-21 and the module\'s own Mock Exam Version 2, which comes with answers.',
    'sectionB': [
        sectionb('b-gen-cross', 'Crosses, linkage and map distance', (0, 25, 25, 25),
                 notes(GN + '17', 2, 4) + notes(GN + '18', 1, 4) + notes(GN + '20', 2, 5, 6) + notes(GN + '21', 3) + notes(GN + '22', 4, 5), 75,
                 tryit=('the corn cross in Section B, 2023-24 paper', '89252b6eda/bio-4018a-molecular-biology-and-genetics-jan-2023-24.pdf')),
        sectionb('b-gen-operon', 'Operon mutants', (0, 25, 25, 25),
                 notes(GN + '06', 5, 6, 7, 8, 9), 60,
                 missing='trp and ara are not in your notes, only lac. The last two steps here explain them.',
                 tryit=('the trp operon question in Section B, 2023-24 paper', '89252b6eda/bio-4018a-molecular-biology-and-genetics-jan-2023-24.pdf')),
        sectionb('b-gen-transform', 'Transformation efficiency', (25, 0, 0, 0),
                 notes(GP + '03', 3, 4) + notes(MB, 3), 30,
                 tryit=('the transformation question in Section B, 2022-23 paper', 'c171ed6289/bio-4018a-molecular-biology-and-genetics-2022-23.pdf')),
        sectionb('b-gen-pcr', 'PCR amplification and primers', (25, 0, 0, 0),
                 notes(GN + '10', 5, 6), 30,
                 tryit=('the PCR question in Section B, 2022-23 paper', 'c171ed6289/bio-4018a-molecular-biology-and-genetics-2022-23.pdf')),
    ],
    'topics': [
        topic('gen-l5', 'Reading the code', (2, 4, 3, 3),
              notes(GN + '05', 3, 6, 8, 10) + notes(GN + '07', 4, 5), g + 'the-genetic-code', ('gen-l5',)),
        topic('gen-l12', 'Chromosomes and genomes', (2, 3, 3, 3),
              notes(GN + '12', 3, 5, 6, 7, 8) + notes(GN + '25', 6), g + 'chromosomes-and-genomes-lectures-12-to-14', ('gen-l12',)),
        topic('gen-l8', 'Restriction enzymes, plasmids, cloning', (3, 1, 2, 3),
              notes(GN + '08', 2, 3, 4, 7, 9) + notes(GP + '02', 4), g + 'plasmids-and-recombinant-dna-lecture-8', ('gen-l8', 'dat-7'),
              missing='BioBricks (2026) and colony hybridisation (2023) are not in the notes.'),
        topic('gen-l2', 'DNA structure', (2, 2, 2, 2),
              notes(GN + '02', 1, 2, 4), g + 'structure-of-dna-and-rna', ('gen-l2',)),
        topic('gen-l3', 'DNA replication in E. coli', (2, 2, 1, 2),
              notes(GN + '03', 5, 7, 8, 9), g + 'dna-replication', ('gen-l3',)),
        topic('gen-l24', 'Inherited disease', (2, 2, 3, 1),
              notes(GN + '24', 1, 3, 4, 6) + notes(GN + '17', 6), g + 'human-genetic-diseases-i-lecture-24'),
        topic('gen-l18', 'Two-gene crosses', (1, 3, 1, 3),
              notes(GN + '18', 1, 2, 4, 5), g + 'mendelian-inheritance-independent-assortment-lecture-18'),
        topic('gen-l16', 'Mitosis and meiosis', (2, 2, 3, 1),
              notes(GN + '16', 2, 3, 4, 5), g + 'chromosomes-and-cell-division-lecture-16'),
        topic('gen-l10', 'PCR', (1, 1, 2, 2),
              notes(GN + '10', 2, 3, 4, 5, 8), g + 'polymerase-chain-reaction-lecture-10', ('gen-l10',)),
        topic('gen-l20', 'Linkage', (2, 1, 2, 1),
              notes(GN + '20', 2, 3, 5), g + 'linkage-and-mapping-part-1-lecture-20'),
        topic('gen-l1', 'Proof that DNA is the genetic material', (1, 2, 1, 1),
              notes(GN + '01', 2, 4), g + 'heredity-and-dna', ('gen-l1',)),
        topic('gen-l6', 'mRNA in eukaryotes', (1, 1, 1, 1),
              notes(GN + '06', 12, 13), g + 'transcription-lecture-6', ('gen-l6',)),
        topic('gen-l17', 'One-gene crosses', (2, 1, 0, 0),
              notes(GN + '17', 3, 4), g + 'mendelian-inheritance-allelic-segregation-lecture-17'),
        topic('gen-l15', 'DNA damage', (1, 0, 1, 1),
              notes(GN + '15', 3), g + 'dna-damage-and-repair-lecture-15', ('gen-l15',)),
        topic('gen-l11', 'Sequencing', (1, 0, 0, 0),
              notes(GN + '11', 7, 8), g + 'dna-sequencing-lecture-11', ('gen-l11',)),
        topic('gen-l25', 'CRISPR', (0, 0, 0, 1),
              notes(GN + '25', 7)),
    ],
    'unseen': ['Epigenetics (Lecture 23)', 'GWAS and complex disease', 'DNA concentration practical', 'Interference and coincidence',
               'Repair pathways in detail'],
    'extra': [],
}

BIO = {
    'id': 'bio', 'code': 'BIO-4012Y', 'title': 'Introduction to Biomedicine', 'short': 'Biomedicine', 'weight': 25,
    'format': 'Online on Blackboard, 2 hours. 25 MCQs (50 marks) and one data interpretation (50 marks).',
    'years': ['Jan 2023', '2024'],
    'past': [
        past('past-bio-2223', 'January 2022-23', 'b10be20561/bio-4012y-introduction-to-biomedicine-jan-2022-23.pdf', 'learn', 100),
        past('past-bio-2324', '2023-24', '38184fb5c1/bio-4012y-introduction-to-biomedicine-jan-2023-24.pdf', 'final', 100,
             'UEA lists it as January. The cover says August. Same semester 1 content.'),
    ],
    'toget': 'UEA has not published 2024-25 or 2025-26. Blackboard has "EXAM PRACTICE SEM1", a revision questions document, Mark\'s practice questions and the FM2 model answer.',
    'sectionB': [
        sectionb('b-bio-four', 'The four-part answer, for every figure', (40, 32),
                 notes(BT + '20', 2, 3, 4) + notes(BT + '15', 3) + notes(BT + '13', 6) + notes(BT + '14', 3, 5) + notes(BT + '12', 4), 90,
                 tryit=('the figures in Section B, 2022-23 paper', 'b10be20561/bio-4012y-introduction-to-biomedicine-jan-2022-23.pdf')),
        sectionb('b-bio-overall', 'Overall conclusion, criticism, design an experiment', (10, 18),
                 notes(BL + '03', 9, 10) + notes(BT + '14', 6), 35,
                 missing='The experimental design lecture (Lab Techniques 10) is not in the notes. It only exists as a recording.',
                 tryit=('the last two parts of Section B, 2022-23 paper', 'b10be20561/bio-4012y-introduction-to-biomedicine-jan-2022-23.pdf')),
    ],
    'topics': [
        topic('bio-stem', 'Stem cells', (4, 4),
              notes(BL + '03', 1, 2, 3, 5), b + 'stem-cells'),
        topic('bio-infect', 'Infection and vaccines', (3, 3),
              notes(BL + '02', 1, 9, 10, 11), b + 'infectious-diseases-and-vaccinations'),
        topic('bio-micro', 'Microbiome', (3, 3),
              notes(BL + '04', 4, 7, 8, 9), b + 'microbiome-and-human-disease'),
        topic('bio-amr', 'Antibiotics', (2, 2),
              notes(BL + '05', 1, 2), b + 'antimicrobial-resistance'),
        topic('bio-cancer', 'Cancer', (2, 2),
              notes(BL + '06', 2, 5, 7), b + 'will-we-ever-cure-cancer'),
        topic('bio-ageing', 'Ageing', (2, 2),
              notes(BL + '09', 2, 4, 6), b + 'the-biology-of-healthy-ageing'),
        topic('bio-obesity', 'Obesity and GLP-1', (2, 2),
              notes(BL + '10', 1, 4, 5), b + 'obesity-and-glp-1-mimetics'),
        topic('bio-lab7', 'Proteins: which technique', (2, 2),
              notes(BT + '17', 3, 5, 6) + notes(BT + '18', 5), b + 'protein-detection-western-ip-and-elisa-lab-techniques-7'),
        topic('bio-lab3', 'Immunofluorescence', (1, 1),
              notes(BT + '13', 6), b + 'light-microscopy-lab-techniques-3'),
        topic('bio-lab4', 'Flow cytometry and FACS', (1, 1),
              notes(BT + '14', 1, 2, 3), b + 'flow-cytometry-and-facs-lab-techniques-4'),
        topic('bio-lab5', 'Thousands of genes at once', (1, 1),
              notes(BT + '15', 4, 5), b + 'gene-and-gene-expression-analysis-lab-techniques-5'),
        topic('bio-lab6', 'Getting DNA or RNA into cells', (1, 1),
              notes(BT + '16', 1, 2), b + 'genetic-manipulation-and-gene-therapy-lab-techniques-6'),
        topic('bio-pm', 'Genomic medicine', (1, 1),
              notes(BL + '07', 3, 5), b + 'personalised-medicine-from-bases-to-bed'),
    ],
    'unseen': ['Mediterranean diet, omega-3, vitamin A and GM', 'NMR', 'Bradford Hill and study design', 'The introductory lecture',
               'Skin and tissue homeostasis. The brief names tissue homeostasis, so skim these slides once: they are on Blackboard, not in the notes'],
    'extra': [],
}

EXAMS = [CHEM, GEN, BIO]
MCQS = {'chem': 20, 'gen': 25, 'bio': 25}
tot = {'learn': 0, 'final': 0}
for e in EXAMS:
    n = len(e['past'])
    assert len(e['years']) == n
    for t in e['topics']:
        assert len(t['asked']) == n and sum(t['asked']), t['id']
    for t in e['sectionB']:
        assert len(t['marks']) == n, t['id']
    # every MCQ of every paper belongs to exactly one topic
    for i in range(n):
        got = sum(t['asked'][i] for t in e['topics'])
        assert got == MCQS[e['id']], (e['id'], e['years'][i], got)
    e['topics'].sort(key=lambda t: -sum(t['asked']))
    e['extra'] = [{'id': p, 'title': practice[p]} for p in e['extra']]
    learn = sum(s['est'] for t in e['topics'] + e['sectionB'] for s in t['steps'])
    learn += sum(s['est'] for p in e['past'] if p['phase'] == 'learn' for s in p['steps'])
    final = sum(s['est'] for p in e['past'] if p['phase'] == 'final' for s in p['steps'])
    tot['learn'] += learn
    tot['final'] += final
    print(f"{e['code']}  {len(e['sectionB'])} Section B  {len(e['topics'])} topics  {n} papers  {learn/60:.1f} h + {final/60:.1f} h final week")
print(f"TOTAL {tot['learn']/60:.1f} h, then {tot['final']/60:.1f} h")

json.dump({
    '_about': 'The January exam progress tracker, built by tools/make_prep.py from UEA\'s January papers.',
    'built': '2026-12-26',
    'window': {'from': '2027-01-11', 'to': '2027-01-22'},
    'dailyCapMins': 240,
    'exams': EXAMS,
}, open(D('prep.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
