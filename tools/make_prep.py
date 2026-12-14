#!/usr/bin/env python3
"""Build data/prep.json: the January exam progress tracker's topic list.

Usage:  python3 tools/make_prep.py

The tracker is driven by data, not by hand-written HTML, so it can be rebuilt whenever notes,
flashcard decks or exam papers change. Everything here comes from three places:

  * data/cards.json  - the decks, their hub note and how many cards each holds
  * data/vault.json  - how many notes sit under each hub (sets the reading estimate)
  * data/exams.json  - the practice papers and their mark totals

plus the exam structure read off the assessment briefs on Blackboard (14 Dec 2026), which is
written out below because Blackboard has no machine-readable form of it.

A topic with `gap` set has no notes in the vault yet: it is still examinable, so it stays in the
list and shows as a gap rather than being quietly dropped.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)

cards = json.load(open(D('cards.json'), encoding='utf-8'))
vault = json.load(open(D('vault.json'), encoding='utf-8'))
exams = json.load(open(D('exams.json'), encoding='utf-8'))

deck_by_id = {d['id']: d for d in cards['decks']}
count = {}
for c in cards['cards']:
    count[c['deck']] = count.get(c['deck'], 0) + 1

paper = {}
for s in exams['subjects']:
    for p in s['papers']:
        paper[p['id']] = {'id': p['id'], 'title': p['title'], 'marks': p.get('marks') or 0}


def notes_under(hub):
    """How many notes sit in the same folder as this hub note.

    A deck whose hub is a key term (02 Key Terms/...) has no lecture folder of its own, so it
    would otherwise count the whole key-term directory. Those get a nominal 8.
    """
    if not hub:
        return 0
    if hub.startswith('02 Key Terms/'):
        return 8
    folder = hub.rsplit('/', 1)[0] + '/'
    return min(20, sum(1 for k in vault['notes'] if k.startswith(folder)))


def questions_note(name):
    """The '<name> questions' note for a deck, where one was written."""
    want = (name or '').strip().lower() + ' questions'
    for k in vault['notes']:
        if k.split('/')[-1].lower() == want:
            return k
    return None


def topic(tid, title, lecture, deck=None, papers=(), focus='', gap=False, hub=None, est_read=None):
    d = deck_by_id.get(deck) if deck else None
    h = hub or (d or {}).get('hub')
    n = notes_under(h)
    cds = count.get(deck, 0) if deck else 0
    # reading: about 4 minutes a note. recall: about 20 seconds a card, twice over.
    read = est_read if est_read is not None else max(10, n * 3)
    recall = max(5, round(cds * 0.5))
    marks = sum(paper[p]['marks'] for p in papers if p in paper)
    drill = max(15, round(marks * 1.4)) if marks else 25
    out = {
        'id': tid, 'title': title, 'lecture': lecture, 'focus': focus,
        'hub': h, 'deck': deck, 'cards': cds, 'notes': n,
        'questions': questions_note((d or {}).get('name')) if d else None,
        'papers': [p for p in papers if p in paper],
        'steps': [
            {'k': 'read', 'label': 'Notes read', 'est': read},
            {'k': 'recall', 'label': 'Flashcards to 100%', 'est': recall},
            {'k': 'drill', 'label': 'Questions done', 'est': drill},
            {'k': 'fix', 'label': 'Wrong ones redone', 'est': 15},
        ],
    }
    if gap:
        out['gap'] = gap
    return out


CHEM = [
    topic('chem-atomic', 'Atomic structure and the periodic table', 'Lecture 1',
          focus='Nature of atomic structure; electron configuration; periodicity. Named directly in the exam learning outcomes.',
          gap='No notes in the vault yet. Work from the slides until they are written.', est_read=45),
    topic('chem-bonding', 'How atoms form molecules', 'Lecture 2', 'biological-chemistry-how-atoms-form-molecules',
          focus='Molecular bonding, and how intramolecular bonding sets molecular shape and higher-order structure.'),
    topic('chem-structure', 'Molecular structure', 'Lecture 3', 'biological-chemistry-molecular-structure',
          focus='Polarity, water, carbon. Shape as a consequence of bonding.'),
    topic('chem-groups', 'Organic compounds and functional groups', 'Lecture 4', 'biological-chemistry-functional-groups-in-biology',
          focus='Hydrocarbons and the functional groups. Recognising them on sight is MCQ bread and butter.'),
    topic('chem-reactions', 'Common types of reaction in biology', 'Lecture 5', 'biological-chemistry-chemical-reactions-in-biology',
          focus='The main reaction classes, and the factors that influence rate.'),
    topic('chem-physical', 'Physical chemistry', 'Lecture 6', 'biological-chemistry-basic-principles-of-physical-chemistry',
          focus='Enthalpy and entropy, and how energy change sets direction and extent.'),
    topic('chem-equilibria', 'Chemical energy and equilibria I and II', 'Lectures 7 and 8', 'biological-chemistry-chemical-energy-and-equilibria',
          papers=('oq-chem-1',),
          focus='Chemical equilibria and what shifts them. Gibbs energy. Heavy Section B territory.'),
    topic('chem-acids', 'Acid-base equilibria I and II', 'Lectures 9 and 10', 'biological-chemistry-acids-and-bases',
          focus='Acids and bases in biological systems. Ka, pKa, weak acid calculations.'),
    topic('chem-buffers', 'pH and buffers', 'Lecture 11', 'biological-chemistry-buffers',
          focus='Buffers in homeostasis and in the lab. Henderson-Hasselbalch is a near-certain Section B question.'),
    topic('chem-redox', 'Redox and equilibria I and II', 'Lectures 12 and 13', 'biological-chemistry-redox-chemistry',
          focus='Identify oxidised and reduced forms; relate electron transfer to energy change. Nernst and cell potentials.'),
    topic('chem-spec1', 'Biological spectroscopy I', 'Lecture 14', 'biological-chemistry-biological-spectroscopy-i',
          focus='Principles. Beer-Lambert is the single most likely calculation in the paper.'),
    topic('chem-spec2', 'Biological spectroscopy II', 'Lecture 15', 'biological-chemistry-biological-spectroscopy-ii',
          focus='Applications in the life sciences: fluorescence, CD, Stokes shift.'),
    topic('chem-molecules', 'Molecules of life', 'Supporting', 'biological-chemistry-molecules-of-life',
          focus='Skeletal formulae, carbohydrates, amino acids. Underpins the functional-group questions.'),
]

GEN = [
    topic('gen-l1', 'Heredity and DNA', 'Lecture 1', 'molecular-biology-and-genetics-heredity-and-dna', ('gen-l1',),
          focus='DNA as the hereditary material, the experiments that proved it, transformation.'),
    topic('gen-l2', 'Structure of DNA and RNA', 'Lecture 2', 'molecular-biology-and-genetics-structure-of-dna-and-rna', ('gen-l2',),
          focus='DNA and RNA structure; the three main RNA types and their functions.'),
    topic('gen-l3', 'DNA replication', 'Lecture 3', 'molecular-biology-and-genetics-dna-replication', ('gen-l3',),
          focus='Semi-conservative and the Meselson-Stahl proof; semi-discontinuous and bidirectional; the E. coli enzymes and their roles; eukaryotic differences.'),
    topic('gen-l5', 'The genetic code', 'Lecture 5', 'molecular-biology-and-genetics-the-genetic-code', ('gen-l5',),
          focus='Central Dogma; triplet, redundant, comma-less, non-overlapping; start and stop codons.'),
    topic('gen-l6', 'Transcription', 'Lecture 6', 'molecular-biology-and-genetics-transcription-lecture-6', ('gen-l6',),
          focus='RNA polymerase, promoters, template versus coding strand, capping, tailing, splicing, alternative splicing.'),
    topic('gen-l7', 'Translation', 'Lecture 7', 'molecular-biology-and-genetics-translation-lecture-7', ('gen-l7',),
          focus='Ribosomes and peptide bonds; aminoacyl tRNA synthetases; codon-anticodon pairing.'),
    topic('gen-l8', 'Plasmids and recombinant DNA', 'Lecture 9', 'molecular-biology-and-genetics-plasmids-and-recombinant-dna-lecture-8', ('gen-l8',),
          focus='Vectors, restriction enzymes, ligation, selection. No published learning outcomes, so the slides are the spec.'),
    topic('gen-l10', 'Polymerase chain reaction', 'Lecture 10', 'molecular-biology-and-genetics-polymerase-chain-reaction-lecture-10', ('gen-l10',),
          focus='The cycle, primer design and Tm, variants. Tm calculations have come up in practice questions.'),
    topic('gen-l11', 'DNA sequencing', 'Lecture 11', 'molecular-biology-and-genetics-dna-sequencing-lecture-11', ('gen-l11',),
          focus='Sanger and next-generation sequencing; reading a trace.'),
    topic('gen-l12', 'Chromosomes and genomes', 'Lectures 12 to 14', 'molecular-biology-and-genetics-chromosomes-and-genomes-lectures-12-to-14', ('gen-l12',),
          focus='Prokaryotic and eukaryotic chromosome structure; ploidy, autosomes, sex chromosomes; sex determination; dosage compensation; mutation and variation.'),
    topic('gen-l15', 'DNA damage and repair', 'Lecture 15', 'molecular-biology-and-genetics-dna-damage-and-repair-lecture-15', ('gen-l15',),
          focus='UV and pyrimidine dimers, polymerase slippage, mismatch and nucleotide excision repair. Well represented in practice questions.'),
    topic('gen-l16', 'Chromosomes and cell division', 'Lecture 16', 'molecular-biology-and-genetics-chromosomes-and-cell-division-lecture-16',
          focus='Mitosis versus meiosis, the stages of each, crossing over and genetic diversity.'),
    topic('gen-l17', 'Mendelian inheritance: allelic segregation', 'Lecture 17', 'molecular-biology-and-genetics-mendelian-inheritance-allelic-segregation-lecture-17',
          focus='Alleles, genotype, phenotype, dominance, zygosity; ratios in simple crosses.'),
    topic('gen-l18', 'Mendelian inheritance: independent assortment', 'Lecture 18', 'molecular-biology-and-genetics-mendelian-inheritance-independent-assortment-lecture-18',
          focus='Independent assortment, and probability to calculate expected ratios. Prime Section B material.'),
    topic('gen-l20', 'Linkage and mapping, part 1', 'Lecture 20', 'molecular-biology-and-genetics-linkage-and-mapping-part-1-lecture-20',
          focus='Linkage, modified Mendelian ratios, incomplete linkage from crossing over, map distance.'),
    topic('gen-l21', 'Linkage and mapping, part 2', 'Lecture 21', 'molecular-biology-and-genetics-linkage-and-mapping-part-2-lecture-21',
          focus='Three-point mapping in experimental crosses. The most likely 25-mark Section B question in the paper.'),
    topic('gen-l22', 'Review of cell division and genetics', 'Lecture 22', 'molecular-biology-and-genetics-interactive-review-of-cell-division-and-genetics-lecture-22',
          focus='Use it as a checkpoint once 16 to 21 are done.'),
    topic('gen-l23', 'Epigenetics', 'Lecture 23', 'molecular-biology-and-genetics-epigenetics-lecture-23',
          focus='Methylation, imprinting, X inactivation. No published learning outcomes.'),
    topic('gen-l24', 'Human genetic diseases I', 'Lecture 24', 'molecular-biology-and-genetics-human-genetic-diseases-i-lecture-24',
          focus='Single-gene disease, inheritance patterns, pedigrees. No published learning outcomes.'),
    topic('gen-l25', 'Complex and chromosomal disease', 'Lecture 25', 'molecular-biology-and-genetics-complex-and-chromosomal-disease-lecture-25',
          focus='Aneuploidy, structural abnormalities, multifactorial disease. No published learning outcomes.'),
    topic('gen-pr1', 'Practical: DNA concentration', 'Practical 1', 'molecular-biology-and-genetics-dna-concentration-practical', ('gen-pr',),
          focus='Spectrophotometry, A260, purity ratios. Numerical, so Section B relevant.'),
    topic('gen-pr2', 'Practical: restriction mapping', 'Practical 2', 'molecular-biology-and-genetics-restriction-mapping-practical', ('dat-7',),
          focus='Reading a gel and building a map. Appears in the data-analysis papers.'),
    topic('gen-pr3', 'Practical: transformation', 'Practical 3', 'molecular-biology-and-genetics-transformation-practical',
          focus='Transformation efficiency calculations.'),
    topic('gen-pr4', 'Practical: linkage analysis', 'Practical 4', 'molecular-biology-and-genetics-linkage-analysis-practical',
          focus='The practical that feeds straight into three-point mapping questions.'),
]

BIO = [
    topic('bio-intro', 'Introductory lecture', 'Grand challenges 1', 'introduction-to-biomedicine-introductory-lecture',
          focus='What the grand challenges are. Learning outcome 1 asks you to state them.'),
    topic('bio-infect', 'Infectious diseases and vaccinations', 'Grand challenges 2', 'introduction-to-biomedicine-infectious-diseases-and-vaccinations',
          focus='Pathogenesis and prevention.'),
    topic('bio-amr', 'Antibiotic resistance', 'Grand challenges 3', 'introduction-to-biomedicine-antimicrobial-resistance',
          focus='Resistance mechanisms and their spread.'),
    topic('bio-micro', 'The human microbiome and health', 'Grand challenges 4', 'introduction-to-biomedicine-microbiome-and-human-disease',
          focus='Microbiome in health and disease.'),
    topic('bio-stem', 'Stem cells and biomedical engineering', 'Grand challenges 5', 'introduction-to-biomedicine-stem-cells',
          focus='Potency, sources, regenerative medicine.'),
    topic('bio-cancer', 'Will we ever cure cancer?', 'Grand challenges 6', 'introduction-to-biomedicine-will-we-ever-cure-cancer',
          focus='Hallmarks, treatment approaches, why cure is hard.'),
    topic('bio-pm', 'Personalised medicine', 'Grand challenges 7', 'introduction-to-biomedicine-personalised-medicine-from-bases-to-bed',
          focus='Exploiting the human genome, from bases to bed.'),
    topic('bio-nutrition', 'Nutrition, health and disease', 'Grand challenges 8', 'introduction-to-biomedicine-nutrition-diet-and-health',
          focus='Diet as a driver of disease.'),
    topic('bio-ageing', 'Ageing and degenerative disease', 'Grand challenges 9', 'introduction-to-biomedicine-the-biology-of-healthy-ageing',
          focus='Hallmarks of ageing, preventing age-related degeneration.'),
    topic('bio-obesity', 'Obesity and GLP-1 mimetics', 'Grand challenges 10', 'introduction-to-biomedicine-obesity-and-glp-1-mimetics',
          focus='Energy balance, GLP-1 pharmacology.'),
    topic('bio-skin', 'Skin and tissue homeostasis', 'Skin lectures 1 and 2',
          focus='Learning outcome 2 is tissue homeostasis, and these are the lectures that teach it. The single biggest hole in your notes.',
          gap='No notes in the vault. The slides are on Blackboard as Skin lecture 1 and 2.', est_read=60),
    topic('bio-lab1', 'Laboratory research and laboratory medicine', 'Lab techniques 1', 'introduction-to-biomedicine-introduction-to-laboratory-research-lab-techniques-1',
          focus='Bench to bedside; what a biomedical scientist does.'),
    topic('bio-lab2', 'Investigation of human disease: models and methods', 'Lab techniques 2', 'introduction-to-biomedicine-investigation-of-human-disease-lab-techniques-2',
          focus='Epidemiology, study design, Bradford Hill, model organisms. Learning outcome 4 lives here.'),
    topic('bio-lab3', 'Light microscopy', 'Lab techniques 3', 'introduction-to-biomedicine-light-microscopy-lab-techniques-3',
          focus='Resolution limit, staining, fluorescence. Microscopy images appear in Section B.'),
    topic('bio-lab4', 'Flow cytometry and FACS', 'Lab techniques 4', 'introduction-to-biomedicine-flow-cytometry-and-facs-lab-techniques-4',
          focus='Reading dot plots and gates. Directly examinable as data interpretation.'),
    topic('bio-ws1', 'Workshop 1: fluorescence imaging and FACS data', 'Workshop 1', 'introduction-to-biomedicine-workshop-1-fluorescence-imaging-and-facs-data',
          focus='The workshop that rehearses Section B. Do this one twice.'),
    topic('bio-lab5', 'Gene and gene expression analysis', 'Lab techniques 5', 'introduction-to-biomedicine-gene-and-gene-expression-analysis-lab-techniques-5',
          focus='PCR, RT-PCR, microarrays, RNAseq, in situ hybridisation.'),
    topic('bio-lab6', 'Genetic manipulation and gene therapy', 'Lab techniques 6', 'introduction-to-biomedicine-genetic-manipulation-and-gene-therapy-lab-techniques-6',
          focus='Transfection, transduction, silencing, therapy.'),
    topic('bio-ws2', 'Workshop 2: gene expression data analysis', 'Workshop 2',
          focus='The second Section B rehearsal, and the workshop the brief names as linked to the exam.',
          gap='No notes in the vault. Workshop materials are on Blackboard.', est_read=45),
    topic('bio-lab7', 'Protein detection: western, IP and ELISA', 'Lab techniques 7', 'introduction-to-biomedicine-protein-detection-western-ip-and-elisa-lab-techniques-7',
          focus='Blots and ELISA plates are classic Section B figures.'),
    topic('bio-lab8', 'Protein detection: mass spectrometry and proteomics', 'Lab techniques 8', 'introduction-to-biomedicine-protein-detection-mass-spectrometry-and-proteomics-lab-techniques-8',
          focus='Spectra, workflows, quantification.'),
    topic('bio-lab9', 'Protein detection: NMR spectroscopy', 'Lab techniques 9', 'introduction-to-biomedicine-nuclear-magnetic-resonance-spectroscopy-lab-techniques-9',
          focus='Principles and what NMR tells you about a protein.'),
    topic('bio-lab10', 'Experimental design and interpretation', 'Lab techniques 10',
          focus='The spine of Section B: aim, approach, result, conclusion. Everything else in the paper is scored through this.',
          gap='No slides on Blackboard. The content exists only in the lecture recording, so watch it and write it up.', est_read=60),
    topic('bio-sem', 'Seminars: from bench to bedside', 'Seminars 1 and 2', 'introduction-to-biomedicine-from-bench-to-bedside-seminar-1',
          focus='Experimental models and how research reaches patients. Supports learning outcome 4.'),
]

EXAMS = [
    {
        'id': 'chem', 'code': 'BIO-4017Y', 'title': 'Biological Chemistry', 'short': 'Chemistry',
        'weight': 35, 'mode': 'In person, handwritten', 'minutes': 120,
        'sections': [
            {'name': 'Section A', 'marks': 50, 'what': '20 MCQs at 2.5 marks. Reasoning and calculation, not recall. Same style as the Autumn mini quizzes.'},
            {'name': 'Section B', 'marks': 50, 'what': '5 short-answer analytical questions. Full working, equations written out, units attached, or the marks go.'},
        ],
        'provided': 'An equation list is given in the exam.',
        'topics': CHEM,
        'papers': ['chem-mock-1', 'chem-mock-2', 'oq-chem-1'],
        'transfer': {'papers': ['maths-book-3', 'maths-book-2'], 'why': 'Logs, pH, dilutions and molarity from the maths workbooks are the same arithmetic Section B wants.'},
    },
    {
        'id': 'gen', 'code': 'BIO-4018A', 'title': 'Molecular Biology and Genetics', 'short': 'Genetics',
        'weight': 50, 'mode': 'In person, handwritten', 'minutes': 120,
        'sections': [
            {'name': 'Section A', 'marks': 50, 'what': '25 MCQs at 2 marks, on an answer grid. The brief says most will not be simple recall.'},
            {'name': 'Section B', 'marks': 50, 'what': 'Two analytical questions at 25 marks each, with short numerical answers. Crosses, mapping, probability.'},
        ],
        'provided': 'No notes permitted. No references needed.',
        'topics': GEN,
        'papers': ['gen-l1', 'gen-l2', 'gen-l3', 'gen-l5', 'gen-l6', 'gen-l7', 'gen-l8', 'gen-l10',
                   'gen-l11', 'gen-l12', 'gen-l15', 'gen-pr', 'oq-gen-1',
                   'dat-ex', 'dat-1', 'dat-2', 'dat-3', 'dat-4', 'dat-5', 'dat-6', 'dat-7'],
    },
    {
        'id': 'bio', 'code': 'BIO-4012Y', 'title': 'Introduction to Biomedicine', 'short': 'Biomedicine',
        'weight': 25, 'mode': 'Online, on Blackboard', 'minutes': 120,
        'sections': [
            {'name': 'Section A', 'marks': 50, 'what': '25 MCQs, five options, one correct, 2 marks each.'},
            {'name': 'Section B', 'marks': 50, 'what': 'Data interpretation. For each part of an unseen study: (i) aim, (ii) method, (iii) results, (iv) conclusion. That four-part shape is the mark scheme.'},
        ],
        'provided': 'Typed answers: a standard font such as Aptos, 11 pt minimum.',
        'topics': BIO,
        'papers': [],
    },
]

out = {
    '_about': 'The January exam progress tracker. Built by tools/make_prep.py from cards.json, '
              'vault.json and exams.json, plus the exam structure from the Blackboard assessment briefs.',
    'built': '2026-12-14',
    'start': '2026-12-14',
    'window': {'from': '2027-01-11', 'to': '2027-01-22',
               'note': 'UEA January assessment period. Individual exam dates were not published on eVision as of 14 Dec.'},
    'dailyCapMins': 240,
    'exams': EXAMS,
    'papers': paper,
}

with open(D('prep.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

tot = 0
for e in EXAMS:
    sub = sum(s['est'] for t in e['topics'] for s in t['steps'])
    gaps = sum(1 for t in e['topics'] if t.get('gap'))
    tot += sub
    print(f"{e['code']:>10}  {len(e['topics']):>2} topics  {sub/60:5.1f} h  {gaps} gaps  {len(e['papers'])} papers")
print(f"{'TOTAL':>10}  {tot/60:.1f} hours of tracked work")
