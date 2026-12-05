#!/usr/bin/env python3
"""Génère les données inlinées de panels_radiant.html (exécuté une fois — on édite ensuite le HTML).

Entrée : hgnc_complete_set.txt (HGNC, non versionné) :
  https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt
Sortie : panel_data.js (sur stdout) — GENES (référentiel symbole→Ensembl des gènes codants
approuvés, pour la modale de téléversement) et PANELS (panels de démonstration + historique).

Usage : python3 build_data.py hgnc_complete_set.txt > /tmp/panel_data.js
"""
import csv
import json
import sys

hgnc = sys.argv[1]
ref, prev = {}, {}
with open(hgnc, newline='') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        if r['status'] != 'Approved' or not r['ensembl_gene_id']:
            continue
        if r['locus_group'] != 'protein-coding gene':
            continue
        ref[r['symbol']] = r['ensembl_gene_id']
        for p in filter(None, r['prev_symbol'].split('|')):
            prev.setdefault(p, r['symbol'])


def genes(s):
    out = []
    for g in s.split():
        g = prev.get(g, g) if g not in ref else g
        if g not in ref:
            sys.stderr.write(f'inconnu : {g}\n')
            continue
        if g not in out:
            out.append(g)
    return out


DYSM = genes("""DMD CAPN3 DYSF SGCA SGCB SGCG SGCD FKRP FKTN POMT1 POMT2 POMGNT1 LARGE1 CRPPA
TRAPPC11 GMPPB DAG1 ANO5 LMNA EMD FHL1 SYNE1 SYNE2 TCAP TRIM32 CAV3 DNAJB6 HNRNPDL TNPO3 TTN
COL6A1 COL6A2 COL6A3 LAMA2 SELENON POGLUT1 PLEC SMCHD1 PABPN1 MYOT DES CRYAB FLNC BAG3 LDB3
VCP HNRNPA2B1 MATR3 TIA1 GAA CHKB LIMS2 POPDC3 POPDC1""")
MYOC = genes("""ACTA1 NEB TPM2 TPM3 TNNT1 KBTBD13 KLHL40 KLHL41 LMOD3 CFL2 MYPN RYR1 SELENON
MTM1 DNM2 BIN1 CCDC78 MEGF10 TTN MYH2 MYH7 STAC3 CACNA1S SPEG HACD1 MAP3K20 SCN4A MYL1 PYROXD1
MYO18B""")
MYAC = genes("""CHRNA1 CHRNB1 CHRND CHRNE CHRNG RAPSN DOK7 MUSK AGRN LRP4 COLQ CHAT SLC5A7
SLC18A3 GFPT1 DPAGT1 ALG2 ALG14 GMPPB SCN4A PREPL SYT2 VAMP1 SNAP25 MYO9A LAMB2 COL13A1 PLEC
UNC13A LAMA5""")
RHAB = genes("""RYR1 CACNA1S CPT2 LPIN1 PYGM PFKM PGAM2 PGK1 LDHA PHKA1 ACADVL HADHA HADHB
SLC22A5 ETFA ETFB ETFDH TANGO2 DMD ANO5 CAV3 FKRP CAPN3 AGL GBE1 ENO3 PGM1 OBSCN""")
HYPM = genes("RYR1 CACNA1S STAC3")
MMG = []
for g in DYSM + MYOC + MYAC + RHAB + genes("SMN1 IGHMBP2 POLG TK2 GNE MYH3 ANO5 VMA21 LAMP2"):
    if g not in MMG and g != 'OBSCN':   # retiré de MMG en v4 (voir l'historique)
        MMG.append(g)
MITN = genes("""POLG POLG2 TWNK TK2 DGUOK RRM2B SUCLA2 SUCLG1 MPV17 TYMP OPA1 MFN2 SURF1 SCO1
SCO2 COX10 COX15 NDUFS1 NDUFS2 NDUFS4 NDUFS7 NDUFS8 NDUFV1 NDUFV2 NDUFAF2 NDUFAF5 NUBPL
FOXRED1 ACAD9 SDHA SDHAF1 BCS1L TTC19 UQCRQ ATP5F1A TMEM70 PDHA1 PDHB DLAT DLD PDHX LRPPRC
TACO1 GFM1 TSFM TUFM MRPS16 MRPS22 AARS2 DARS2 EARS2 FARS2 RARS2 YARS2 MTO1 GTPBP3 TRMU ELAC2
SERAC1 FBXL4 COQ2 COQ4 COQ6 COQ8A COQ9 PDSS1 PDSS2 SLC25A4 AGK TAFAZZIN NFU1 BOLA3 LIAS LIPT1
ECHS1 HIBCH PNPT1 COA8 MTRFR""")
SCID = genes("""IL2RG JAK3 IL7R PTPRC CD3D CD3E CD247 CD3G RAG1 RAG2 DCLRE1C PRKDC LIG4 NHEJ1
ADA AK2 CORO1A RAC2 FOXN1 LAT ZAP70 LCK PNP CARD11 BCL10 MALT1 ORAI1 STIM1 IKBKB""")
NPC = genes("""ELANE HAX1 G6PC3 GFI1 CSF3R JAGN1 VPS45 WAS SBDS CXCR4 TAFAZZIN VPS13B CLPB
SRP54 SLC37A4 EFL1 DNAJC21 USB1 LAMTOR2 AP3B1""")
HLH = genes("""PRF1 UNC13D STX11 STXBP2 RAB27A LYST AP3B1 SH2D1A XIAP ITK CD27 CD70 MAGT1
CTPS1 RASGRP1 NLRC4 CDC42""")
EPIL = genes("""SCN1A SCN2A SCN8A SCN1B KCNQ2 KCNQ3 KCNA1 KCNT1 STXBP1 PCDH19 GABRA1 GABRG2
GABRB3 CHD2 DEPDC5 NPRL2 NPRL3 LGI1 PRRT2 SLC2A1 CHRNA4 CHRNB2 CHRNA2 CSTB EPM2A NHLRC1 KCNC1
SCARB2 PRICKLE1 TBC1D24 ALDH7A1 PNPO PLPBP SZT2 HCN1 CACNA1A""")
TUPED = genes("""TP53 RB1 WT1 NF1 NF2 DICER1 SMARCB1 SMARCA4 PTCH1 SUFU APC VHL RET MEN1 CDKN1C
PHOX2B ALK ELP1 BRCA2 PALB2 MLH1 MSH2 MSH6 PMS2 EPCAM TSC1 TSC2 CDKN2A SDHB SDHC SDHD SDHA BAP1
PTEN STK11 SMAD4 BMPR1A GPC3 BLM NBN DIS3L2 CBL PTPN11 HRAS TRIM28""")
TUHEM = genes("""RUNX1 GATA2 CEBPA ETV6 ANKRD26 DDX41 PAX5 IKZF1 TP53 SAMD9 SAMD9L SRP72 CBL
PTPN11 NF1 KRAS MLH1 MSH2 MSH6 PMS2 ATM NBN BLM FANCA FANCC FANCG SBDS ELANE TERT RTEL1 DKC1
MECOM ERCC6L2""")
EIDC = genes("""C1QA C1QB C1QC C1R C1S C2 C3 C4A C4B C5 C6 C7 C8A C8B C8G C9 CFB CFD CFH CFI
CFP SERPING1 MASP2 FCN3 CD46 CD55 CD59 THBD""")
ARYTH = genes("""KCNQ1 KCNH2 SCN5A KCNE1 KCNE2 KCNJ2 CACNA1C RYR2 CASQ2 CALM1 CALM2 CALM3 TRDN
TECRL ANK2 HCN4 GPD1L PKP2 DSP DSG2 DSC2 JUP TMEM43 LMNA PLN""")

A = ('Dr A. Bouchard', 'Dr M. Lavoie', 'J. Gagnon (bio-info)', 'Dr S. Pelletier')

# Historique : du plus ancien au plus récent. Chaque changement = (date, auteur, note, ajoutés, retirés).
# La liste finale est la liste courante ; les versions antérieures sont reconstruites à rebours.
P = [
 dict(code='MMG', fr='Maladies musculaires globales', en='Global muscle disorders',
      dfr="Panel élargi regroupant les dystrophies, myopathies congénitales, syndromes myasthéniques congénitaux et rhabdomyolyses. Utilisé lorsque le tableau clinique ne permet pas d'orienter vers un sous-groupe.",
      den='Broad panel combining muscular dystrophies, congenital myopathies, congenital myasthenic syndromes and rhabdomyolysis. Used when the clinical picture does not point to a specific subgroup.',
      genes=MMG,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], []),
            ('2024-03-07', A[1], 'Revue annuelle : ajout des gènes de myopathies distales (PanelApp Muscle v3.1).', ['POGLUT1', 'HNRNPDL', 'TNPO3', 'MYO18B'], ['MYH3']),
            ('2025-02-20', A[0], 'Ajout LIMS2, POPDC3, POPDC1 (dystrophies des ceintures récemment décrites).', ['LIMS2', 'POPDC3', 'POPDC1'], []),
            ('2025-10-02', A[3], 'Réintégration de MYH3 (arthrogryposes distales) ; retrait d\'OBSCN (preuves limitées).', ['MYH3'], ['OBSCN'])]),
 dict(code='DYSM', fr='Dystrophies musculaires', en='Muscular dystrophies',
      dfr='Dystrophies des ceintures, dystrophinopathies, dystrophies congénitales et myopathies myofibrillaires.',
      den='Limb-girdle dystrophies, dystrophinopathies, congenital dystrophies and myofibrillar myopathies.',
      genes=DYSM,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], []),
            ('2024-03-07', A[1], 'Revue annuelle (PanelApp Muscle v3.1).', ['POGLUT1', 'HNRNPDL', 'TNPO3'], []),
            ('2025-02-20', A[0], 'Ajout LIMS2, POPDC3, POPDC1.', ['LIMS2', 'POPDC3', 'POPDC1'], [])]),
 dict(code='MYOC', fr='Myopathies congénitales', en='Congenital myopathies',
      dfr='Myopathies à némaline, à cores, centronucléaires et myopathies congénitales à disproportion des types de fibres.',
      den='Nemaline, core, centronuclear myopathies and congenital fibre-type disproportion.',
      genes=MYOC,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], []),
            ('2024-09-12', A[1], 'Ajout PYROXD1 et MYO18B.', ['PYROXD1', 'MYO18B'], [])]),
 dict(code='MYAC', fr='Myasthénies congénitales', en='Congenital myasthenic syndromes',
      dfr='Syndromes myasthéniques congénitaux pré-, post-synaptiques et synaptiques.',
      den='Pre-, post-synaptic and synaptic congenital myasthenic syndromes.',
      genes=MYAC,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], [])]),
 dict(code='RHAB', fr='Rhabdomyolyse', en='Rhabdomyolysis',
      dfr='Rhabdomyolyses récurrentes : glycogénoses musculaires, déficits de la bêta-oxydation et canalopathies.',
      den='Recurrent rhabdomyolysis: muscle glycogenoses, fatty acid oxidation defects and channelopathies.',
      genes=RHAB,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], []),
            ('2024-03-07', A[1], 'Ajout TANGO2 ; retrait de PHKG2 (atteinte hépatique).', ['TANGO2'], ['PHKG2'])]),
 dict(code='HYPM', fr='Hyperthermie maligne', en='Malignant hyperthermia',
      dfr='Susceptibilité à l\'hyperthermie maligne.', den='Malignant hyperthermia susceptibility.',
      genes=HYPM,
      hist=[('2023-04-18', A[0], 'Version initiale (import depuis clin).', [], []),
            ('2023-11-29', A[0], 'Ajout de STAC3 (myopathie congénitale de Bailey-Bloch).', ['STAC3'], [])]),
 dict(code='MITN', fr='Mitochondriopathies nucléaires', en='Nuclear-encoded mitochondrial disorders',
      dfr='Déficits de la chaîne respiratoire, de la réplication et de la traduction mitochondriales d\'origine nucléaire.',
      den='Nuclear-encoded defects of the respiratory chain, mtDNA maintenance and mitochondrial translation.',
      genes=MITN,
      hist=[('2023-06-05', A[2], 'Version initiale.', [], []),
            ('2024-05-21', A[2], 'Renommages HGNC (TAZ → TAFAZZIN, C12orf65 → MTRFR, APOPT1 → COA8).', ['TAFAZZIN', 'MTRFR', 'COA8'], ['TAZ', 'C12orf65', 'APOPT1']),
            ('2025-06-11', A[1], 'Ajout ECHS1, HIBCH (déficits du catabolisme de la valine).', ['ECHS1', 'HIBCH'], [])]),
 dict(code='SCID', fr='Déficit immunitaire combiné sévère', en='Severe combined immunodeficiency',
      dfr='DICS typiques et atypiques, incluant les déficits de la recombinaison V(D)J et de la signalisation TCR.',
      den='Typical and atypical SCID, including V(D)J recombination and TCR signalling defects.',
      genes=SCID,
      hist=[('2024-01-15', A[3], 'Version initiale.', [], []),
            ('2025-04-03', A[3], 'Ajout BCL10, MALT1, CARD11 (complexe CBM).', ['BCL10', 'MALT1', 'CARD11'], [])]),
 dict(code='NPC', fr='Neutropénie congénitale', en='Congenital neutropenia',
      dfr='Neutropénies congénitales sévères et syndromiques.', den='Severe and syndromic congenital neutropenia.',
      genes=NPC,
      hist=[('2024-01-15', A[3], 'Version initiale.', [], [])]),
 dict(code='HLH', fr='Hémophagocytose lymphohistiocytaire', en='Haemophagocytic lymphohistiocytosis',
      dfr='Lymphohistiocytoses hémophagocytaires familiales et syndromes apparentés.',
      den='Familial HLH and related syndromes.',
      genes=HLH,
      hist=[('2024-01-15', A[3], 'Version initiale.', [], []),
            ('2024-10-08', A[3], 'Ajout NLRC4, CDC42 (formes auto-inflammatoires).', ['NLRC4', 'CDC42'], [])]),
 dict(code='EPIL', fr='Épilepsie sans déficience intellectuelle', en='Epilepsy without intellectual disability',
      dfr='Épilepsies génétiques non syndromiques, sans déficience intellectuelle associée.',
      den='Non-syndromic genetic epilepsies without associated intellectual disability.',
      genes=EPIL,
      hist=[('2024-02-27', A[1], 'Version initiale.', [], []),
            ('2025-01-14', A[1], 'Ajout PLPBP ; retrait de CDKL5 (encéphalopathie avec DI).', ['PLPBP'], ['CDKL5'])]),
 dict(code='TUPED', fr='Prédisposition aux cancers pédiatriques', en='Paediatric cancer predisposition',
      dfr='Syndromes de prédisposition aux tumeurs solides et aux tumeurs du SNC de l\'enfant.',
      den='Predisposition syndromes to childhood solid and CNS tumours.',
      genes=TUPED,
      hist=[('2023-09-19', A[2], 'Version initiale.', [], []),
            ('2024-06-04', A[2], 'Ajout TRIM28 (néphroblastome familial).', ['TRIM28'], [])]),
 dict(code='TUHEM', fr='Prédisposition aux hémopathies malignes', en='Haematological malignancy predisposition',
      dfr='Prédisposition aux leucémies et syndromes myélodysplasiques.',
      den='Predisposition to leukaemia and myelodysplastic syndromes.',
      genes=TUHEM,
      hist=[('2023-09-19', A[2], 'Version initiale.', [], [])]),
 dict(code='EIDC', fr='Erreurs innées du complément', en='Complement deficiencies',
      dfr='Déficits héréditaires des voies classique, alterne et des lectines du complément, et de leurs régulateurs.',
      den='Inherited deficiencies of the classical, alternative and lectin complement pathways and their regulators.',
      genes=EIDC,
      hist=[('2024-01-15', A[3], 'Version initiale.', [], [])]),
 dict(code='ARYTH', fr='Arythmies héréditaires', en='Inherited arrhythmias',
      dfr='Canalopathies cardiaques (QT long, Brugada, TVPC) et cardiomyopathie arythmogène.',
      den='Cardiac channelopathies (long QT, Brugada, CPVT) and arrhythmogenic cardiomyopathy.',
      genes=ARYTH,
      hist=[('2025-11-24', A[1], 'Version initiale.', [], [])]),
]

# Les retraits historiques peuvent concerner des symboles aujourd'hui renommés : on les garde tels quels.
out = []
for p in P:
    cur = list(p['genes'])
    vers = []
    lst = list(cur)
    for i in range(len(p['hist']) - 1, -1, -1):
        d, a, note, add, rem = p['hist'][i]
        assert all(g in lst for g in add) and not any(g in lst for g in rem), (p['code'], i + 1, [g for g in add if g not in lst], [g for g in rem if g in lst])
        vers.append(dict(v=i + 1, date=d, author=a, note=note, added=add, removed=rem, genes=list(lst)))
        lst = [g for g in lst if g not in add] + [g for g in rem if g not in lst]
    vers.reverse()
    out.append(dict(code=p['code'], label_fr=p['fr'], label_en=p['en'], desc_fr=p['dfr'], desc_en=p['den'], versions=vers))

gref = ';'.join(f'{s}:{e[4:]}' for s, e in sorted(ref.items()))
print('const GENE_REF = "' + gref + '";')
print('const PANELS_INIT = ' + json.dumps(out, ensure_ascii=False) + ';')
