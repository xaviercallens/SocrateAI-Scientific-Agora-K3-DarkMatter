# Consigne V2 (Gemini, autre machine) — jouet « monde miroir », 22 dec. 2026
Role : verificateur. Ne modifie rien, ne pose aucun palier. Producteur : Claude (famille differente).
1. Lis PREREG_MIR1.md, MIR1b, MIR2, MIR2b dans cet ordre ; verifie les sha256 du README.
2. Reecris le modele avec TON code (autre integrateur, autre langage si possible) a partir des equations de PREREG_MIR1.md
   et de la bascule compacte de MIR2b. N'ouvre mir_d.py qu'apres avoir tes propres nombres.
3. Rejoue : refA, m3, m6, m10, m6_g0.9, r3, pour log10 R = 1 ; 2,25 ; 3 ; 5. Attendu a 2 % pres : voir RESULT_MIR2b.json.
4. Controles a refaire : plancher analytique 4,40 x (3,91/g)^(4/3) ; R = 0 (entropies conservees) ; contact jamais coupe (T' = T).
5. Mutants (chacun doit changer le resultat ou faire echouer un controle) : signe de J inverse ; porteurs jamais supprimes ;
   bascule tanh a R = 1e10 (doit redonner la dependance a la tolerance).
6. Verifie a part : l'integrale 192/pi^4, le coefficient de boucle alpha/(3 pi) et sa source (Kopp, Niro, Schwetz, Zupan 2009, a retrouver),
   la table g_vis contre une table publiee, les bornes 0,14 et 0,107 dans leurs articles.
7. Verdict : accepte / accepte avec notes / refuse, avec les ecarts chiffres.

## Complement MIR3 (a faire en priorite)
8. Lis PREREG_MIR3.md. Verifie Borsanyi2016_tableS2.txt et SS2018_table1.txt contre les articles 1606.07494 et 1803.01038.
9. Rejoue la ligne coherente r(m) pour m = 3, 5, 6 avec les deux tables. Attendu : 0,156/0,157 ; 0,135/0,137 ; 0,133/0,135 (a 2 %).
10. Conteste la relation m_N = 0,8 GeV + m_pi au-dela de 0,76 GeV et T_c(m_pi) : quel r pour m = 6 ? Le verdict a 0,14 en depend.
