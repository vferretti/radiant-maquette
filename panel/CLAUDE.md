# `panel/` — Panels de gènes (Administration)

Maquette d'une **nouvelle sous-section de l'Administration** de Radiant : le CRUD versionné des
panels de gènes du réseau. Fichier de travail : `panels_radiant.html`. Les conventions
transversales (HTML autonome, vérif headless, terminologie, partage) sont dans le `CLAUDE.md`
**racine**.

`regles_affaires.html` : page **pour les développeurs** (règles d'affaire en liste à puces, modèle
de données proposé, API proposée), ouverte par le lien « (Voir règles d'affaire pour les dev) » à
côté du titre de la liste. **À tenir synchronisée** avec la maquette et avec ce fichier.

## Où ça vit dans Radiant

- **Admin** = `frontend/apps/admin/src/exploration/` : `admin-exploration.tsx` (HeaderNavigation
  « {tenant} - Administration » + Tabs verticales), `admin-section-nav.tsx` (`ADMIN_SECTIONS`, groupe
  « Paramètres du réseau » : Membres, Organisations, Rôles et permissions). La maquette ajoute
  **« Panels de gènes »** (icône `Dna`) comme 4ᵉ entrée.
- **Patron reproduit** : `organizations/` — Card (titre = compte, sous-titre, bouton « Ajouter … »
  en `CardAction`), DataTable avec recherche, formulaire en **Sheet à
  droite** (`organization-form-sheet.tsx` : soumission inchangée = fermeture sans requête ni toast).
  **Écart voulu** : chez Organisations le code est figé après création ; ici il reste **modifiable**
  (voir « Code et ID interne »). Menu `⋮` par ligne et dialogue de suppression repris de
  `roles/` (`roles-table-settings.tsx`, `alertDialog`).
- **Modale de gènes** = `UploadIdModal` (`components/base/query-builder/facets/upload-id-facet.tsx`),
  celle du bouton « Téléverser une liste de gènes » du query builder des variants. Reproduite
  fidèlement (libellés FR de `translations/common/fr.json` → `common.upload_id.*`, debounce 500 ms,
  résumé repliable, onglets Correspondants / Non correspondants, fichiers `.txt/.csv/.tsv`).
- **Permission** : l'action `can_manage_analysis_catalog` existe déjà (migration 000041, « Gérer le
  catalogue d'analyses — Téléverser et remplacer les panels de gènes du réseau ») ; c'est elle qui
  devrait conditionner l'accès à la section.

## Fidélité visuelle

- **Couleurs du thème QLIN** (`frontend/themes/qlin/theme.css`) : primary `#0975a2` (radiant-700),
  texte `#09344a` (radiant-950), teintes claires radiant-50/100/200. Les autres maquettes du dépôt
  utilisent encore l'indigo `#4f5fc3`, qui n'est pas la couleur du thème.
- **Icônes lucide** (objet `LUCIDE` + `ic()` dans le script), comme dans Radiant — pas de
  caractères Unicode en guise d'icônes.
- **Suppression** = `AlertDialog` de Radiant (`alertDialog.open({ type: 'error', … })` : icône
  CircleX, titre, description, Annuler / action destructive).
- La comparaison garde volontairement sa forme propre (voir « Comparer » plus bas).

## Modèle actuel vs proposé

Actuel (`000001_init` + `000013` + `000041`) :
`panel(id, code, name, type_code, tenant_code)` · `panel_has_genes(panel_id, ensembl_id, symbol)` ·
`panel_type` = virtual / physical / uploaded · `analysis_catalog.panel_id`. Un seul endpoint :
`PUT /{tenant}/gene_panels` (TSV qui **remplace tous** les panels du réseau — pas d'édition unitaire,
pas d'historique).

Proposé par la maquette (à valider avec l'équipe back) :
- **Un panel est autonome** : il n'est associé **ni à un cas ni à une analyse** (décision du
  2026-12-05). Le lien `analysis_catalog.panel_id` du schéma actuel n'est pas repris : pas de colonne
  « analyses », pas de « utilisé par N cas », pas de suppression bloquée.
- **Code modifiable** : les clés étrangères (versions du panel) pointent sur l'**ID interne**
  `panel.id` (déjà un entier identity), jamais sur `code`. Le code
  reste unique par réseau (insensible à la casse) mais n'est qu'un identifiant lisible.
- **Une seule langue** pour le libellé et la description, au choix de l'administrateur (décision du
  2026-12-17, remplace les champs FR/EN) : `name` conservé, ajout de **`description`** ; langue non
  enregistrée, texte affiché tel quel. `build_data.py` génère encore les champs FR/EN (non relancé).
- **Versions** : `panel_version(panel_id, version, created_on, created_by, note)` et
  `panel_has_genes` rattaché à la **version** plutôt qu'au panel. Seul un **changement de la liste de
  gènes** crée une version ; libellé/description se corrigent sans version.
- CRUD unitaire (`POST/PATCH/DELETE /{tenant}/gene_panels/{code}`, `POST …/versions`), à côté du PUT
  en lot existant.

## Parcours de la maquette

- **Liste** : code + libellé, nb de gènes, version courante, date/auteur de la dernière version,
  date de création. Colonnes **Panel** (par code) et **Créé le** triables avec l'icône de
  `TableHeaderActions` de Radiant (`ArrowDownUp` atténué, toujours visible — Radiant ne l'affiche qu'au survol, jugé trop discret — → `ArrowUp` → `ArrowDown` → ordre
  initial ; infobulle Trier / Croissant / Décroissant). Recherche par code (y compris ancien), libellé **ou symbole de gène exact**
  (« ✓ contient RYR1 »). Cases à cocher → barre de sélection (Comparer dès 2,
  Exporter la sélection).
- **Ajouter** (Sheet) : code (majuscules, unique), libellé (requis), description,
  puis liste de gènes via la modale → crée la **v1**. **Dupliquer** préremplit ce formulaire.
- **Modifier** (Sheet à onglets) : *Informations* (formulaire) · *Gènes* (table filtrable, colonne
  « Présent depuis vN », Exporter, Modifier la liste) · *Versions* (historique, note, gènes
  +ajoutés / −retirés ; cases à cocher + deux boutons en haut : « Comparer » (dès 2 versions, ferme le
  Sheet et ouvre la comparaison avec la sélection) et « Exporter (Excel) », via `exportSets` ;
  plus de liens « Comparer… » / « Excel » par version depuis le 2026-12-17).
- **Pas de restauration** d'une ancienne version (décision du 2026-12-05) : l'historique sert à
  consulter, comparer et exporter.
- **Modifier la liste** : la modale de Radiant **+ un segment ajouté** (Ajouter / Retirer / Remplacer
  la liste) → dialogue **« Publier une nouvelle version ? »** (vN → vN+1, diff, avertissement si
  beaucoup de retraits, **note de version obligatoire**). Aucun changement → toast, pas de version.
- **Code et ID interne** : le code se modifie dans l'onglet Informations comme le libellé (pas de
  nouvelle version). L'ID interne est affiché (en-tête du Sheet + sous le champ). Changer le code
  affiche un avertissement : l'historique des versions reste rattaché, mais les **exports déjà faits** et les
  **fichiers TSV du `PUT /gene_panels`** (qui identifie les panels par code) doivent suivre. Les
  anciens codes sont conservés (`code_history`, « anciennement MMG » dans l'en-tête) et la
  recherche de la liste les retrouve.
- **Supprimer** : confirmation destructive (panel et historique de versions supprimés).
- **Exporter (Excel)** : vrai `.xlsx` généré dans le navigateur (writer zip « stored » maison, sans
  dépendance). **Contenu identique quel que soit le bouton** (demande du 2026-12-17) : tout passe par
  `exportSets([{code, v}])` → *Panels* (métadonnées, une ligne par ensemble), *Vue combinée* dès 2
  ensembles, puis une feuille de gènes par ensemble. Plus de feuille *Intersections* ni « info »,
  ni de colonne « Intersection » dans la *Vue combinée*.
- **Comparer** : **nombre quelconque** d'ensembles « panel + version » (limite de 4 levée le 2026-12-17).
  Sélection compacte : bouton « Choisir les panels (N) » (liste à cocher + recherche) et une étiquette par
  panel, dont le menu coche une ou plusieurs **versions** ; repli au-delà de 8 (`CHIPS_MAX`). Une seule
  couleur (plus de couleur par panel). Sous les sélecteurs : tableau gènes × panels avec les
  décomptes-filtres Tous / Communs à tous / Différences, filtre par gène, export Excel. Le **diagramme de
  Venn et la liste des intersections ont été retirés** de l'écran le 2026-12-17 à la demande de
  l'utilisateur (ne pas les remettre).

Liens directs pour la revue : `#panel=MMG`, `#edit=MMG`, `#rename=MMG` (code modifié, avertissement visible), `#versions=MMG`, `#create`, `#upload=MMG` (modale
préremplie), `#compare=MMG,DYSM,MYOC`, `#compare=MITN@1,MITN@3`.

## Données

Générées **une fois** par `build_data.py` (non relancé — on édite le HTML) :
- `GENE_REF` : gènes codants approuvés HGNC (~19 k, symbole → ENSG) pour que la modale reconnaisse
  n'importe quel symbole collé. Source `hgnc_complete_set.txt` (non versionnée, URL dans le script).
- `PANELS_INIT` : 15 panels de démonstration aux codes du catalogue QLIN
  (`prescription/analysis_catalog_qlin.csv`), listes de gènes plausibles mais **non validées
  cliniquement**, historique fictif (auteurs fictifs). Les anciennes versions gardent des symboles
  depuis renommés (TAZ, C12orf65, APOPT1 dans MITN v1) : ID Ensembl affiché « — ».

## Questions ouvertes

- La modale de Radiant ne reconnaît que symbole et ENSG ; faut-il résoudre les **anciens symboles /
  alias** HGNC (ex. SEPN1 → SELENON) lors de la saisie d'un panel ?
- Suppression : vraie suppression ou **archivage** ? La maquette supprime définitivement.
- Que devient `panel_type` (virtual / physical / uploaded) ? Non affiché dans la maquette.
- Un panel = ensemble de gènes seulement, ou faut-il aussi des régions / transcrits ?
- Le PUT en lot existant crée-t-il aussi une version par panel modifié ?
- Renommage et PUT en lot : un TSV préparé avec l'ancien code **créerait un nouveau panel** (code
  inconnu). Faut-il que le PUT accepte aussi les anciens codes, ou qu'il refuse un code ayant
  appartenu à un autre panel ?
- Faut-il réserver un ancien code (interdire sa réutilisation par un autre panel) ?

