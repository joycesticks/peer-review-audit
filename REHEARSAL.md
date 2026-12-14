# What we tested before selecting papers

**14 December 2026 • Draft 6 • Synthetic data only for the pilot calculations.**

The two internal calculations agreed. All 49 tests passed, including the optional PDF rendering test. We also exercised the private and limited reports separately on two invented pilots. Both reports gave the same decision in each exercise. Neither authorized a larger study.

| Change to the fictional input | Observed behavior |
| --- | --- |
| Two papers out of 100 contain results in both directions, other conditions met | The projection falls short. Estimation only or stop. |
| Three such papers, other conditions met | Meets the numerical projection. Resources and a separate registration are still required. |
| Either input changes after its checksum is recorded | The command exits without a decision. |
| One calculation disagrees with the other | The command withholds the decision. |
| A CSV has a duplicate header, extra field or truncated row | Rejected even when file hashes agree. |
| Swap all known disclosure labels in the balanced-agreement example | The restricted decision summary stays identical. This specific exercise does not guarantee perfect masking. |

The fictional input generator is in [test_pilot.py](test_pilot.py). [demo.py](demo.py) uses eight weakening checks and sets the paired-paper count to two and then three. [test_lock.py](test_lock.py) exercises pre-run file replacement and the summary for the decision team. [Run the checks](REPRODUCE.md) without a network connection or API key.

## One separate live query check

On 13 December 2026 (Chicago time), we sent just a count query for January 2018, outside both study years. PubMed returned 211 records as a count, an empty identifier list and the following translation. This checked the request format and translation only. It provides no study yield, eligibility or outcome information. The study export remains pending.

```text
"Nat Commun"[Journal] AND 2018/01/01:2018/01/31[Date - Publication] AND ("Humans"[MeSH Terms] OR "Mice"[MeSH Terms])
```

## Rehearsal record

- Run began at 2026-12-14T06:04:14+00:00 UTC offset shown.
- Python 3.12.16, Darwin arm64, pypdf 6.21.4, pypdfium2 5.13.0, Pillow 13.0.0.
- Tests ran in a clean temporary directory containing the listed public source files. We used no study files and no live model calls.
- The [base version](https://github.com/joycesticks/peer-review-audit/commit/3a5500a745f0b3b15621f26f8c41c073ba0efbb7) is Draft 5. The GitHub commit containing this log is the Draft 6 revision. Its exact input bytes are recorded below. The log excludes its own hash to avoid a circular reference.
- Matching implementations cannot confirm clinical judgments, licenses, staffing, model performance or the correctness of shared assumptions.

## Offline demonstration

```text
FICTIONAL DATA ONLY. No real papers, model calls or study findings.
Search replay identified one duplicate and one missing DOI among three invented records.
Task A accepted a simulated answer and treated a missing answer as an abstention.
Task B accepted a simulated answer and treated a missing answer as an abstention.
With 2 paired papers out of 100 fictional histories: Estimation only or stop. No confirmatory conclusion.
With 3 paired papers out of 100 fictional histories: Eligible to consider confirmation, subject to resources and a linked main registration.
```

<details>
<summary>Full unit test log</summary>

```text
test_ac1_and_rare_label_at_boundary (test_internal.CheckInternal.test_ac1_and_rare_label_at_boundary) ... ok
test_boundaries_and_stops (test_internal.CheckInternal.test_boundaries_and_stops) ... ok
test_cli_withholds_cross_table_and_ids (test_internal.CheckInternal.test_cli_withholds_cross_table_and_ids) ... ok
test_different_weightings_can_reverse_direction (test_internal.CheckInternal.test_different_weightings_can_reverse_direction) ... ok
test_disagreement_stops_release (test_internal.CheckInternal.test_disagreement_stops_release) ... ok
test_empty_denominator (test_internal.CheckInternal.test_empty_denominator) ... ok
test_exclusions_concealment_and_repeat_only (test_internal.CheckInternal.test_exclusions_concealment_and_repeat_only) ... ok
test_negative_sampling_weights (test_internal.CheckInternal.test_negative_sampling_weights) ... ok
test_projection_probability (test_internal.CheckInternal.test_projection_probability) ... ok
test_source_change_stops_release (test_internal.CheckInternal.test_source_change_stops_release) ... ok
test_changed_placement_does_not_reveal_contrast (test_lock.LockedDecision.test_changed_placement_does_not_reveal_contrast) ... ok
test_decision_copy_omits_private_fields (test_lock.LockedDecision.test_decision_copy_omits_private_fields) ... ok
test_duplicate_lock_fields (test_lock.LockedDecision.test_duplicate_lock_fields) ... ok
test_either_file_changed_no_summary (test_lock.LockedDecision.test_either_file_changed_no_summary) ... ok
test_malformed_input_still_rejected_with_matching_hashes (test_lock.LockedDecision.test_malformed_input_still_rejected_with_matching_hashes) ... ok
test_missing_or_invalid_lock (test_lock.LockedDecision.test_missing_or_invalid_lock) ... ok
test_preexisting_replacement_rejected_before_analysis (test_lock.LockedDecision.test_preexisting_replacement_rejected_before_analysis) ... ok
test_ac1 (test_pilot.TestGate.test_ac1) ... ok
test_duplicate (test_pilot.TestGate.test_duplicate) ... ok
test_labels (test_pilot.TestGate.test_labels) ... ok
test_low_yield (test_pilot.TestGate.test_low_yield) ... ok
test_no_early_release (test_pilot.TestGate.test_no_early_release) ... ok
test_no_ratings (test_pilot.TestGate.test_no_ratings) ... ok
test_one_below (test_pilot.TestGate.test_one_below) ... ok
test_pair_risk (test_pilot.TestGate.test_pair_risk) ... ok
test_pairs (test_pilot.TestGate.test_pairs) ... ok
test_placement_swap (test_pilot.TestGate.test_placement_swap) ... ok
test_regular (test_pilot.TestGate.test_regular) ... ok
test_second_only (test_pilot.TestGate.test_second_only) ... ok
test_sparse (test_pilot.TestGate.test_sparse) ... ok
test_threshold (test_pilot.TestGate.test_threshold) ... ok
test_training (test_pilot.TestGate.test_training) ... ok
test_unresolved (test_pilot.TestGate.test_unresolved) ... ok
test_duplicate_requests (test_workflow.Workflow.test_duplicate_requests) ... ok
test_failures (test_workflow.Workflow.test_failures) ... ok
test_frame_replay (test_workflow.Workflow.test_frame_replay) ... ok
test_misordered (test_workflow.Workflow.test_misordered) ... ok
test_missing_ledger (test_workflow.Workflow.test_missing_ledger) ... ok
test_no_article_in_screen (test_workflow.Workflow.test_no_article_in_screen) ... ok
test_no_evidence (test_workflow.Workflow.test_no_evidence) ... ok
test_no_labels (test_workflow.Workflow.test_no_labels) ... ok
test_order (test_workflow.Workflow.test_order) ... ok
test_partition_mismatch (test_workflow.Workflow.test_partition_mismatch) ... ok
test_pdf (test_workflow.Workflow.test_pdf) ... ok
test_query_drift (test_workflow.Workflow.test_query_drift) ... ok
test_registration_day (test_workflow.Workflow.test_registration_day) ... ok
test_reject_placement_leak (test_workflow.Workflow.test_reject_placement_leak) ... ok
test_requires_permission (test_workflow.Workflow.test_requires_permission) ... ok
test_roundtrip (test_workflow.Workflow.test_roundtrip) ... ok

----------------------------------------------------------------------
Ran 49 tests in 0.379s

OK
```

</details>

<details>
<summary>SHA-256 of each file used for the rehearsal</summary>

```text
c76a1e76d47e57f9df5718978c46ac2063ddc1b1f75b22ad61d4301ddacca8df  .gitignore
4b62aa0accbd9259b9e78ed33a7c199be1c2404ffda05fedc8f6aab0bae2aa53  CODEBOOK.md
a06a381d5e2d6fe0b3566e606ac728c13def47383ce02ee70e6f090b695412e0  PRIOR_WORK.md
c943b29c0cd2271ded9a6d1034a2bd7cf7249ec418b5bd421d11f392f644b12e  PROTOCOL.md
988129416026c9359eb27fb81e0557ce4f4fa5967f73a809afc5b863a14c5ca5  README.md
586faf846a4edd1ed67e8818703cae0212b8f2248d6fc63841302fc3b53a318c  REGISTRATION.md
7eaa242f856590517168c77ba1b9de9885ab7ac659dd88e8375938b14d042c2c  REPRODUCE.md
5a7fa08ee10d12b4788d0b1cfcd5172a3e887f82637236fa22b0604c59b6212a  demo.py
9d61fcd6bf5c1dd0dc191675b30c97d6712275afa61bd6e36dda2bdb827f4b25  extract.py
757d7e28232b6a510d3a34f0e9273c7e186b3f902a48cde3b401e77f7939541f  forms.py
d3f4cf13ef23c2aa9aaf9d22e8463375379b2b8fd0c213eff20beee089d19852  model-instructions.txt
504828a0935c473f4dbe5c0dcfe9d8442593be4922014b6227db225b5f64ed94  pilot.py
67e679302ea4d84076c84a97d7e745a5ccf3e3fd2a8027ac33ba0a2d596408a3  requirements.txt
6a99cb6764c035f456f695983816e5a4c20ea4f01bf21ec34dc023abc5acad97  response.schema.json
57fcac3b92208e49889abf7ae79b6065e82c567e90ce27ced369aaaeaec6ce40  retrieve.py
5fd659d5d4154751184e3e3a45edd1dff9a51a1da8a94cfec3aa21474e07227e  test_internal.py
1778e52a77cf8083a357e06f9f34a512e3e0a58388ae225c01be1573e384c79a  test_lock.py
8acfe3eed6d6bfebc59f50c1fd4e5f78158a11ad8c14c2e713a8c52952074274  test_pilot.py
b45f9f362af7b2b1a30860dc41a2a3f56a1c9b1851ddd6b49594b6a096e6f8cc  test_workflow.py
05ad72d7cd56d98712fd842db8d9f98cb2c6f704c8359e69c8dd0755b5167aa2  verify_pilot.py
```

</details>
