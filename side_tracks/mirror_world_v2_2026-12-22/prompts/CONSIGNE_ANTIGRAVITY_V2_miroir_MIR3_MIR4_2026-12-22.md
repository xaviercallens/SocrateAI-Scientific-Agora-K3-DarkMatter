# CONSIGNE ANTIGRAVITY (agy, Gemini) — V2 du modèle « monde miroir », MIR3 + MIR4
22 décembre 2026. Propriétaire : Xav (SocrateAI Lab). Producteur : Claude. **Tu es le vérificateur, d'une autre famille de modèles.**
Cette consigne est autonome et remplace `CONSIGNE_GEMINI_V2_miroir_2026-12-22.md` et `COMPLEMENT_GEMINI_MIR4_2026-12-22.md`.

## 0. Ton rôle et tes limites

- Tu vérifies, tu contestes, tu écris ce que tu trouves. Tu ne corriges aucun fichier du producteur.
- Tu ne poses **aucun palier** (A, B, L, C, X, R). La pose est à Xav.
- Tu ne pousses rien sur GitHub, tu ne publies rien, tu ne contactes personne.
- Tu ne touches pas aux fichiers de Téléchargements : tu copies, puis tu travailles sur la copie.
- Un contrôle impossible (outil absent, page inaccessible) s'écrit **« non fait »**, jamais « passé ».
- Un désaccord avec le producteur est un bon résultat. N'ajuste pas ton code pour retomber sur ses nombres.
- Ne fais aucun lien avec 691, H-F, Riemann, l'échelle Planck–Hubble ou l'énergie noire holographique.

## 1. Installation et règle d'aveugle

Seule l'archive **`Miroir_MIR4_2026-12-22.zip`** est nécessaire : elle contient aussi MIR1, MIR2 et MIR3.

```bash
D="$HOME/Downloads"; [ -d "$D" ] || D="$HOME/Téléchargements"
ls -la "$D"/Miroir_MIR*.zip
sha256sum "$D"/Miroir_MIR4_2026-12-22*.zip      # macOS : shasum -a 256
# attendu : c50cc3a8f2347c174d076bb87623dd61b7da4212d32e302a6a1317633fc9ee7c
mkdir -p ~/miroir_v2/aveugle ~/miroir_v2/producteur && cd ~/miroir_v2
cp "$D"/Miroir_MIR4_2026-12-22*.zip archive.zip
unzip -j archive.zip 'miroir/Borsanyi2016_tableS2.txt' 'miroir/SS2018_table1.txt' -d aveugle
python3 -m venv .venv && . .venv/bin/activate && pip install numpy scipy mpmath
```

Si l'empreinte diffère, **arrête-toi et signale-le**.

**Règle d'aveugle.** Pendant les phases A et B, n'extrais et n'ouvre rien d'autre de l'archive : ni `PREREG_*`, ni `mir*.py`, ni `go*.py`, ni `RESULT_*`, ni `README.md`. N'ouvre pas non plus les documents Claude de Xav. Tout ce qu'il faut est ci-dessous. Si tu as déjà vu des résultats (session précédente, par exemple), écris-le en tête du rapport : la V2 reste utile, mais elle n'est plus aveugle.

## 2. Phase A — le modèle thermique, avec ton propre code

Autre intégrateur que BDF de scipy si possible ; autre langage bienvenu (Rust, Julia, C++). 

**Constantes.** M_Pl = 1,22e19 GeV ; T_c = 0,155 GeV ; T_c' = r·T_c ; K = 2π²/45.

**Entropies** (unités naturelles) :
- visible : s(T) = K·g_s(T)·T³, avec g_s tirée d'une table publiée (ci-dessous) ;
- sombre : s'(T') = K·[2 + g_c(T')]·T'³. Le 2 est le photon miroir sans masse.

**Porteurs du contact** : g_c(T) = 37·w(T) + 3·(1 − w(T))·f(m/T), avec m = m_r·T_c' la masse des pions.
- w(T) = u³(10 − 15u + 6u²), u = (T − 0,9·T_c')/(0,2·T_c') borné à [0 ; 1].
- f(x) = [45/(4π⁴)]·∫₀^∞ u²·[E + u²/(3E)]/(e^E − 1) du, E = √(u² + x²). C'est l'entropie d'un boson massif, normée à f(0) = 1.

**Expansion** : H = √[(8π/3)·(3/4)·(T·s + T'·s')]/M_Pl. H₀ est H évalué à T = T' = T_c'.

**Échange** : ρ_c(T) = (3/4)·K·g_c(T)·T⁴ et J = R·H₀·(T/T_c')⁵·[ρ_c(T) − ρ_c(T')].

**Équations**, avec N = ln a :
- T·d(s·a³)/dN = −(J/H)·a³ ;
- T'·d(s'·a³)/dN = +(J/H)·a³.

**Départ** T = T' = 3·T_c'. **Arrêt** à T = 4 MeV.

**Sortie** : X = [s'(T')/K · (3,91/2)/g_s(T) / T³]^(1/3), puis ΔN_eff = (8/7)·(11/4)^(4/3)·X⁴.

**Tables de g_s** (vérifie chaque nombre contre l'article, pas seulement le fichier) :
- B : Borsányi et al., arXiv:1606.07494, tableau S2. Colonnes : log10(T/MeV), g_ρ, g_ρ/g_s. Spline cubique sur les deux, puis g_s = g_ρ/(g_ρ/g_s).
- SS : Saikawa et Shirai, arXiv:1803.01038, annexe C, tableau 1 (colonnes a, b, c, d) pour T ≥ 120 MeV ; formule C.4 en dessous.

**À calculer.** Pour chaque cas, balaye log10 R de 0,5 à 6 par pas de 0,25 au plus. Donne la courbe, le minimum, et l'intervalle de R où ΔN_eff < 0,14 et < 0,107. Fais tout avec B **et** SS.

| Bloc | m_r | r |
|---|---|---|
| A1, nombres égaux | 2 ; 3 ; 4 ; 5 ; 6 | 5,24 ; 4,62 ; 4,14 ; 3,75 ; 3,42 |
| A2, rapport fixe | 3 ; 6 ; 10 | 5,36 |
| A3, nombres inégaux | 4 ; 5 ; 6 | r₀(m_r)/η, η = 0,8 ; 0,6 ; 0,5 ; 0,4 ; 0,3, avec r₀ de la ligne A1 |
| A4, doit échouer | 0,5 | 5,36 et 10 |

Pour A3, donne aussi le plus grand η qui atteint 0,107, pour chaque m_r et chaque table (interpolation en ln ΔN).

**Contrôles obligatoires :**
1. R = 0 : s·a³ et s'·a³ conservées à 1e-4 près.
2. Contact jamais coupé (ρ_c remplacé par (3/4)·K·[2 + g_c]·T⁴) et R = 1e9 : T' = T.
3. Plancher : ΔN_eff ≥ 4,40·[3,91/g_s(T_c')]^(4/3) dans tous les cas A1 à A4.
4. Convergence : deux tolérances (ou deux pas), écart < 1 %.
5. B et SS à moins de 5 % l'une de l'autre entre 0,13 et 1 GeV.

**Mutants** (chacun doit casser un contrôle ou changer nettement le résultat) : signe de J inversé ; w remplacé par 1 partout ; 3,91 remplacé par 10,75 ; w remplacé par une tanh de largeur 0,05·T_c' avec R = 1e10, m_r = 10, r = 5,36 (compare deux tolérances).

## 3. Phase B — le contact et la détection directe

**B1, taux.** Contact vectoriel d'échelle M entre quarks sombres et leptons : σ·v en 1/M⁴, paires sombres → paires de leptons, sans masse. Comptage : 3 couleurs, 2 saveurs sombres, 3 leptons chargés et 3 neutrinos gauches (valant chacun un demi), statistique de Maxwell-Boltzmann. Calcule le transfert d'énergie par annihilation, linéarise-le autour de T' = T_c' avec 37 degrés de liberté de porteurs, et déduis M(R) = M₁·R^(−1/4). Donne M₁ pour r = 5,36 et 3,42. Dis ce que la diffusion ajouterait.

**B2, boucle.** Établis la section efficace indépendante du spin par nucléon (xénon, Z/A = 54/131,3) pour ce contact, à partir de Kopp et al., arXiv:0907.3159, éq. 18 et 21, puis annexe A pour l'expression complète. Un baryon sombre contient trois quarks. Compare logarithme dominant et expression complète.

**B3, limites.** Masse du baryon sombre : m_B' = 5,03 GeV/η.
- XENONnT : 6,0e-45 cm² à 5 GeV. Retrouve la source et vérifie.
- LZ, 3 à 9 GeV : arXiv:2512.08065.
- LZ, à partir de 9 GeV : **table publique HEPData**, jeu « SI cross section », DOI 10.17182/hepdata.155182.v2/t1, notice `ins2841863`, version 2 (https://www.hepdata.net/record/ins2841863?version=2). Prends la limite observée **avec contrainte de puissance** ; note aussi la sensibilité médiane.

Recopie les lignes de 9 à 20 GeV dans `lz_si_9_20GeV.csv`, avec l'URL et la date. Si la page est inaccessible, écris « non fait » et demande le CSV à Xav. **Ne lis pas les valeurs sur la figure sans le dire, et n'interpole pas entre 9 et 40 GeV.**

**B4, la question décisive.** Pour η = 0,6 ; 0,5 ; 0,4 ; 0,3, m_r = 4 ; 5 ; 6 et les deux tables :
- M maximal par la chaleur (limite 0,107), avec l'annihilation seule, puis avec un taux doublé ;
- M minimal par la détection directe, avec la table LZ réelle ;
- **la fenêtre est-elle ouverte ou fermée ?** Donne le facteur M_max/M_min.

**B5, exact.** En fractions, B/(B−L) = (8N_g + 4N_H)/(22N_g + 13N_H). Vérifie 28/79 pour N_g = 3, N_H = 1. Donne la plage du rapport sombre/visible pour N_g = 3 et N_H de 1 à l'infini, à B−L égal.

## 4. Gel de tes nombres

Avant d'ouvrir quoi que ce soit du producteur, écris `aveugle/V2_NUMBERS.json` (tous tes résultats A et B), puis :

```bash
cd ~/miroir_v2/aveugle && sha256sum V2_NUMBERS.json *.csv | tee V2_NUMBERS.sha256 && date -Is >> V2_NUMBERS.sha256
```

Ce fichier ne change plus ensuite. Une erreur trouvée après coup va dans `V2_ADDENDUM.md`, daté, sans effacer l'ancien nombre.

## 5. Phase C — comparaison

```bash
cd ~/miroir_v2 && unzip -j archive.zip 'miroir/*' -d producteur && cd producteur
grep -E '^[0-9a-f]{64}  ' README.md | sha256sum -c      # tout doit être OK
```

1. Lis `README.md`, puis `PREREG_MIR1.md`, `MIR1b`, `MIR2`, `MIR2b`, `MIR3`, `MIR4`, dans cet ordre.
2. Compare à `RESULT_MIR3.json` et `RESULT_MIR4.json`. Clés : `res["B_coh6"]` (A1), `res["B_m6"]` (A2), `res["B_m6_e0.5"]` (A3) ; champs `min`, `D` (courbe, abscisses dans `lR`), `floor`, `MDD`, `win`. Préfixe `SS_` pour l'autre table. Seuil d'accord : 2 % sur les minimums.
3. Rejoue ensuite leur code : `python3 go_e.py`, puis `python3 go_f.py` (environ 3 et 5 minutes sur 2 cœurs). Fais-le **dans une copie du dossier**, car ces scripts réécrivent les fichiers RESULT.
4. Juge toi-même chaque prédiction de `PREREG_MIR3.md` et `PREREG_MIR4.md` : tenue, manquée ou non tranchée. Le producteur dit six sur six pour MIR3, et cinq sur six pour MIR4.

## 6. Phase D — contestation (la partie la plus utile)

Attaque ces hypothèses. Pour chacune : solide, fragile ou fausse, avec un nombre quand c'est possible.

1. **Masse du nucléon** m_N = 0,8 GeV + m_π. Elle est observée jusqu'à environ 0,76 GeV (arXiv:1304.6341), mais utilisée au-delà pour m_r = 5 et 6. Quel r₀ obtiens-tu avec des données sur réseau à pions lourds ?
2. **Température** T_c(m_π) = 0,176 GeV + 0,039·m_π (voir hep-lat/0401031 et hep-lat/0012023). Refais r₀ avec T_c(0) = 0,155 GeV. Le verdict à 0,14 pour nombres égaux change-t-il ?
3. **Trois pions** remplacent tout le spectre sombre. Que donne une boule de glu seule, vers 6·T_c' ?
4. **37 degrés de liberté** portent le contact, gluons compris, alors que seuls les quarks touchent les leptons.
5. **Transition** traitée sans chaleur latente, avec une largeur de 10 % de part et d'autre de T_c'.
6. **Limites** ΔN_eff < 0,14 (citée par arXiv:2512.19633) et < 0,107 (arXiv:2603.13226) : retrouve les originaux. S'appliquent-elles à un photon miroir couplé à la matière noire, ou faut-il une limite pour rayonnement en interaction ?
7. **Table SS** : son incertitude vers 1 à 2 GeV suffit-elle à changer un verdict de MIR4 ?
8. **Originalité** : cherche si la coupure du contact par le confinement sombre, avec un contact leptonique, est déjà publiée. Commence par arXiv:1609.05589, 1801.05561, 2307.04662 et les articles qui les citent.

## 7. Livrables, dans `~/miroir_v2/`

- `V2_REPORT.md`, avec cette structure :
  1. dix lignes au plus : verdict global et réponse à B4 (fenêtre ouverte ou fermée) ;
  2. aveugle ou non, machine, langage, versions ;
  3. tableau : quantité, ma valeur, valeur du producteur, écart en % ;
  4. contrôles et mutants : passé, échoué, non fait ;
  5. jugement des prédictions ;
  6. contestation, point par point ;
  7. ce que je n'ai pas pu vérifier.
- `aveugle/` : ton code, `V2_NUMBERS.json`, son empreinte, `lz_si_9_20GeV.csv`.
- `V2_miroir_2026-12-22.zip` : l'ensemble, sans `.venv` ni `archive.zip`.

**Verdict, un par bloc** (MIR3, MIR4 thermique, MIR4 détection directe) : **accepté**, **accepté avec notes** ou **refusé**.

## 8. Quand t'arrêter

- Un contrôle de la phase A échoue et tu ne trouves pas ton erreur : écris-le, passe à la suite, ne conclus pas sur A.
- Écart de plus de 2 % avec le producteur : cherche de quel côté est l'erreur, en testant terme par terme. Si tu ne tranches pas, donne les deux nombres.
- Calcul de plus de deux heures : réduis la grille et dis-le.
- Une décision que cette consigne ne prévoit pas : pose la question à Xav.

Dans ton message final : le verdict, la réponse à B4, les écarts supérieurs à 2 %, et ce qui demande une décision de Xav.
