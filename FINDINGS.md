# Findings

The literal released first-round votefunc selects a candidate with fewer than the maximum votes in 480 of 35,280 prospectively fixed authored fixtures. There are 240 violations among 6,048 six-voter fixtures and 240 among 11,880 eight-voter fixtures. The 8,712 two-through-five controls and 8,640 seven-voter fixtures have zero violations. The count-gated version matches the maximum-count reference on all 35,280 fixtures.

Default fixture 12961: votes (2,2,1,1), block order A,B,C,D and confidences (.10,.20,.30,.40). The released candidate list is A,B,D: its loop adds the right-hand member of every adjacent equal-count pair, including the lower pair C,D. It chooses D with one vote. The maximum-count reference permits only A,B and chooses B with two votes. With equal confidences and reversed block order, fixture13032 also demonstrates the source candidate traversal order; all exact winners are retained.

The reference mismatch count equals the lower-count winner count (480); no additional harmless maximum-count tie differences occur in this fixed cohort. The source function is unchanged and hash-checked. The predictor/context/shuffle environment is controlled, and no Coq tactic or neural model is executed. These are ranking-contract outcomes, not proof successes or measured calibration.

The paper’s main five-model ensemble is not shown to change. The audit does not evaluate later rounds, arbitrary per-model confidence assignments, negative scores, empty prediction lists or proof-search runtime. This standard plurality correction is not a new aggregation algorithm. No upstream issue or pull request has been submitted and no acceptance claimed.

The independently written analytic checker initially failed because it reconstructed equal-confidence source traversal by last model occurrence rather than candidate-list order. The first failure is retained. Only the checker reconstruction changed; source, protocol, cohort and raw outputs stayed fixed. The corrected checker verifies every row and rejects four corruptions. Same-environment replay is byte-identical, not fresh-environment or external review.

The large benchmark-results archive was requested before the selected study but is not an input. Its original read timeout/partial file and ranged recovery are preserved privately; no result outcome is inspected or scored for this study.
