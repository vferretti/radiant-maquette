# `panel/` — Panels de gènes (Administration)

Maquette d'une **nouvelle sous-section de l'Administration** de Radiant : le CRUD versionné des
panels de gènes du réseau. Fichier de travail : `panels_radiant.html`.
**Changements de gènes (2026-12-24)** : libellés sans signe + / − partout (pied, dialogue, historique,
notification) : « x gènes ajoutés », « y gènes retirés » (`cntLabel`). Le **dialogue de publication** et l'**historique des versions** affichent ces badges suivis d'un même lien
« Détails › » (helpers `detLink` / `detLists` ; Button variant link, chevron › fermé / ⌄ ouvert, 16 px gris =
événement de la ligne du temps de Radiant, `timeline/event.tsx`) qui déplie les gènes ajoutés / retirés, repliés
par défaut (dialogue : `vDetails`, `vDetOpen` ; historique : `toggleVerDet`, `sheet.vdet`). Le dialogue a d'abord
eu un encadré `CollapsibleCard`, remplacé par ce lien pour simplifier ; la `CollapsibleCard` (`.ccard` : chevron
24 px à gauche du titre, 16 px gras, coins 12 px, `shadow-xs`) reste pour le « Résumé » de la modale de
téléversement. Une variante « Nombres seulement » (sélecteur dev) a été essayée
puis retirée le même jour.
Les conventions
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
- **Badges** = `Badge` de Radiant (`components/base/shadcn/badge.tsx`, aligné le 2026-12-20) : sans
  bordure, `text-xs font-medium`, couleurs du thème (`green` = green-300/20 sur green-800, `red` =
  red-400/20 sur red-700, `secondary` = slate-100 sur radiant-950, `default` = primary plein). Numéros
  de version en `secondary` ; `default` réservé à « Courante » et à la nouvelle version du récapitulatif.
  Les étiquettes de gènes (`.chip`, `.chip.add`, `.chip.rem`) suivent les mêmes variantes.
- **Alignement général sur Radiant** (2026-12-20, consigne : ne pas inventer ce que Radiant a déjà) :
  infobulles = `Tooltip` (bulle foncée, attribut `data-tip` + petit script, plus de `title` natif) ;
  cases à cocher = `Checkbox` ; alertes = `Alert` bordered avec icône (info / warning / error) ;
  notifications = `Toaster` (sonner, icône colorée, en haut à droite comme `root.tsx`) ; onglets du Sheet = `TabsNav` (compte en Badge
  secondary) ; « Tous / Communs / Différences » et onglets de la modale = `Tabs` ; menus = `DropdownMenu` ;
  « Retirer la sélection » = `Button` variant `red` ; vides = `Empty` (« Aucun résultat » / « Ajuster vos
  filtres et essayer à nouveau. ») ; compteurs au-dessus des tableaux (`data-table-index-result`,
  `results_filtered`) ; retour de la comparaison = `BackLink` + séparateur ; choix des panels =
  `FilterButton` (pointillés, PlusCircle, compte en badge) ; ensembles comparés = `Badge` secondary
  cliquable + fermable. **Sans équivalent dans Radiant (conservés)** : pastilles de présence de la
  comparaison, cartes de version.
- **Jamais de rayure** (`line-through`) sur les gènes retirés (demande du 2026-12-20).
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
  (« ✓ contient RYR1 »). Cases à cocher → au-dessus du tableau, comme la DataTable de Radiant : compteur « 15 panels » /
  « 3 affichés sur 15 » / « 2 panels sélectionnés · Effacer la sélection », et `Comparer` (dès 2) ·
  `Exporter (Excel)` toujours affichés, grisés avec infobulle (bandeau bleu retiré le 2026-12-20).
- **Ajouter** (Sheet) : code (majuscules, unique), libellé (requis), description,
  puis liste de gènes via la modale → crée la **v1**. **Dupliquer** préremplit ce formulaire.
- **Pas de « Voir »** (essai d'une fiche en lecture seule abandonné le 2026-12-19 : la différence avec
  Modifier n'était pas comprise). Comme Membres / Organisations / Rôles de Radiant : clic sur le code ou
  « Modifier » = **formulaire** directement. Pied de l'onglet Informations calqué sur `user-form-sheet.tsx` :
  à gauche `Supprimer`, à droite `Annuler` · `Enregistrer` ; aucun bouton dans l'en-tête.
  **Onglet Gènes** (même règle) : barre du haut = outils sur le tableau seulement (filtre, export ; en
  modification : Retirer la sélection, + Ajouter des gènes). Pied en consultation : `Supprimer` à gauche, `Fermer` ·
  `Modifier la liste de gènes` à droite ; en modification, ce bouton devient `Enregistrer…` au même endroit
  (compteur +a / −r à gauche à la place de Supprimer).
  **Onglet Versions** (même règle, 2026-12-20) : pied `Supprimer` à gauche, `Fermer` à droite (pas d'action
  principale) ; case « tout » sans libellé, compteur « N versions » / « N versions sélectionnées · Effacer
  la sélection » ; `Comparer` et `Exporter (Excel)` toujours affichés, grisés avec infobulle
  (« Sélectionner au moins 2 versions » / « Sélectionner au moins une version »).
  **Sélection** (calquée sur le tableau des variants, `data-table-selection-summary.tsx`) : au-dessus du
  tableau, le compteur « N gènes » / « N affichés sur T » devient « N gènes sélectionnés · Effacer la
  sélection » ; « Retirer la sélection » est toujours affiché, désactivé (infobulle « Sélectionner au moins
  un gène ») tant que rien n'est coché.
- **Modifier** (Sheet à onglets) : *Informations* (formulaire) · *Gènes* (table filtrable, colonne
  « Présent depuis vN », Exporter, Modifier la liste) · *Versions* (historique, note, badges
  « x gènes ajoutés / y gènes retirés » sans liste de gènes ; cases à cocher + deux boutons en haut : « Comparer » (dès 2 versions, ferme le
  Sheet et ouvre la comparaison avec la sélection) et « Exporter (Excel) », via `exportSets` ;
  plus de liens « Comparer… » / « Excel » par version depuis le 2026-12-17).
- **Pas de restauration** d'une ancienne version (décision du 2026-12-05) : l'historique sert à
  consulter, comparer et exporter.
- **Modifier la liste** (refonte du 2026-12-19, suite à un commentaire de relecture : « il faut se
  souvenir des noms à supprimer ») : **brouillon en place** dans l'onglet Gènes (`startGeneEdit`,
  `sheet.ed = {base, next, chk}`). Retrait par gène (corbeille) ou par cases à cocher : le gène **disparaît** de la
  liste et une notification (Toaster) « N gènes retirés » s'affiche quelques secondes ; les gènes ajoutés
  **apparaissent** simplement, avec la notification « x gènes ajoutés, y gènes déjà présents ». **Plus de lignes
  colorées ni d'« Annuler » par ligne** (décision du 2026-12-21 ; pour revenir sur un retrait : rajouter le gène
  ou « Annuler » au pied). L'ancienne version à lignes colorées reste au tag git **`panel-lignes-colorees`**
  (commit `65d91bf`) et au commit `f966d94`. « + Ajouter des gènes » ouvre la modale
  de Radiant (`openUpload('draft', null, 'add')`). Retirés le 2026-12-19/20 : case « Changements
  seulement » et menu ⋮ (Retirer une liste… / Remplacer toute la liste…). Pied : badges +n / −n en `Badge size="lg"` de Radiant ; après un ajout, notification (Toaster) « x gènes ajoutés, y gènes déjà présents », sans liste de gènes ; Enregistrer… désactivé si la liste est vide (infobulle « Le panel doit contenir au moins un gène », 2026-12-21), « Annuler » (abandon direct, sans confirmation, retour à la liste en lecture seule — 2026-12-21), Enregistrer… → dialogue
  « Publier une nouvelle version ? » (mêmes badges « x gènes ajoutés / y gènes retirés » que le pied via `cntBadges`, encadré « Détails » repliable avec les gènes, + note obligatoire). Fermer (X, Échap) ou changer
  d'onglet abandonne le brouillon **sans confirmation**, comme l'onglet Informations (dialogue « Abandonner les
  modifications ? » retiré le 2026-12-21). La modale ne fait plus qu'ajouter ; titre « Téléverser une liste de gènes » et bouton « Téléverser »
  comme dans Radiant (2026-12-20) ; seul le bouton « Exemple » (aide de démonstration) lui est propre.
  Création : puces retirables (×) + « Ajouter des gènes ». État d'avant : tag git **`panel-avant-edition-liste`**.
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
  Sélection compacte : bouton « Panels » façon `FilterButton` (liste à cocher + recherche) et un badge par
  panel, dont le menu coche une ou plusieurs **versions** ; repli au-delà de 8 (`CHIPS_MAX`). Une seule
  couleur (plus de couleur par panel). Sous les sélecteurs : tableau gènes × panels avec les
  décomptes-filtres Tous / Communs à tous / Différences, filtre par gène, export Excel. Le **diagramme de
  Venn et la liste des intersections ont été retirés** de l'écran le 2026-12-17 à la demande de
  l'utilisateur (ne pas les remettre).

Liens directs pour la revue : `#panel=MMG`, `#edit=MMG`, `#rename=MMG` (code modifié, avertissement visible), `#versions=MMG`, `#create`, `#liste=MMG` (brouillon de démo : 2 retirés, 2 ajoutés ; voir le pied et le récapitulatif), `#upload=MMG` (brouillon + modale d'ajout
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

