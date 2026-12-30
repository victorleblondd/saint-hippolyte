# Saint-Hippolyte — proposition de nouveau site pour la commune

Proposition de nouveau site pour la commune de Saint-Hippolyte (Cantal, 15400), sur le modèle du site de
[Saint-Bonnet-de-Condat](https://saint-bonnet-de-condat.fr/), publiée avec GitHub Pages :
https://victorleblondd.github.io/saint-hippolyte/

La commune a déjà un site officiel, [sainthippolyte15.fr](https://sainthippolyte15.fr). Tant que la mairie n'a pas
adopté la proposition (`proposition: true` dans `_config.yml`), chaque page affiche un bandeau « Proposition de nouveau
site » qui renvoie vers le site officiel actuel (`site_officiel_actuel`), le site n'est pas référencé par les moteurs
de recherche et les mentions légales sont au nom de l'auteur de la proposition.

GitHub construit le site automatiquement (Jekyll) à chaque modification de la branche `main`.
Aucune installation n'est nécessaire.

## Sources des contenus

Informations relevées les 29 et 30 décembre 2026.

- L'annuaire de l'administration Service-Public (fiche modifiée le 27 octobre 2026) et la mairie : coordonnées et horaires.
- Le site actuel de la commune, sans reprise de ses textes ni de ses photos : salle de la mairie, points de collecte des déchets, associations, fermes, four de Rastoul.
- Le Répertoire national des élus (version du 20 novembre 2026) : le conseil municipal élu le 15 mars 2026 et la déléguée au conseil communautaire ; Banatic : les groupements ; le Géoportail de l'urbanisme : la commune est au règlement national d'urbanisme.
- L'Insee : population municipale 2025 (96 habitants) et calendrier du recensement (prochaine enquête en 2031) ; le Journal officiel : les associations.
- L'API Découpage administratif : superficie ; la Base adresse nationale : hameaux ; l'IGN : altitude du bourg et profil de la randonnée ; Wikipédia : altitudes extrêmes et nom occitan.
- La préfecture du Cantal : arrêté n° DREAL-AURA-EHN-2026-69 du 20 octobre 2026 (prospections botaniques) et équipements d'hiver (arrêté n° 2021-1221) ; Inforoute 15, du Conseil départemental : état des routes.
- Le contrôle sanitaire de l'eau (ministère de la Santé, base Hub'Eau : prélèvements du 27 mai 2026) et VigiEau (sécheresse, consulté le 29 décembre 2026).
- Le ministère de la Culture : église (Mérimée PA00093641), garde-corps de tribune et cloches (Palissy PM15000432 et PM15000433), sanctuaire de la Font-Sainte (Mérimée PA15000061).
- Déribier du Châtelet, *Dictionnaire statistique, ou Histoire, description et statistique du département du Cantal*, 1855, p. 188 (légende des pois) et p. 466-468 (la commune), relu sur les pages numérisées ; Émile Amé, *Dictionnaire topographique du département du Cantal*, 1897.
- L'agenda 2026-2027 du diocèse de Saint-Flour : dates de la Montade et de la fête des bergers.
- Cantal Destination et l'office de tourisme Destination Haut Cantal : Font-Sainte, randonnées, croix de Ribeyrolles, producteurs, chambre d'hôtes, bureau de Riom-ès-Montagnes ; Gîtes de France : gîtes.
- La communauté de communes du Pays Gentiane : France Services, CLIC, Relais petite enfance, déchetterie, transport à la demande ; l'annuaire de l'éducation : écoles et collège ; la Région Auvergne-Rhône-Alpes : transport scolaire ; Santé.fr : pharmacie ; Service-Public : gendarmerie.

## À confirmer avec la mairie

- **Eau potable** : au prélèvement du 27 mai 2026, l'eau était conforme à Saint-Hippolyte, à Béchadoire et à La Bastide, mais « de qualité sanitaire non satisfaisante » à Selins (bactéries coliformes) et à Ribeyrolles (radon). La page Vie pratique signale que les résultats diffèrent d'un réseau à l'autre et renvoie aux résultats officiels, sans citer les hameaux : à compléter avec la situation actuelle.
- **Salle de la mairie** : tarifs (50 € et 70 €), caution et capacité, d'après le site actuel (2022).
- **Déchets** : emplacement des conteneurs, du composteur et de la benne, d'après le site actuel (2022).
- **Orthographe des noms des élus** : le Répertoire national des élus les donne sans accents (par exemple Vereme ou Vérème).
- **École de rattachement** : Cheylade ou Riom-ès-Montagnes.
- **Producteurs** : la ferme de Chancel et Aux Fromages des Bréchailles sont citées d'après le site actuel (2022) ; les horaires de la boutique de la Bergerie des P'tits Mômes diffèrent selon les sources (le site invite à téléphoner).
- **Commerces** : le Café Rodde figure au répertoire Sirene ; il n'est pas cité, faute de savoir s'il est ouvert.
- **Ancien lavoir** : le site actuel annonçait sa transformation en point d'information et en toilettes publiques ; il n'est pas cité.
- **France Services** : l'ouverture au 3 place Charles-de-Gaulle, à Riom-ès-Montagnes, était annoncée pour le 17 décembre 2026 ; les horaires datent d'avant le déménagement.
- **Boucle de la Font-Sainte** : 7 km, 2 h 30 et 325 m de dénivelé d'après l'office de tourisme (fiche du 12 août 2026) ; le site actuel indique environ 8 km, 3 h et 350 m.
- **Hébergements** : les gîtes de La Chasteau et de Selins, cités par le site actuel, n'ont pas été retrouvés ailleurs et ne figurent pas dans la liste.
- La date de la Dévalade 2027 et les autres rendez-vous de l'année ; des photos récentes du bourg et du sanctuaire.

## Ajouter un avis « Infos & Alertes »

1. Ouvrir `_data/infos_alertes.yml` et copier le modèle (en tête du fichier) **tout en haut de la liste** :
   date, type (`alerte` ou `info`), thème (`eau`, `travaux` ou `vie`), titre, résumé, et le texte de l'avis.
   Si l'information ne vient pas de la mairie, indiquer sa `source`.
2. Si l'avis est une affiche : déposer le PDF dans le dossier `documents/infos-alertes/`, nommé
   `AAAA-MM-JJ-sujet-court.pdf` (sans accents ni espaces), indiquer son nom dans le champ `pdf`
   et recopier toutes ses informations dans le champ `texte`.
3. Si l'avis comporte des photos : les déposer dans `assets/images/avis/` et les décrire dans le champ `photos`
   (nom du fichier, description, dimensions). Pas de photo où figurent des personnes ou une plaque d'immatriculation.

L'avis apparaît alors sur la page Infos & Alertes et, s'il fait partie des trois plus récents, sur l'accueil.
Une alerte récente s'affiche aussi en bandeau rouge sur l'accueil pendant 3 jours
(ou jusqu'à la date indiquée dans `bandeau_jusquau`). Les filtres de la page apparaissent dès qu'il y a
deux catégories différentes.

**Affiche ou photo disponible en ligne :** au lieu de déposer le fichier, ajouter une ligne
`adresse  documents/infos-alertes/AAAA-MM-JJ-sujet.pdf` dans `outils/fichiers-a-recuperer.txt`.
GitHub télécharge le fichier, convertit une image en PDF A4 et l'ajoute au site
(`.github/workflows/recuperer-fichiers.yml`). Plusieurs images séparées par `|` donnent un PDF de plusieurs pages.
Les affiches où figurent des personnes restent en texte, sans PDF.

## Ajouter une séance du conseil municipal

Ouvrir `_data/elus.yml` et remplacer `seances: []` par la séance (modèle dans le fichier) : date, date affichée
et points de l'ordre du jour. Les séances suivantes s'ajoutent **en tête de la liste**. Elles apparaissent sur la
page Conseil municipal (`/conseil-municipal/#seances`).

## Ajouter un rendez-vous à l'agenda

Ouvrir `_data/agenda.yml` et ajouter le rendez-vous à sa place, dans l'ordre chronologique : date, date de fin
(facultative), date affichée, titre, détail et lieu (facultatifs). Quand il n'y en a plus aucun, remplacer toute
la liste par `[]`. Les six prochains rendez-vous s'affichent sur l'accueil (la rubrique n'apparaît
que s'il y en a), tous sur la page Vie locale ; un rendez-vous passé disparaît tout seul le lendemain.

## Ajouter un document à l'affichage légal

1. Déposer le PDF dans le dossier `documents/affichage-legal/`, nommé `AAAA-MM-JJ-sujet-court.pdf`
   (ou ajouter son adresse dans `outils/fichiers-a-recuperer.txt`).
2. Ouvrir `_data/affichage_legal.yml` et copier le modèle **en tête de la liste `documents`** :
   date de publication, type (`compte-rendu`, `deliberation`, `proces-verbal`, `convocation`,
   `arrete-municipal`, `arrete-prefectoral` ou `divers`), numéro (facultatif), titre, nom du PDF,
   et le texte du document quand le PDF est un scan.

Le filtre « Type » apparaît dès qu'il y a deux types de documents. Les années proposées se règlent
dans le même fichier (`annees`) ; le filtre « Année » n'apparaît qu'à partir de deux années.
Un document numéroté a son adresse directe : `/affichage-legal/#dreal-aura-ehn-2026-69`.

## Photos de l'accueil

Le bandeau de l'accueil fait défiler deux photos (`index.html`, section `heros`) : l'église Saint-Hippolyte et
la vallée de la Petite Rhue. Chacune existe en deux cadrages : paysage pour les ordinateurs, portrait (`-portrait.jpg`)
pour les téléphones. La légende affichée est dans le champ `data-legende` ; le cadrage et le voile sombre sous le texte
se règlent dans `assets/css/site.css` (`.heros-diapo--…`).
Le défilement s'arrête avec le bouton pause, au survol, et d'office si le visiteur a demandé moins d'animations.

## Dessins

- « La Vierge qui passe l'été en estive » (accueil) : `_includes/annee-vierge.html`.
- Le profil de la boucle de la Font-Sainte (page Découvrir) : `_includes/profil-randonnee.html`, 71 altitudes de l'IGN
  le long du tracé de l'office de tourisme, avec un tableau pour les personnes qui ne voient pas le dessin.

## Sécheresse

Les encadrés « Sécheresse » (pages Infos & Alertes et Vie pratique) se règlent dans `_data/secheresse.yml` :
`actif: true` avec le niveau et l'arrêté en vigueur (d'après vigieau.gouv.fr), `actif: false` quand il n'y a pas de
restriction (situation au 29 décembre 2026).

## Publier une version (Release)

Pour marquer une version importante, ajouter un fichier `outils/versions/vX.Y.Z.md`
(par exemple `v1.0.0.md`) : titre, commit marqué, puis les notes.
GitHub crée alors la Release correspondante (`.github/workflows/publier-version.yml`).

## Modifier les informations

| À modifier | Fichier |
|---|---|
| Adresse, téléphone, courriel, horaires de la mairie | `_data/mairie.yml` |
| Maire, adjoints, conseillers, séances du conseil | `_data/elus.yml` |
| Rendez-vous | `_data/agenda.yml` |
| Menu principal | `_data/navigation.yml` |
| Bandeau d'annonce temporaire de l'accueil (texte, dernier jour d'affichage) | `_data/annonce.yml` |
| Encadrés « Sécheresse » (afficher ou masquer, niveau, arrêté) | `_data/secheresse.yml` |
| Pages | `mairie.html`, `vie-pratique.html`, `vie-locale.html`, `decouvrir.html`… |
| Apparence | `assets/css/site.css` (augmenter le numéro `?v=` dans `_includes/head.html` à chaque changement) |
| Proposition / site adopté par la commune | `_config.yml` (`proposition`, `site_officiel_actuel`) |

## Le jour où la mairie adopte le site

1. Dans `_config.yml`, passer `proposition` à `false` (le bandeau disparaît, le site devient référençable
   et les mentions légales passent au nom de la commune).
2. Avec le nom de domaine de la commune : ajouter un fichier `CNAME` contenant le domaine, mettre `url`
   sur `https://sainthippolyte15.fr` et `baseurl` sur `""`, puis configurer la zone DNS (comme pour Saint-Bonnet-de-Condat).

## Organisation

- `_layouts/` : gabarits communs des pages
- `_includes/` : éléments réutilisés (avis, agenda, horaires, icônes, flèches des liens, dates en français, dessins)
- `assets/images/` : photos, cartes postales anciennes, blason du Cantal
- `documents/affichage-legal/` : documents de l'affichage légal en PDF

## Crédits

- Photographies de l'église, côté nord, et de la nef : Vif15, Wikimedia Commons ([côté nord](https://commons.wikimedia.org/wiki/File:%C3%89glise_de_Saint_Hippolyte.jpg), [nef](https://commons.wikimedia.org/wiki/File:Nef_de_l%27%C3%A9glise_de_Saint_Hippolyte.jpg)), licence CC BY-SA 4.0, images réduites ; la première est aussi recadrée pour les téléphones.
- Photographie de l'église, côté sud : Olive Titus, [Flickr, via Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Eglise_Saint-Hippolyte,_Saint_Hippolyte,_Cantal.jpg), domaine public, image réduite.
- Photographie de la vallée de la Petite Rhue : Père Igor, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Petite_Rhue_vall%C3%A9e_Saint-Hippolyte.jpg), licence CC BY-SA 4.0, image réduite, et recadrée pour les téléphones.
- Cartes postales anciennes de la Font-Sainte : [« Le repas des petits bergers »](https://commons.wikimedia.org/wiki/File:Cantal_Notre-Dame_de_La_Font-Sainte.jpg) et [l'oratoire](https://commons.wikimedia.org/wiki/File:Oratoire_ND_de_la_Font-Sainte.jpg), auteurs inconnus, Wikimedia Commons, domaine public, images rognées aux bords.
- Blason du Cantal : dessin de Gretaz et contributeurs (Wikimedia Commons), licence CC BY-SA 3.0, image adaptée.
