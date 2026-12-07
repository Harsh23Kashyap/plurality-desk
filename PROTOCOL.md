# Prospective protocol: Plurality Desk

Frozen before executing any outcome profile, 7December2026. Source ProofCoop DOI10.1145/3744916.3787783, OSFqeyk9 released proverbot9001 archive SHA256b434b09315b046244a7dc29ba78ccc91edd1051267a942bfad1b95d6e02f3061. The literal votefunc at src/search_strategies.py lines1345–1407 has SHA25666e5f1049736f9740fac61d4eef08b8c44b5c415977d986865ee40aeed4cf456. Source inspection suggests its tie candidate set can include a lower-count tied group. This is a code-driven hypothesis, not a blind discovery.

## Fixed cohort and budget

Use four distinct tactic labels (intros,unfold,simpl,auto) and every ordered nonnegative vote histogram summing to m for m=2..8. There are490histograms. For each histogram, use all24permutations of tactic-block order and three positive rational confidence profiles: increasing[.10,.20,.30,.40], decreasing[.40,.30,.20,.10], equal[.25,.25,.25,.25]. Retain repeated cases caused by empty blocks. Total35,280ordered first-round fixtures. This is complete for these histogram/block/confidence choices, not exhaustive over arbitrary real confidences, all per-model score assignments or complete multi-round searches. The main paper has five component models;2..5are boundary controls and6..8are generalization stress cases outside its main ensemble count.

Execute exactly one round (args.max_attempts=1) of the unmodified released function. Feed each mock predictor its one fixed top suggestion. Context truncation is an identity stub; no Coq/context reasoning occurs. Replace only random.shuffle’s environment with a no-op so each block order is a deterministic valid realization of a shuffle. The function text itself is unchanged and its hash checked. Other required globals are Counter,time and a transparent prediction tuple. No model weights, neural inference, Coq, GPU or original benchmark proof run. No negative-score/empty-list/duplicate-tactic edge case is in the cohort.

## Controls, extension and endpoints

Reference control: restrict confidence tie-breaking to candidates with maximum vote count, using the released function’s >= traversal tie rule among eligible heads. Extension: explicitly gate each candidate by count==max_count before confidence tie-breaking. This is a standard plurality implementation correction, not a new aggregation algorithm.

Primary endpoint: count fixtures where released output has strictly fewer votes than the maximum. Compare reference and count-gated implementation on the identical fixture; report exact mismatch/violation counts overall and by model count. Secondary: count differences even when both choices are max-count ties; distinguish harmless tied outcomes from lower-count winners. Preserve both winners, winning vote count, max count, histogram, block order and score profile for every fixture. No chosen label is assumed to be a correct proof tactic; vote support is a ranking contract, not correctness or calibration.

Hypothesis: released first-round code matches the maximum-vote contract for2..5voters but can violate it for6..8when a lower-count tied block is appended to the tie set. A negative result is valid. Do not infer any changed result for the paper’s five-model benchmark or claim a proof-success improvement. No statistical interval: this is a complete fixed finite cohort with exact integer/rational decisions.

## Verification and preservation

Runner executes the literal released function with a deterministic environment, plus the explicit reference/count-gated control. A separately written checker computes winners from histogram maximum and lexicographic confidence/last occurrence keys; reconstructs the source candidate-set behavior analytically from Counter-order counts, without importing the source function or runner. Validate every row and denominator; reject altered winner/vote/input/missing-row corruptions. Re-run the same environment for byte equality. Keep source licensing and excerpt provenance in public release under GPLv3 with the full license. No fresh-environment or external-review claim.

The large released benchmark-results download is acquisition-only and is not an input to this selected audit. No outcome from that archive has been inspected or scored. Preserve completed source/code checksums and the first timeout/partial transfer. Do not relabel this audit as an empirical ProofCoop replication.
