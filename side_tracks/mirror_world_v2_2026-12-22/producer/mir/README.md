Jouet « monde miroir » (palier X, producteur Claude, V2 due). Ordre de lecture :
MIR1  : aucun verdict (normalisation).  MIR1b : seuil trop lache ; valeurs au-dela de log10 R = 6 retirees.
MIR2  : partie thermique sans verdict.  MIR2b : controles passes, mais table g_vis approchee et rapport r fixe : REMPLACE par MIR3.
MIR3  : tables publiees (Borsanyi 2016, Saikawa-Shirai 2018) et r lie a la masse des pions. RESULTAT EN VIGUEUR.
MIR4  : nombres de baryons inegaux (eta), limites LZ. Prolonge MIR3 sans le changer. Rejouer : python3 go_f.py (~5 min).
V2    : Gemini, 22 dec. MIR3 et MIR4 thermique acceptes avec notes ; MIR4 detection directe REFUSE.
MIR4b : corrections de la V2 reunies + eta < 0,3. RESULTAT EN VIGUEUR pour la detection directe. V2 due. python3 go_g.py (~1 min).
PHM1  : photon miroir massif (piste 1). PREREG_PHM1, ADD_PHM1, phm.py (~1 min). V2 due.
Rejouer : python3 go_e.py (~2,5 min, 2 coeurs) ; taux et detection directe : fin de go_c.py.
76fb4ce2d821a481aea86bcd5b1679932fab39b394ec8e423bb8120484c0ac7c  PREREG_MIR1.md
c2dd1a7ef99b3442370452ee7bce221ed930eb970f4e13f7f3ccfda28162bc81  PREREG_MIR1b.md
87f6f2f76fac65709e7891755f5fbe257b0c5fc205947faccaf4373b86235438  PREREG_MIR2.md
20d311ccaecb274c42869be25e67b9ccb6d7960eabe5b8dc63b2fa031291ad8e  PREREG_MIR2b.md
9547763b2d4c9937c606fb3c1c5352676a9eaac931e48969ffebdcc34fbffbf7  PREREG_MIR3.md
42410fe39e30b77b2d0f490d4968155109f999a5e784750e1327771299ed13ae  PREREG_MIR4.md
b2fb7fe4ded21a6e86b5cc55c8267213238611c33ed51d9cb57802991503a40d  PREREG_MIR4b.md
cfa111a3b8e3e69d5022e4f2ec0bcc2d9ece36a8dde7b570afca8fe37a135ea7  PREREG_PHM1.md
b19b09325445457a2129269520e056d0fd66f7ba39bc71556546a7a30e964fae  ADD_PHM1.md
88739b5434130d48a96e37efb5fceb225830a1c0f38fb3cfaefcf3a4e20227b3  mir.py
5d588a50032d4cd4b5f107ea112cbb76d21e69497f9fee2e6392f8252e480ccf  mir_b.py
bef91f238d072f5c14fbb495e29c6595a7f300d18ff9a9d0c4418cf27319c835  mir_c.py
93f9d0c6786610d42bf13d77507ffc15c72bc7d57892f618922e8d6afae31e3d  mir_d.py
3ad2be4b4cd34c43d6829196a2ca14b0c19cc3a0de00a68db8914139f6ae2f5c  mir_e.py
5f3991dc8bd40b096778313c053ec5145083a099ccafd24199ceba5b62d53815  go.py
b6888dea5cb6dc03777cc4d665f258360b50d37f4542bbce785e1710dd977653  go_b.py
236825e34c9477d95e87381f002ed22af0e74892e6370d22efdcfc82bd642d1a  go_c.py
03a03fac104b8988492c80bc073b565fc99f315ad8639875a97a98fa280b27ca  go_d.py
c93cec72dd57361d2ad56268ee85d706ccf9ddbf42d0701863bbad5ae7f2de65  go_e.py
f0ac48892ceaaac23b36544ca57319d92cb562852e71a4b323086c87a79ebc3b  go_f.py
12930be3313be120705a87342794bed92518f04d76978fe6a57c85ae2c70423c  go_g.py
d0e1f679ea87b7240134879874f83cdf7b94cb2df568cf8aa007ae74474cbe67  sens_g.py
b1a66b1d2f886afa6be68056f016dc4821c5e7f9091c6dd1c9c6889a1f691df3  phm.py
d507b3d57f887a124d67637c287166c65adc1f748c6225ccc3256ca158664189  diag_phm.py
1610c4d0d15e49735641d8bdd44955923346279fad10aa72b198a4d0aa7eb65c  Borsanyi2016_tableS2.txt
1b1ad7a944700fa6324323623afa3a6856351274d9e2ccb305c4513f01efa9cf  SS2018_table1.txt
209af189fb94552d42f1063cc05857339dfe4a7e38313a4e62556f0c72e7b773  RESULT_MIR1.json
f9be3a59df275e11891c3dffd9efdd6acee7d702ac58eb5415a8cbcf76dd6441  RESULT_MIR1b.json
93e735bd588563b6506cd40781277e0498c04bc081fe76c5354287c6dc72adae  RESULT_MIR2.json
ce0287ef47f8840437d0593641142817b7e907c6ae473d50535459f54b4d3b7f  RESULT_MIR2b.json
3517279674b09776286ed832b0d1c97e84e270ea40ca258da122d1d87f42c0d2  RESULT_MIR3.json
6ae907c8008206ab148dd8847f29bd4c6428d15b3c9524f2ed3a725e96774058  RESULT_MIR4.json
0963beef3ff7c44f99fdd910fed7655b278867106c5f081e47d4448933d543d1  RESULT_MIR4b.json
c4ec76e6e2cd2865f0520ef80c4a4a28c39484aace9af5f464525c51ec9d8ab3  RESULT_PHM1.json
73d68608314ed325efe9c8057a5a319ed3d60a52cd431bf65a871231ea07f153  SENS_MIR4b.txt
badb40b765acb95db77b1b0a764a552ebdc158ceec74c274bd593eb39af91912  v2_gemini/V2_NUMBERS.json
7f834b3ac13b3d0d0ead132858086fe2115fdcae286e0979a5648a99763f066c  v2_gemini/V2_REPORT.md
bb37613f4f41895ab5fda6309f2010ad7acff7494d12c8594a0f37d87e871259  v2_gemini/f5a88f5b-phase_d_results.txt
