# K3-SEL-F1 : le dossier formel apparié (X₃, X₄, points de Fricke)

**Date :** 2026-12-07 · **Pour :** T0 (Xavier) · **Statut :** assemblage décidé par D45′ (`briefs/T0_DECISIONS_2026_12_07_STREAM2.md`).
Ce brief ne classe rien, n'attache aucune observable et ne modifie ni C6, ni le ledger. Aucun énoncé Lean cité ici n'a été
relu par T0 pour cet usage : c'est le point F1-r, encore dû.
**Lu à :** K3-DarkMatter `b320b3d` · LeanMaster `origin/main` = `7975824` · DualScaleSimulator branche
`vf/k3-sel-f1-2026-12-07`.

## 1. Tableau bras contre bras

Les colonnes « Stream 2 » sont des champs de `data/certificates/CM_POINTS_RHO20.json` (tier B), lus aujourd'hui. Les colonnes
« Lean » sont des théorèmes de LeanMaster, module `DualScaleDyons`, fichier `RankJump.lean`. Les axiomes sont ceux imprimés par
l'audit relancé aujourd'hui (§2).

| | X₃ (sélectionné) | X₄ (contrôle) | repli s7, a | repli s7, b | repli s10 |
|---|---|---|---|---|---|
| famille, z | cooper_s7, ∞ | cooper_s10, ∞ | cooper_s7, 1/27 | cooper_s7, −1 | cooper_s10, 1/16 |
| v (Stream 2 : `v`) | (14, −14, −5) | (10, −10, −3) | (1, −1, 0) | (2, −4, 1) | (1, −1, 0) |
| −v² (`minus_v2`) | 42 | 20 | 2 | 2 | 2 |
| div(v) (`div_v`) | 14 | 10 | 1 | 2 | 1 |
| `v_is_reflective` | **false** | true | true | true | true |
| forme réduite de T (`T_X_reduced_form_abc`) | (1,1,1) | (1,0,1) | (1,0,7) | (1,1,2) | (1,0,10) |
| D | −3 | −4 | −28 | −7 | −40 |
| théorème Lean | `s7_z_infinity` | `s10_z_infinity` | `s7_z_1_27` | `s7_z_minus_1` | `s10_z_1_16` |
| ce que le théorème établit | v², une ℤ-base saturée de v^⊥, sa matrice de Gram, et l'appartenance de la forme à `reducedForms` | idem | idem | idem | idem |
| axiomes imprimés par l'audit | `propext`, `Classical.choice`, `Quot.sound` | idem | idem | idem | idem |

Chemins des champs : `families.cooper_s7.locus_hits.infinity[0]`, `families.cooper_s10.locus_hits.infinity[0]`,
`families.cooper_s7.locus_hits["1/27"][0]`, `families.cooper_s7.locus_hits["-1"][0]`,
`families.cooper_s10.locus_hits["1/16"][0]`.

**Énoncés communs aux deux bras (LeanMaster) :**

| énoncé | théorème | fichier | axiomes imprimés |
|---|---|---|---|
| 4ac − b² > 0 force 4ac − b² ≥ 3 | `discriminant_gap` | `AttractorCharges.lean` l. 133 | `propext`, `Quot.sound` |
| une seule forme réduite à D = 3, une seule à D = 4 ; aucune des deux n'est de Kummer | `most_attractive` | `WhichK3.lean` l. 81 | aucun |
| −3 est un carré modulo 28 | `neg_three_is_square_mod_28` | `RankJump.lean` l. 241 | `propext` |
| −3 n'est pas un carré modulo 40 | `neg_three_not_square_mod_40` | `RankJump.lean` l. 245 | `propext` |
| les charges du « plus petit trou noir » donnent la forme (1,1,1) | `smallest_black_hole` | `AttractorCharges.lean` l. 145 | `propext` |

**Lignes sans équivalent dans l'autre bras (à connaître avant tout protocole « même protocole ») :**
- `v_is_reflective` vaut `false` pour X₃ et `true` pour X₄ et pour les trois points de Fricke. C'est un champ du
  certificat ; je ne lui donne aucune lecture.
- `smallest_black_hole` porte sur la forme (1,1,1). Je n'ai pas cherché de façon systématique un énoncé jumeau pour
  (1,0,1) dans LeanMaster ; `attractor_tau` et `TrappingObstruction.lean` mentionnent le cas D = −4. À établir avant de
  dire que les deux bras ont le même dossier de charges.
- D'après le brief d'options (non revérifié ici), le modèle explicite d'Inose (`INOSE_MODEL_M7.json`) n'existe que pour
  la polarisation M₇, donc du côté de X₃, et aucun modèle explicite n'est au dossier pour X₄.
- L'enregistrement Narain KK4 diffère entre les deux réseaux (`SELECTOR.md` §3, « seen before this protocol »).

## 2. F1-g : les portes relancées sur `DualScaleDyons`

Relancées par un agent distinct de celui qui a écrit ces preuves, mais de la même famille de modèles (G5 : pas de
vérificateur indépendant au sens strict). Arbre de travail neuf sur `7975824`, artefacts `DualScaleDyons` supprimés puis
recompilés.

| porte | code de sortie | résultat |
|---|---|---|
| G1, `lake build DualScaleDyons` | 0 | 8805 jobs ; 26 modules recompilés |
| G2, `tools/sorry_grep.py` | 0 | rien trouvé |
| G3, `tools/axiom_audit.py` | 0 | 184 théorèmes audités, 0 en échec ; ni `sorryAx` ni `Lean.ofReduceBool` |
| G4, `tools/statement_lock.py --check` | 0 | verrou conforme ; le fichier racine `DualScaleDyons.lean` n'a pas d'entrée de verrou |
| contrôle négatif | G1 0, G2 1, G3 1 | un `sorry` ajouté fait rougir G2 et G3 ; un énoncé verrouillé modifié fait rougir G4 (code 1) ; tout revient à 0 après retrait |

Je n'ai pas relancé ces portes moi-même : les chiffres ci-dessus sont ceux du rapport de l'agent.

## 3. F1-d : l'enregistrement des lignes de flux (boucle, DualScaleSimulator)

Module nouveau `vacua_filter/lean/VacuaFilter/K3SelRecord{Statements,Proofs}.lean`, 14 théorèmes sur la liste certifiée des 56
lignes. **Record, jamais une porte ; énoncés nouveaux, non relus par T0 ; hors du verrou `FROZEN.json`.**

| énoncé | contenu |
|---|---|
| `k3sel_x3_diagonal_fluxes` | les lignes dont les deux formes valent (1,1,1) portent les flux 3, 9, 12, 21 |
| `k3sel_x4_diagonal_fluxes` | les lignes dont les deux formes valent (1,0,1) portent les flux 4, 8, 16, 20 |
| `k3sel_min_flux` | aucun flux en dessous de 3 ; une seule ligne à 3 : (1,1,1) avec (1,1,1) |
| `k3sel_base_rate` | les 19 formes réduites de discriminant ≤ 24 de la boîte apparaissent toutes comme facteur d'une ligne (à conjugaison simultanée près) |
| `k3sel_diagonal_first_is_disc` | **pour chacune des 19 classes, le plus petit flux d'une ligne q × q est le discriminant de q** |

**Ce que le dernier énoncé change.** L'ordre « flux 3 pour (1,1,1), flux 4 pour (1,0,1) » n'est pas une information
indépendante du sélecteur : c'est le discriminant, relu à travers une règle qui vaut pour les 19 classes. L'accord entre
l'ordre des flux et l'ordre des discriminants est donc forcé dans ces données, et ne corrobore rien. `SELECTOR.md` §3 le
déclarait « très probablement forcé » ; c'est maintenant un énoncé vérifié par le noyau, sur ces 56 lignes.

Les deux listes concordent avec `KK1_K3xK3_FLUX_CENSUS.json:result.census`, relu aujourd'hui (les huit lignes diagonales,
toutes avec `orientifold_reading = false`).

Portes du paquet, relancées par le coordinateur (Simulator PR #27) : `tools/lean_gate.py` code 0, avec 268 jobs et 348
théorèmes audités dont 0 en échec ; `tools/check_frozen.py` code 0.

## 4. Ce que ce dossier ne prouve pas

- Qu'une de ces surfaces est physique, préférée ou « la » K3 du programme.
- Que (1,1,1) ou (1,0,1) est le réseau transcendant d'une surface donnée : en Lean ce sont des triplets d'entiers ; le lien
  avec X₃ et X₄ passe par `CM_POINTS_RHO20.json` (tier B) et par Shioda–Inose (tier L).
- La complétude des 56 lignes (tier B, checker Python) et le fait qu'une matrice témoin soit un flux supersymétrique
  (tier L).
- Que la boîte de `k3sel_classes` contient toutes les formes réduites de discriminant ≤ 24 : l'argument est en
  commentaire, pas au noyau.
- Quoi que ce soit sur le niveau 2 du critère d'échec : il reste « inconclusive »
  (`briefs/STREAM2_K3_SEL_T1_READING_2026_12_07.md` : aucune traduction trouvée).

## 5. Dû

1. **F1-r** : ta relecture des énoncés cités aux §1 et §3 (disent-ils ce que `SELECTOR.md` leur fait dire ?).
2. Une question pour toi : la charte de la boucle (`vacua_filter/README.md` §3) dit qu'aucune sortie de la boucle n'entre
   dans un certificat, un ledger ou un manuscrit des Streams 1 à 3. Ce brief **cite** l'enregistrement F1-d sans en faire
   un certificat Stream 2. Si tu préfères qu'il ne soit pas cité ici du tout, une phrase suffit et je retire le §3.
3. L'entrée de F1-d dans le verrou `FROZEN.json` est un geste humain (`check_frozen.py --write`) ; le rapport du Simulateur
   en donne le patch.

---
*Generated-by: Claude (Fable 5.2), 2026-12-07 | Verified-by: champs de `CM_POINTS_RHO20.json` et de
`KK1_K3xK3_FLUX_CENSUS.json` relus par le coordinateur à `b320b3d` ; énoncés Lean lus à la source ; portes LeanMaster :
rapport de l'agent, non relancées par le coordinateur ; portes du paquet `vacua_filter` : relancées par le coordinateur sur la branche `vf/k3-sel-f1-2026-12-07` (Simulator PR #27) : `tools/lean_gate.py` code 0 (268 jobs, 348 théorèmes audités, 0 en échec), `tools/check_frozen.py` code 0 | Reviewed-by: T0 N*
