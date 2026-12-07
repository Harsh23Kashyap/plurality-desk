# Plurality Desk

A first-round contract audit of ProofCoop’s released voting function. Inspect how a lower-count candidate can enter its confidence tie-break set, compare a count-gated reference, and export the exact saved fixture with source identifiers.

The complete authored cohort has 35,280 fixtures: 490 ordered vote histograms for two through eight voters, 24 tactic-block orders and three positive confidence profiles. The released function chooses a lower-count winner in 480 fixtures, all at six or eight voters. No violation occurs in the two-through-five controls or seven-voter fixtures. The count-gated version matches the reference throughout. See FINDINGS.md for exact denominators and a witness.

The paper’s main five-model benchmark is not shown to change. No model inference, Coq proof, empirical benchmark replication or proof-success improvement is claimed. The finding concerns one released function’s first-round vote-count contract.

## Reproduce

Python 3.12 or later; standard library only.

```sh
python3 check.py
python3 run.py
python3 check.py
python3 build.py
python3 -m http.server 8000 --directory website
```

baseline_vote.py contains an attributed literal upstream function excerpt under GPLv3. Its function text is checked against the frozen source hash. Only its environment is stubbed: fixed predictor outputs, identity context truncation and a deterministic valid shuffle realization. run.py executes it against the sealed cohort and explicit count-gated control. check.py independently reconstructs integer outcomes without importing the runner or upstream function. Its first failed reconstruction is described in FINDINGS.md. Four corruptions are rejected; same-environment replay is byte-identical.

PROTOCOL.md and inputs.json were sealed before scoring. Complete compact rows and column names are in results/study.json. The whole-file evidence hash includes the trailing newline and is distinct from the input and source-function hashes. Website bars and candidate-list explanations are display reconstructions; winners come from saved source executions.

Full GPLv3 license and source attribution are in LICENSE and NOTICE.md. See SOURCES.md, QUALITY.md and PUBLICATION_MANIFEST.json for acquisition, scope and release limits.
