#!/usr/bin/env python3
"""Sam's Échelle de Mots : fabrique mots.txt (dictionnaire) et niveaux.json (1000 niveaux par thème).
Usage : python3 generer.py <liste française .json ou .txt> [niveaux par thème] [liste anglaise .json ou .txt]"""
import json, re, sys, os, random, unicodedata
from collections import deque, defaultdict

SRC = sys.argv[1] if len(sys.argv) > 1 else 'node_modules/an-array-of-french-words/index.json'
NIV = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
random.seed(2026)

# Mots de départ et d'arrivée de chaque thème (sans accents). Les mots intermédiaires viennent du dictionnaire.
THEMES = {
 'Classique': 'MER SEL FER FIL LIT MUR PAIN VIN EAU AIR TERRE FEU ROUGE VERT BLEU CHAT CHIEN LIVRE TABLE PORTE FLEUR SOLEIL LUNE ETOILE JARDIN MAISON SAISON RAISON CHEMIN VOYAGE AMITIE LUMIERE MONTAGNE RIVIERE FORET HISTOIRE BONHEUR VICTOIRE LIBERTE PASSION CHAPEAU CHOCOLAT',
 'Sport': 'FOOT BALLE BUT TIR PASSE COURSE SAUT NAGE RUGBY TENNIS GOLF JUDO BOXE SKI VELO TRAIL MATCH SCORE ARBITRE EQUIPE FILET RAQUETTE PISCINE STADE MAILLOT CHAMPION PODIUM MEDAILLE GARDIEN ATTAQUE DEFENSE DRIBBLE CORNER PENALTY TOURNOI ATHLETE MARATHON ESCRIME LUTTE POIDS PERCHE JAVELOT DISQUE HANDBALL BASKET VOLLEY',
 'Musique': 'NOTE GAMME ACCORD RYTHME MELODIE CHANT CHORALE GUITARE PIANO FLUTE HARPE VIOLON TAMBOUR BATTERIE TROMPETTE SAXO BASSE ORGUE OPERA CONCERT ALBUM TITRE REFRAIN COUPLET MICRO SCENE DANSE RAP JAZZ ROCK SOUL BLUES TEMPO CLEF DIESE BEMOL SOLO DUO TRIO ORCHESTRE SYMPHONIE CHANSON CHANTEUR MUSICIEN',
 'Cuisine': 'PAIN SEL SUCRE BEURRE LAIT FARINE SAUCE SOUPE RIZ PATES PIZZA TARTE GATEAU CREPE FROMAGE JAMBON POULET STEAK POISSON CAROTTE TOMATE OIGNON AIL POIRE POMME CITRON FRAISE CERISE BANANE MIEL HUILE POIVRE EPICE FOUR POELE CASSEROLE COUTEAU FOURCHETTE CUILLERE ASSIETTE BOUILLON GRILLER RECETTE',
 'Animaux': 'CHAT CHIEN LION TIGRE OURS LOUP RENARD CERF BICHE LAPIN SOURIS RAT VACHE TAUREAU CHEVAL ANE MOUTON CHEVRE COCHON POULE COQ CANARD OIE AIGLE HIBOU PIGEON MOINEAU SINGE ZEBRE GIRAFE ELEPHANT PANDA KOALA SERPENT LEZARD GRENOUILLE ABEILLE FOURMI PAPILLON ARAIGNEE DAUPHIN BALEINE REQUIN CRABE HERISSON ECUREUIL TORTUE',
 'Nature': 'ARBRE FORET FLEUR HERBE ROSE FEUILLE BRANCHE RACINE MOUSSE CHENE PIN SAPIN SABLE ROCHER MONTAGNE COLLINE VALLEE RIVIERE LAC MARE CASCADE PRAIRIE CHAMP JARDIN VERGER GRAINE FRUIT FOIN BOIS TERRE CIEL SOLEIL LUNE ETOILE NUAGE VENT PLUIE NEIGE AURORE VOLCAN DESERT OASIS',
 'Corps': 'TETE VISAGE NEZ BOUCHE DENT LANGUE OREILLE COU EPAULE BRAS COUDE MAIN DOIGT PAUME POING DOS VENTRE PIED JAMBE GENOU CHEVILLE ORTEIL PEAU OS MUSCLE SANG VEINE CERVEAU POUMON FOIE REIN CHEVEU BARBE FRONT JOUE MENTON LEVRE CIL SOURCIL HANCHE POIGNET',
 'Maison': 'PORTE FENETRE TOIT MUR SOL CUISINE SALON CHAMBRE SALLE BAIN ESCALIER COULOIR GARAGE CAVE GRENIER JARDIN BALCON TERRASSE TABLE CHAISE FAUTEUIL CANAPE LIT ARMOIRE TIROIR LAMPE MIROIR TAPIS RIDEAU CLEF SERRURE CLOU MARTEAU VITRE BRIQUE TUILE POUTRE CHEMINEE ETAGERE EVIER FOUR PLACARD',
 'Mode': 'ROBE JUPE PULL VESTE MANTEAU CHEMISE PANTALON JEAN SHORT CHAUSSURE BOTTE SANDALE CHAPEAU CASQUETTE BONNET ECHARPE GANT CEINTURE CRAVATE SAC BIJOU BAGUE COLLIER BRACELET MONTRE LUNETTE TISSU COTON LAINE SOIE CUIR LIN BOUTON FERMETURE COUTURE',
 'École': 'CLASSE ELEVE MAITRE LECON DEVOIR CAHIER LIVRE STYLO CRAYON GOMME REGLE CARTABLE TABLEAU CRAIE EXAMEN NOTE ECRIRE LIRE COMPTER DESSIN HISTOIRE GEOGRAPHIE SCIENCE LANGUE FRANCAIS ANGLAIS RECREE CANTINE COURS DIPLOME PROFESSEUR UNIVERSITE ETUDIANT QUESTION REPONSE',
 'Métiers': 'MEDECIN INFIRMIER PILOTE CHAUFFEUR POLICIER POMPIER JUGE AVOCAT BOULANGER BOUCHER CUISINIER SERVEUR COIFFEUR MACON PLOMBIER MENUISIER ELECTRICIEN MECANICIEN FERMIER PECHEUR ARTISTE PEINTRE ECRIVAIN CHANTEUR ACTEUR DANSEUR SOLDAT MARIN MAIRE PRETRE DOCTEUR DENTISTE VETERINAIRE INGENIEUR PROFESSEUR TAILLEUR FACTEUR',
 'Transport': 'TRAIN BUS TRAM METRO AVION BATEAU NAVIRE VELO MOTO VOITURE CAMION TAXI FUSEE HELICOPTERE BARQUE PIROGUE GARE PORT AEROPORT ROUTE PONT TUNNEL RAIL ROUE MOTEUR PNEU FREIN VOLANT PILOTE BILLET VOYAGE CARTE QUAI STATION TRAJET ESSENCE REMORQUE SCOOTER',
 'Technologie': 'ECRAN CLAVIER SOURIS MOBILE APPEL MESSAGE RESEAU SIGNAL CODE DONNEE FICHIER DOSSIER LOGICIEL PROGRAMME ROBOT PUCE BATTERIE CABLE PRISE ONDE RADIO TELE CAMERA PHOTO VIDEO JEU WEB SITE LIEN ORDINATEUR TABLETTE INTERNET SERVEUR MEMOIRE DISQUE PIXEL IMAGE SON MICRO CASQUE',
 'Mer': 'MER OCEAN VAGUE PLAGE SABLE ILE PORT BATEAU VOILE ANCRE PHARE MARIN PIRATE COQUILLAGE CORAIL POISSON REQUIN BALEINE DAUPHIN MEDUSE CRABE HOMARD ALGUE MAREE COURANT RIVAGE FALAISE LAGUNE ESTUAIRE NAVIRE EQUIPAGE CAPITAINE FILET HARPON TEMPETE',
 'Météo': 'PLUIE NEIGE VENT ORAGE ECLAIR TONNERRE NUAGE BRUME BROUILLARD GRELE GIVRE GEL CHALEUR FROID SOLEIL CIEL TEMPETE CYCLONE AVERSE RAFALE DOUX HUMIDE SEC CLIMAT SAISON ETE HIVER AUTOMNE PRINTEMPS NUAGEUX ORAGEUX VERGLAS',
 'Voyage': 'PAYS VILLE CARTE VALISE SAC HOTEL PLAGE TOURISTE GUIDE FRONTIERE PASSEPORT BILLET AVION GARE MUSEE TOUR PLACE MARCHE VILLAGE CAPITALE CONTINENT ILE VOL ESCALE AVENTURE EXPEDITION SOUVENIR PHOTO CAMPING RANDONNEE SENTIER BOUSSOLE',
}

def norm(w):
    w = unicodedata.normalize('NFD', w.upper())
    return ''.join(c for c in w if unicodedata.category(c) != 'Mn')

raw = json.load(open(SRC, encoding='utf-8')) if SRC.endswith('.json') else open(SRC, encoding='utf-8').read().split()
WORDS = {w for w in map(norm, raw) if re.fullmatch(r'[A-Z]{3,10}', w)}
print('mots valides (3 à 10 lettres, sans accents) :', len(WORDS))
open('mots.txt', 'w', encoding='utf-8').write('\n'.join(sorted(WORDS)))

# Mots anglais (facultatif) : acceptés comme coups valides dans le jeu, mais jamais utilisés pour fabriquer les niveaux
EN_SRC = sys.argv[3] if len(sys.argv) > 3 else None
if EN_SRC and os.path.exists(EN_SRC):
    raw_en = json.load(open(EN_SRC, encoding='utf-8')) if EN_SRC.endswith('.json') else open(EN_SRC, encoding='utf-8').read().split()
    EN_WORDS = {w for w in map(norm, raw_en) if re.fullmatch(r'[A-Z]{3,10}', w)} - WORDS
    open('mots_en.txt', 'w', encoding='utf-8').write('\n'.join(sorted(EN_WORDS)))
    print('mots anglais en plus :', len(EN_WORDS))

# Graphe : deux mots sont voisins s'ils ne diffèrent que par une lettre
B = defaultdict(list)
for w in WORDS:
    for i in range(len(w)):
        B[w[:i] + '_' + w[i + 1:]].append(w)
def voisins(w):
    for i in range(len(w)):
        for x in B[w[:i] + '_' + w[i + 1:]]:
            if x != w:
                yield x
def bfs(s, maxd=9, cap=150000):
    d = {s: 0}; q = deque([s])
    while q and len(d) < cap:
        u = q.popleft()
        if d[u] >= maxd:
            continue
        for v in voisins(u):
            if v not in d:
                d[v] = d[u] + 1; q.append(v)
    return d

# Mots "courants" pour les arrivées : on écarte pluriels, féminins évidents et formes conjuguées
SUF = ('IONS','ONS','EZ','ENT','AIT','AIS','AIENT','ERA','ERAS','ERONT','ERAI','IRA','IRAS','IRONT','ASSE','ASSES','ASSENT','ISSE','ISSES','ISSENT','ATES','AMES','URENT','ERENT','IRENT','ERONS','IRONS','ASSIEZ','ISSIEZ','ERIEZ','ERIONS')
def courant(w):
    if len(w) < 4 or len(w) > 9: return False
    if w.endswith('S') and w[:-1] in WORDS: return False
    if len(w) >= 6 and w.endswith(SUF): return False
    return True
COURANTS = defaultdict(list)
for w in sorted(WORDS):
    if courant(w) and sum(1 for _ in voisins(w)) >= 1:
        COURANTS[len(w)].append(w)

# ---------------------------------------------------------------------------
# COURBE DE DIFFICULTÉ
# On choisit des paires de mots plutôt difficiles (peu de niveaux faciles), puis on les range
# par difficulté croissante, PAR BLOCS DE 10 NIVEAUX : le bloc 1 est le plus facile, le bloc 100
# le plus dur, et le dernier niveau de chaque bloc (10, 20, 30...) est le plus dur de son bloc.
# Difficulté d'une paire = nombre d'étapes + un petit bonus pour les mots longs.
# ---------------------------------------------------------------------------
BLOC = 10
POIDS = {2: .01, 3: .02, 4: .04, 5: .08, 6: .13, 7: .19, 8: .25, 9: .28}   # part des niveaux par nombre d'étapes
def score(c): return c[2] + .9 * (len(c[0]) - 3)   # les mots longs comptent beaucoup : ils arrivent tôt

LV, STAT = {}, []
for theme, txt in THEMES.items():
    if os.environ.get('TEST_SEEDS'):   # essai avec une autre langue : mots de départ pris au hasard
        pool = sorted(w for w in WORDS if 3 <= len(w) <= 9)
        txt = ' '.join(random.sample(pool, 45))
    seeds = [w for w in dict.fromkeys(txt.split()) if w in WORDS]
    S = set(seeds); cand = {}
    for s in seeds:
        dist = bfs(s)
        n = len(s)
        for t in S:
            d = dist.get(t)
            if t != s and d and d >= (1 if n >= 7 else 2):
                cand.setdefault(frozenset((s, t)), (s, t, d, 0))
        for t in COURANTS[n]:
            d = dist.get(t)
            if d and d >= (1 if n >= 7 else 2) and t not in S:
                cand.setdefault(frozenset((s, t)), (s, t, d, 1))
    allc = list(cand.values()); random.shuffle(allc)
    allc.sort(key=lambda c: c[3])                    # d'abord les paires entièrement dans le thème
    par = defaultdict(list)
    for c in allc: par[min(c[2], 9)].append(c)
    choisis, vus = [], set()
    for d in sorted(POIDS, reverse=True):            # on commence par les plus durs : leur stock est le plus rare
        k = int(NIV * POIDS[d])
        for c in par.get(d, []):
            if k <= 0: break
            if id(c) not in vus: choisis.append(c); vus.add(id(c)); k -= 1
    for c in sorted(allc, key=score, reverse=True):  # si il en manque, on complète avec les plus durs restants
        if len(choisis) >= NIV: break
        if id(c) not in vus: choisis.append(c); vus.add(id(c))
    choisis = sorted(choisis, key=score)[:NIV]
    # un peu de mélange à l'intérieur de chaque bloc, le plus dur du bloc en dernier
    rang = []
    for i in range(0, len(choisis), BLOC):
        bloc = choisis[i:i + BLOC]
        dur = bloc[-1]; reste = bloc[:-1]; random.shuffle(reste)
        rang += reste + [dur]
    choisis = rang
    LV[theme] = [[c[0], c[1], c[2]] for c in choisis]
    nl = sum(1 for c in choisis if len(c[0]) >= 7)
    STAT.append((theme, len(seeds), len(txt.split()), len(choisis), nl, max([c[2] for c in choisis] or [0])))
json.dump(LV, open('niveaux.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('\nthème | mots trouvés/prévus | niveaux | longs (7+ lettres) | étapes max')
for t, a, b, n, nl, mx in STAT: print(f'{t:12s} {a:3d}/{b:<3d} {n:5d} {nl:5d} {mx:3d}')

# Aperçu de la courbe (premier thème) : niveau -> étapes / longueur
first = next(iter(LV))
print('\nCourbe de difficulté du thème', first, '(niveau : étapes, lettres)')
for n in (1, 10, 20, 40, 60, 100, 200, 300, 500, 750, 1000):
    if n <= len(LV[first]):
        a, b, d = LV[first][n - 1]; print(f'  niveau {n:4d} : {d} étapes, {len(a)} lettres ({a} -> {b})')
