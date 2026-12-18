# `interpretation/` — Formulaire d'interprétation et classification ACMG

Maquette de la **modale d'interprétation germinale** (SNV) enrichie de la classification ACMG
calculée par Radiant. Fichier de travail : `interpretation_radiant.html`. Les conventions
transversales sont dans le `CLAUDE.md` **racine**.

## Où ça vit dans Radiant

- Modale : `frontend/apps/case/src/entity/variants/germline-occurrence/interpretation/germline-interpretation-dialog.tsx`
  (`Dialog size="lg" variant="stickyBoth"`, grille de 12 colonnes : formulaire en 7, panneau en 5).
- Formulaire : `germline-interpretation-form.tsx` + `interpretation/interpretation-form-generic.tsx`.
- Panneau de droite actuel : `GeneCard`, `PredictionCard`, `ClinicalAssociationCard` de
  `components/base/slider/slider-variant-details-card.tsx`.
- Libellés FR : `translations/common/fr.json` (`variant.interpretation_form.*`, `preview_sheet.variant_details.*`).

## Décisions (2026-12-18)

- **Aucune mention du POC dans l'interface** : les versions des règles s'affichent « Règles v1.5 »
  (fictives), jamais `poc-57`.
- **Modale élargie** à 94 % de la fenêtre (largeur plafonnée à 1600 px), au lieu de `size="lg"`
  (`max-w-5xl`, 1024 px) : place pour les justifications des critères. Le formulaire et le panneau de droite
  se partagent la largeur à parts égales (6/6 colonnes, au lieu de 7/5 dans Radiant).
- **Le formulaire de gauche reste intact** : mêmes champs, libellés, codes LOINC, couleurs des
  critères (`classifications/interpretation.ts`). Seul le texte de l'alerte « Écraser
  l'interprétation ? » mentionne l'Historique.
- **Le panneau de droite devient 3 onglets** :
  1. **Annotations** : le contenu actuel du panneau, inchangé.
  2. **Classification Radiant**, **simple à lire en quelques secondes** (demande du 2026-12-18 : la
     première version avait trop de texte, de couleurs et de tags). En haut, un verdict compact : la
     classe, les points, une échelle fine, une seule ligne d'état (concordance avec le formulaire,
     pondération) et la version des règles. Ensuite, **une ligne par critère** : une pastille pour le
     statut donné par Radiant (vert retenu, rouge écarté, gris autre ; le sens se lit au signe des
     points), le code, une preuve courte (`short`, ex. « BayesDel 0,52 ≥ 0,50 »), la force
     et les points. Les lignes sont triées par le poids que leur donne Radiant. La définition, la
     justification complète, les valeurs, la source et la portée (variant ou cas) s'ouvrent au clic
     sur la ligne. Les critères écartés par Radiant forment une seconde liste, au même format.
     Une troisième section, **repliée par défaut**, « Autres critères ACMG », complète les 28 critères
     ACMG/AMP 2015 (demande du 2026-12-18) : ceux que Radiant a évalués sans les remplir, avec la
     preuve courte (ex. « BayesDel 0,52 : prédit délétère » pour BP4), et ceux qu'il ne calcule pas
     (PS3, PS4, PP1, BS3, BS4, BP5 ; PP5 et BP6 déconseillés par ClinGen SVI). L'utilisateur peut en
     retenir un avec le sélecteur de force, ce qui l'ajoute au verdict. La liste des critères que
     Radiant calcule est une hypothèse de la maquette, à valider ; afficher les critères non remplis
     demande que le classifier garde aussi la valeur et le seuil de chaque critère évalué, alors que
     ses tables ne listent aujourd'hui que les critères déclenchés.
     **Ne pas remettre** de groupes par type de preuve, de badges Variant / Cas ni de boutons par
     critère.
  3. **Historique** : les interprétations successives de l'occurrence et les classifications de
     Radiant, une par version des règles, avec un filtre discret (Tout / Interprétations / Radiant).
     **Une ligne par événement** : la date, une icône (personne ou Radiant), l'auteur ou la version
     des règles, et la classe obtenue. **Pas de différences d'une version à l'autre** (demande du
     2026-12-18) : au clic, la ligne montre la version complète, telle que sauvegardée (condition,
     classe, critères, transmission, pondérations, PubMed et **le texte entier** de l'interprétation ;
     pour Radiant, la classe et les critères avec leur force). La seule couleur est celle des classes.
- **Pondération par l'utilisateur** (2026-12-18) : chaque critère, y compris ceux que Radiant a
  écartés, a un sélecteur de force (Supporting à Very strong, sans Very strong bénin, BA1 fixe,
  ou « Non retenu »). Le sélecteur reste discret et n'apparaît qu'au survol ; il passe en violet
  quand l'utilisateur le change. Le verdict se recalcule avec les mêmes règles : la somme des points,
  BA1 qui force la classe Bénigne, et PP4 qui ne fait jamais passer de LP à P. La ligne dépliée
  rappelle la force de Radiant et demande une raison facultative. Le calcul de Radiant reste visible :
  repère creux sur l'échelle et « Pondéré par vous · Radiant : … · Rétablir » dans la ligne d'état.
  Les pondérations rendent le formulaire modifié, sont sauvegardées avec l'interprétation et
  apparaissent dans l'Historique.
- **Copier-coller d'une occurrence à une autre** (2026-12-18) : une barre au-dessus du formulaire
  rappelle ce qui est copié et porte « Copier » (le formulaire courant) et « Coller ». Une version de
  l'Historique se copie aussi (« Copier cette version »). Le presse-papiers est propre à Radiant et
  survit au changement d'occurrence (localStorage dans la maquette). « Coller » ouvre un aperçu de
  chaque champ à cocher, avec un avertissement si le gène diffère (la classe et les critères sont
  propres au variant) ou s'il est le même (critères liés au cas). Le collage remplit le formulaire
  sans sauvegarder. Les pondérations ne se copient pas, elles dépendent du calcul de Radiant pour
  l'occurrence. Une version sauvegardée après un collage garde sa provenance, visible dans
  l'Historique (« collée », « Collée depuis … »).
- **Restaurer une ancienne version** (2026-12-18) : une interprétation ouverte dans l'Historique,
  sauf l'actuelle, porte « Restaurer cette version ». Elle remplace tout le formulaire, pondérations
  comprises (même occurrence), sans sauvegarder ; « Annuler » revient à l'interprétation actuelle.
  La version sauvegardée ensuite est marquée « restaurée » avec la date d'origine.
- **Lien avec le formulaire** : la ligne d'état compare en direct la classe du formulaire au verdict.
  « Reprendre dans le formulaire » n'apparaît que s'ils diffèrent, et copie la classe et les critères
  retenus. Rien n'est sauvegardé sans le bouton du pied de page.

## Sources

- Classifier ACMG, POC RAD-70 (jeu de règles `poc-57`) : tables `acmg_classification`,
  `acmg_variant_criteria`, `acmg_occurrence_criteria` (colonnes `code`, `strength`, `points`,
  `value`, `threshold`, `source`, `details`, `refs`, `acmg_cancelled`). Libellés et seuils des
  critères repris de la page « Critères ACMG Radiant » de l'équipe.
- Les seuils sont ceux du POC : la maquette les marque « à valider » (convention racine).

## Modèle proposé (à valider avec l'équipe back)

- Aujourd'hui une interprétation est **écrasée** à chaque sauvegarde (`updated_by`, `updated_at`
  seulement) : l'onglet Historique demande d'en **garder les versions** (auteur, date, contenu).
- L'historique Radiant suppose de garder la classe et les points par `ruleset_version` pour
  chaque occurrence, ou au moins les changements.
- Les pondérations demandent de stocker, avec chaque version de l'interprétation, la liste
  `(critère, force retenue, raison)` et la `ruleset_version` sur laquelle elles portent.
- Le formulaire stocke les critères **sans force** (`PM2`, pas `PM2_Supporting`) : « Reprendre »
  perd la force.

## Scénarios et liens de revue

Sélecteur en bas à gauche, ou `#scenario=<p|vus|nc>&onglet=<annotations|classification|historique>` :
- `p` : faux-sens de novo SCN2A, Pathogénique (13 points), interprétation existante, 2 critères écartés.
- `vus` : faux-sens USH2A (gène récessif), VSI (3 points), pas encore d'interprétation.
- `nc` : intronique profond COL4A5, hors périmètre du classifier (« Non classé »).

Données **fictives** : loci, patients, auteurs et dates inventés ; seules les notions de gènes
(OMIM, contrainte) sont plausibles.

## Questions ouvertes

- Restaurer une version pondérée sous d'anciennes règles : garder les pondérations telles quelles
  ou les confronter au calcul actuel de Radiant ?
- Copier-coller : décocher par défaut la classe et les critères quand le gène diffère ? Coller dans
  plusieurs occurrences d'un coup (sélection dans le tableau des variants) ?
- Quand un nouveau jeu de règles recalcule l'occurrence, que deviennent les pondérations de
  l'utilisateur (gardées, signalées, remises à zéro) ?
- Réintégrer un critère que Radiant écarte à cause d'un autre (PM1 par PP3) : faut-il réévaluer la
  règle d'exclusion quand l'autre critère change ? La maquette ne le fait pas.

- Faut-il garder la force du critère dans l'interprétation (`PM2_Supporting`) ?
- Faut-il afficher la priorité (rang du variant dans le cas) dans l'onglet Classification ?
- L'historique doit-il montrer les interprétations des autres organisations du réseau ?
- Le somatique (oncogénicité) et les CNV auront-ils un onglet équivalent ?
