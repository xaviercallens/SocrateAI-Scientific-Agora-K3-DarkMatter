// settle-dual-scale-s2.js -- workflow written 2026-11-29 (D42'). NOT RUN as a Workflow: the session's permission mode refused
// the Workflow tool (and writing under .claude/, hence this location). The same plan was executed with ordinary agents; see
// briefs/WP_KK6_*. To launch it later:  Workflow({ scriptPath: "scripts/workflows/settle-dual-scale-s2.js" })
// GOAL: settle S2 ("the Shioda-Mitani standard product maximizes tr H over the Narain points of a lattice") by a verified proof
// or a counterexample; determine the intrinsic minimum D*(T); read the orientifold-frame normalization from the sources.
export const meta = {
  name: 'settle-dual-scale-s2',
  description: 'Settle S2 (standard CM product maximizes tr H over the Narain points of a lattice): prove or refute, find D*(T), read the orientifold-frame normalization; adversarially verify every proof',
  phases: [
    { title: 'Attack', detail: 'two provers, one counterexample hunter, one D* agent, one source reader' },
    { title: 'Verify', detail: 'two independent skeptics (logic, numeric) per claimed proof or counterexample' },
  ],
}

const CONTEXT = `
Setting (established by exact computation; see briefs/WP_KK4_*.md and briefs/WP_KK5_*.md): binary forms (A,B,C), D = 4AC - B^2 > 0;
a CM curve = a proper class of primitive forms of discriminant -f^2|d_K|; S = A + C of its reduced form; d(tau) = 2S/sqrt(D).
For a lattice T = m Q0 the Narain points of T (T^2, no Wilson lines) are the products E1 x E2 with gcd(f1,f2) = f0, f1 f2 = m f0^2
and classes multiplying to [Q0]; tr H = 4 S1 S2/(f1 f2 |d_K|). Standard product = ([Q0] of conductor f0, principal class of
conductor m f0). S2: the standard product maximizes S1 S2. Verified for all 619 lattices with det <= 300.
Exact code to import (do not modify): checkers/check_KK2_*.py, check_KK4_*.py, check_KK5_*.py. Exact arithmetic only.
An incomplete proof must be reported as incomplete with the exact gap.`

const PROOF = { type: 'object', properties: { status: { type: 'string', enum: ['PROVED', 'PARTIAL', 'FAILED', 'COUNTEREXAMPLE_FOUND'] },
  statement: { type: 'string' }, proof: { type: 'string' }, gaps: { type: 'array', items: { type: 'string' } },
  numerical_checks: { type: 'string' }, counterexample: { type: 'string' } },
  required: ['status', 'statement', 'proof', 'gaps', 'numerical_checks', 'counterexample'] }
const TEXT = { type: 'object', properties: { report: { type: 'string' }, found_counterexample: { type: 'boolean' } }, required: ['report'] }
const VERDICT = { type: 'object', properties: { holds: { type: 'boolean' }, severity: { type: 'string', enum: ['none', 'minor_fixable', 'real_gap', 'wrong'] },
  first_failing_step: { type: 'string' }, explanation: { type: 'string' }, checks_run: { type: 'string' }, repaired_statement: { type: 'string' } },
  required: ['holds', 'severity', 'first_failing_step', 'explanation', 'checks_run', 'repaired_statement'] }

phase('Attack')
const [prim, gen, hunt, dstar, sen] = await parallel([
  () => agent(CONTEXT + '\nPROVE or refute S2 for primitive T: S(a)S(b) <= S(ab)S(P) in one form class group. Test every lemma exactly up to D = 3000.',
    { label: 'prover: primitive', phase: 'Attack', schema: PROOF, effort: 'high' }),
  () => agent(CONTEXT + '\nPROVE or refute S2 for non-primitive T (mixed conductors); a complete reduction to the primitive case counts as PARTIAL.',
    { label: 'prover: general', phase: 'Attack', schema: PROOF, effort: 'high' }),
  () => agent(CONTEXT + '\nHUNT a counterexample to S2 far beyond det 300 with a fast class-group enumerator, cross-validated on all 619 lattices with det <= 300 against check_KK5 all_points(300). Report coverage exactly and the cases with ratio closest to 1.',
    { label: 'hunter', phase: 'Attack', schema: TEXT }),
  () => agent(CONTEXT + '\nDetermine the intrinsic minimum D*(T) = min tr H over the points of T: structure of the minimizer, bounds, families with D* -> 4, is D* bounded above? Separate what is proved from what is data.',
    { label: 'D*(T)', phase: 'Attack', schema: TEXT, effort: 'high' }),
  () => agent(CONTEXT + '\nRead the orientifold-frame dictionary (Sen hep-th/9605150; Aspinwall-Kallosh hep-th/0506014 section 2.3; Braun-Kimura-Watari 1401.5908 eqs. (92)-(97)) and its alpha-prime normalization with the SO(8)^4 Wilson lines; exact quotes, equation numbers, pages; say NOT FOUND where it is not found.',
    { label: 'reader: orientifold frame', phase: 'Attack', schema: TEXT }),
])

phase('Verify')
const claims = [prim, gen].filter(Boolean).filter(p => p.status !== 'FAILED')
const LENSES = ['logic: referee the argument line by line and find the first step that does not follow',
  'numeric: extract every lemma and test it exactly with your own implementation up to D = 4000; then test the final statement']
const verified = await pipeline(claims, c => parallel(LENSES.map(L => () =>
  agent(CONTEXT + `\nAdversarially verify (default holds=false if uncertain). Lens -- ${L}.\nStatement: ${c.statement}\nAdmitted gaps: ${c.gaps.join('; ')}\nArgument:\n${c.proof}`,
    { label: 'verify', phase: 'Verify', schema: VERDICT, effort: 'high' }))).then(vs => ({ statement: c.statement, verdicts: vs.filter(Boolean) })))

return { prim, gen, hunt, dstar, sen, verified }
