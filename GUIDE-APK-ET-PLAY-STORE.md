# Sam’s Échelle de Mots : de GitHub au Play Store

## 0. Les fichiers fournis
| Fichier | À mettre où |
|---|---|
| `android.yml` | dépôt, dans `.github/workflows/android.yml` |
| `creer-cle.yml` | dépôt, dans `.github/workflows/creer-cle.yml` |
| `package.json`, `capacitor.config.json` | racine du dépôt |
| `index.html`, `mots.txt`, `niveaux.json` | racine du dépôt (mots.txt et niveaux.json sont fabriqués par generer.py : lance d’abord l’action « Générer les mots et les niveaux ») |
| `confidentialite.html`, `conditions.html`, `regles.html` | racine du dépôt (copiés dans l'appli) ET sur un site public (voir 4.2) |

Sur GitHub depuis le téléphone : **Add file → Create new file**, tape le chemin complet dans le nom (par exemple `.github/workflows/android.yml`, les `/` créent les dossiers), colle le contenu, puis **Commit changes**.

## 1. Fabriquer l'APK pour tester (sans payer, sans PC)
1. Onglet **Actions** → « Fabriquer l'application Android » → **Run workflow** → choisis `debug` → **Run workflow**.
2. Attends 5 à 10 minutes (pastille verte ✅). Ouvre l'exécution : en bas, section **Artifacts** → `Echelle-de-Mots-APK-test`.
3. Télécharge (c'est un .zip), extrais-le avec ton gestionnaire de fichiers, ouvre `app-debug.apk` et autorise « Installer des applications inconnues ».
4. Si le build échoue (croix rouge) : ouvre l'étape en rouge, copie les dernières lignes et envoie-les-moi.

Cet APK sert à tester. **Le Play Store n'accepte pas les APK : il exige un .aab signé** (étape 2).

## 2. Fabriquer le fichier du Play Store (.aab signé)
Utilise un dépôt **privé** pour cette partie : la clé de signature est secrète.
1. **Settings → Secrets and variables → Actions → New repository secret** : crée `KEY_ALIAS` (ex. `echelle`) et `KEYSTORE_PASSWORD` (un mot de passe long, note-le ailleurs).
2. Actions → « Créer la clé de signature » → Run workflow. Télécharge l'artifact `cle-de-signature` (disponible 1 jour) : garde `cle.jks` en lieu sûr (cloud privé + autre téléphone).
3. Ouvre `cle.jks.b64`, copie tout son contenu et crée le secret `KEYSTORE_BASE64`. Supprime ensuite l'exécution (⋯ → Delete workflow run).
4. Actions → « Fabriquer l'application Android » → Run workflow → `release`. Récupère `Echelle-de-Mots-Play-Store-AAB` : c'est le fichier à envoyer à Google.

Chaque exécution augmente automatiquement le numéro de version (obligatoire pour chaque mise à jour).
Active « Play App Signing » (proposé par défaut) : si tu perds la clé d'envoi, Google permet de la réinitialiser.

## 3. Compte développeur Google Play
- Frais uniques de 25 $ ; vérification d'identité (pièce d'identité) ; le Togo est accepté pour l'inscription et pour les paiements (compte marchand), avec versement en euros.
- Compte **personnel** nouveau : test fermé obligatoire avec **12 testeurs pendant 14 jours** avant la publication. Prépare 12 amis avec un compte Google, ajoute leurs e‑mails dans « Test fermé ».
- Les mises en ligne doivent viser Android 16 (API 36) : la configuration fournie (Capacitor 8) le fait déjà.
- Reçois tes paiements : Play Console → Paramètres → Profil de paiement (formulaire fiscal W‑8BEN pour les développeurs hors États-Unis).

## 4. Remplir la fiche dans la Play Console
### 4.1 Textes (français)
**Titre (30 max)** : `Échelle de Mots : jeu de mots`

**Description courte (80 max)** : `Change une lettre à la fois pour relier deux mots. 16 thèmes, 1000 niveaux !`

**Description complète** :
```
Relie deux mots en changeant une seule lettre à la fois. Simple à comprendre, dur à maîtriser !

🪜 GRIMPE L'ÉCHELLE
Pars d'un mot, change une lettre, trouve un mot qui existe et avance jusqu'au mot d'arrivée. Chaque mot invalide coûte un tour !

🏔️ 16 THÈMES, 1000 NIVEAUX CHACUN
Des mots faciles pour débuter, de plus en plus longs et difficiles. Tous les 10 niveaux, le paysage change et un niveau défi 🔥 t'attend.

⭐ ÉTOILES ET MAWABA
Trouve le chemin le plus court pour 3 étoiles. Gagne des Mawaba pour acheter des pouvoirs : indice, effacer, +10 tours, +15 secondes.

🎵 MUSIQUE ET BRUITAGES
Une ambiance qui donne envie de grimper, avec son propre jingle de victoire.

Téléchargement gratuit. Contient des publicités et des achats intégrés.
by Sam's_Tech_House🔥
```
**À fournir** : icône 512×512 PNG, image de présentation 1024×500, au moins 2 captures d'écran du téléphone.

### 4.2 Politique de confidentialité (adresse web obligatoire)
Google veut une **adresse web publique**. Mets `confidentialite.html`, `conditions.html` et `regles.html` sur un site public (par exemple dans ton dépôt GitHub Pages : `https://samstechrevolution.github.io/confidentialite.html`) et colle cette adresse dans Play Console → Contenu de l'appli → Politique de confidentialité. **Remplace avant** `[ADRESSE E‑MAIL DE CONTACT]` dans les trois pages.

### 4.3 Déclarations à remplir
- **Public cible** : 13 ans et plus (pas « enfants »), sinon des règles beaucoup plus strictes s'appliquent aux publicités.
- **Publicités** : oui, l'appli contient des publicités.
- **Achats intégrés** : oui.
- **Classification du contenu** : questionnaire (jeu de mots, aucun contenu sensible).
- **Accès à l'appli** : pas de compte, accès libre.
- **Sécurité des données** : voir le tableau ci‑dessous.

| Question | Réponse |
|---|---|
| Collectes-tu des données ? | Oui (via AdMob / Google) |
| Identifiants (identifiant publicitaire) | Collecté et partagé, pour publicité |
| Position approximative (via IP) | Collectée par la régie publicitaire, pour publicité |
| Infos sur l'appli et performances (plantages) | Selon les SDK ajoutés |
| Achats | Gérés par Google Play |
| Données chiffrées en transit | Oui |
| Demande de suppression | Pas de compte : données locales, supprimées en désinstallant |

La liste officielle des données collectées par AdMob est sur la page d'aide Google « Data safety » d'AdMob : suis‑la, elle prime sur ce tableau.

## 5. Étapes suivantes (pubs et vrais achats)
Ce pack fabrique l'application. Si ta première version n'a ni pubs ni achats, dis‑le‑moi : je simplifie les pages légales et les déclarations. Pour de vraies pubs et de vrais achats, il faudra ajouter :
1. un plugin **AdMob** (vidéos récompensées) + le message de consentement Google (UMP) pour l'Europe ;
2. un plugin d'**achats intégrés Google Play Billing**, et créer les produits (packs de Mawaba) dans Play Console → Monétisation ;
3. un compte AdMob (gratuit) pour obtenir les identifiants publicitaires.

Avec les pubs de test de Google, rien ne coûte ni ne rapporte tant que tu n'as pas publié. N'utilise **jamais** tes vraies pubs en cliquant dessus toi‑même : Google bloque les comptes pour ça.

## 6. Points techniques à vérifier dans le jeu
- `<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">` et marges `env(safe-area-inset-top/bottom)` : sur Android 16, l'appli s'affiche sous la barre d'état.
- Bouton « retour » d'Android : doit demander « Abandonner ? » en jeu, pas quitter d'un coup.
- Couper la musique quand l'appli passe en arrière-plan.
- Tout doit marcher hors-ligne (aucune ressource chargée depuis Internet, sauf les pubs).
