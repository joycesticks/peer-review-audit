# How much can 200 results tell us?

**14 December 2026 · All examples are fictional.** These are tests of software for a possible future study. No study papers have been selected. The [pilot plan](PROTOCOL.md) is unchanged.

Suppose reviewers ask for extra work. Scientists report 32 of 100 results that weaken a claim only in their replies. They do the same for 12 of 100 results that support it. That’s a gap of 20 percentage points. Would you care how many papers those results came from?

We made up two sets of 1,250 papers. We kept the totals exactly the same and changed how the results were grouped.

| Where the 200 results came from | Gap | 95% interval for the gap | What the example shows |
| --- | ---: | ---: | --- |
| 100 papers, two results each | +20 points | +7.5 to +32.7 | Both estimates point in the same direction and exclude zero. |
| 25 papers, eight results each | +20 points | −5.6 to +44.4 | The interval includes zero. Even the direction remains uncertain. |

In the second example we grouped four similar pairs of results together in each paper. If a research team tends to put certain kinds of results in its reply, eight results from that team can tell us much less than eight results from eight different teams. The computer resamples whole papers to preserve that dependence. Papers with no usable checks stay in the sample.

Each contributing paper here supplies equal numbers of results in each direction, with the same number per paper within each example. That makes the pooled and within-paper answers identical. This is a deliberate test case, not evidence of replication or a prediction of how many papers will qualify.

## Three ways to get the wrong answer

### Counting every absent result as an unchanged claim

Of the 32 weakening results found only in replies, the fictional authors narrowed the published claim in 24 cases. Eight were still attached to an unqualified claim. The reader-impact outcome is **8 out of 100** weakening checks with known placement and qualification. The denominator includes weakening results that made it into the paper.

### Pooling papers that ask different questions

In a third example, some papers contribute many more checks of one kind. Comparing all checks gives a gap of **+28.6 points** (95% interval +24.9 to +33.5). Comparing the two directions inside each of 80 papers that have both gives **−30.0 points** (−32.2 to −27.8). Even though both intervals exclude zero, our [decision rule](PROTOCOL.md#minimum-information) says to report them separately.

### Assuming we know what a missing file contains

Start with two weakening and two supporting checks. One in each group appears only in the reply. The observed gap is zero. Add a weakening check with redacted placement and a supporting check whose placement is unknown for another reason.

| Which unknowns can change? | Possible tables | Smallest to largest gap |
| --- | ---: | ---: |
| Only the redacted check, leaving the other missing check out | 2 | −16.7 to +16.7 points |
| Both missing checks | 4 | −33.3 to +33.3 points |

These ranges describe possible completions of missing records. They do not measure sampling uncertainty. They cannot account for an experiment we never learn was done.

## Run the exercise

Use Python 3.12 and the dependencies in [requirements.txt](requirements.txt). See the [setup instructions](REPRODUCE.md#run-offline). After installation, both commands run offline.

```sh
python3 -B main_demo.py
python3 -B -m unittest discover -v
```

[main_demo.py](main_demo.py) builds fixed examples in memory and prints JSON. It accepts no study files, calls no AI service and never authorizes a main study. Keep it separate from the masked pilot. No one should use these functions to look at the pilot contrast before the decision is recorded.

## Exact inputs and expected results

Columns below count weakening results only in replies, weakening results disclosed in the publication record, supporting results only in replies and supporting results disclosed in the publication record. Each row shown in parentheses represents one paper. Blocks appear in the order listed.

| Exercise | Paper types in order | Papers with zero classifiable checks added at the end |
| --- | --- | ---: |
| Spread | 32 × (1,0,0,1), 12 × (0,1,1,0), 56 × (0,1,0,1) | 1,150 |
| Concentrated | 8 × (4,0,0,4), 3 × (0,4,4,0), 14 × (0,4,0,4) | 1,225 |
| Uneven | 40 × (3,2,1,0), 40 × (0,1,1,4), 20 × (2,0,0,0), 20 × (0,0,0,2) | 1,130 |

The exact paper grouping is artificial. In particular, copies in the concentrated exercise represent distinct checks that agree perfectly within each direction. The contrast in interval widths illustrates one possible consequence of clustering. It is not a general formula for the value of 100 versus 25 papers.

## How the calculations are checked

- [Main calculation](main_analysis.py) sums paper counts and uses a common denominator for within-paper differences. Each bootstrap draw samples all 1,250 positions with replacement. Repeated copies count separately. Both estimates use the same sampled indices.
- [Internal cross-check](check_main.py) counts the frequency of each paper type and recomputes the two differences with rational arithmetic. It checks the original estimates, every leave-one-out estimate, every resample, the intervals and the decision. A difference greater than 0.000001 percentage points, a disagreement in counts or a different decision stops the calculation. Both programs share the input definitions, random indices and normal-distribution library. This is an internal code check.
- We use 10,000 draws, [NumPy PCG64](https://numpy.org/doc/stable/reference/random/bit_generators/pcg64.html) seed 61001, zero-based int64 indices and batches of 128. The [BCa method](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) uses the midrank for ties with the observed estimate, acceleration from deleting one whole paper at a time and [linear interpolation](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html). Undefined draws are counted separately for each estimate.
- Each example exercises the hypothetical decision branch assuming confirmation would be permitted. The default is estimation only. A sample shortfall, insufficient contributing papers or checks, fewer than 9,500 valid draws, constant placement in a direction, an undefined jackknife or a degenerate interval suppresses affected inference. In the paired calculation the placement check uses the paired subset. A zero denominator yields no estimate. In this rehearsal we leave failed intervals blank.
- The tests cover sparse cases, exact thresholds, duplicates, a deliberate numerical disagreement, repeated draws of the same paper and missing directions. No result in this document is a real estimate, an assessment of statistical power or an independent methodological review.

## What else the code covers

[Sensitivity calculations](sensitivity.py) use the ordered roster and one deduplicated record per completed check. The first search defines the main analysis. The code reports the reader-impact fraction, equal paper weighting, adjustment for check type, paired-paper characteristics, and the prespecified restrictions on claim source, review history, round, masking and result coding. See the [protocol](PROTOCOL.md#prespecified-sensitivity-analyses) for the interpretation.

The comparison based on direct original sources includes the original submission or a qualifying pre-review version. The main analysis also accepts a clear first-round account. We include indirect anchors only in the expanded sensitivity analysis. Unclear or fully concealed directions can enter either direction or fall outside the binary contrast. A known placement stays fixed. Mixed results enter the separate mixed-as-weakening comparison. Exact bounds stop with an error if more than 500,000 distinct tables are needed. That is a computational limit and never a reason to omit records or report partial bounds.

[Model validation](validation.py) keeps all discoveries from the second search separate from the primary estimates. In an invented set of eight histories, six screen negative. Two negatives get a second look, so each represents three papers. The flagged history and abstention each represent one. Expanding the verified checks by stratum gives the same counts as weighting each verified paper. The model misses an example in a sampled negative. The second AI task uses unweighted comparisons with the three required human judgments. All predictions are made up.

## Before any real analysis

This is an in-memory demonstration. It assumes a reconciled, authorized roster in the frozen order, valid source labels and a verified second-search sample. It checks verification counts and weights, but cannot authenticate a randomness pulse or prove the correct records were drawn. A production import, lock and provenance check for the main files still needs to be agreed and tested before a linked main registration. The human judgments, access arrangements and true model performance remain untested. The [pilot registration checklist](REGISTRATION.md) still applies.

## Reproducibility record

- Clean run on 2026-12-14 06:16 UTC with Python 3.12.16, Darwin arm64, numpy 2.3.5, Pillow 13.0.0, pypdf 6.21.4, pypdfium2 5.13.0.
- All 74 tests passed. There are 25 main-study tests and 49 earlier tests. A separate run reproduced the complete JSON output byte for byte in the same environment. Cross-platform agreement should use the numerical tolerances above.
- The three fixed examples had 10,000 valid draws for each estimate. The index digest is computed over the contiguous sequence of little-endian signed 64-bit integers.
- The earlier [pilot rehearsal](https://github.com/joycesticks/peer-review-audit/blob/a6817300e66d9e1a5e60eb7653cc7176a2fcf8cc/REHEARSAL.md) applies to its own pinned revision.

<details>
<summary>Expected JSON output from the fictional cases</summary>

```json
{
  "concentrated": {
    "counts": {
      "cells": [
        32,
        68,
        12,
        88
      ],
      "checks": [
        100,
        100
      ],
      "histories": 1250,
      "paired_cells": [
        32,
        68,
        12,
        88
      ],
      "paired_papers": 25,
      "papers": [
        25,
        25
      ],
      "zero_classifiable": 1225
    },
    "cross_check": "matched",
    "draw_index_sha256": "d33cd3bb37b1c32fb102921a4cb9025fd7d719939b2a0d0f658b023bb24a4063",
    "draws": 10000,
    "main_release_authorized": false,
    "paired": {
      "bca95_pp": [
        -5.5831551670755895,
        44.44444444444444
      ],
      "difference_pp": 20.0,
      "failed": 0,
      "upper_below_10": false,
      "valid": 10000,
      "withheld": []
    },
    "pooled": {
      "bca95_pp": [
        -5.5831551670755895,
        44.44444444444444
      ],
      "difference_pp": 20.0,
      "failed": 0,
      "upper_below_10": false,
      "valid": 10000,
      "withheld": []
    },
    "reader_impact": {
      "denominator": 100,
      "numerator": 8,
      "percent": 8.0,
      "qualification_scenarios_pct": [
        8.0,
        8.0
      ],
      "unknown_either": 0,
      "unknown_placement": 0,
      "unknown_qualification_with_known_placement": 0,
      "weakening": 100
    },
    "rule": {
      "both_inside_band": false,
      "pattern": "report separately"
    },
    "seed": 61001
  },
  "missing": {
    "all_missing_bounds": {
      "defined": 4,
      "lower_pp": -33.333333333333336,
      "tables": 4,
      "unresolved": 2,
      "upper_pp": 33.333333333333336
    },
    "redaction_bounds": {
      "defined": 2,
      "lower_pp": -16.666666666666668,
      "tables": 2,
      "unresolved": 1,
      "upper_pp": 16.666666666666668
    }
  },
  "model_a": {
    "model": {
      "abstentions": 1,
      "false_positive": {
        "denominator": 3.0,
        "numerator": 0.0,
        "percent": 0.0
      },
      "miss": {
        "denominator": 4.0,
        "numerator": 3.0,
        "percent": 75.0
      },
      "miss_with_abstentions": {
        "denominator": 5.0,
        "numerator": 4.0,
        "percent": 80.0
      },
      "raw_table": {
        "abstain": {
          "negative": 0,
          "positive": 1,
          "unresolved": 0
        },
        "flag": {
          "negative": 0,
          "positive": 1,
          "unresolved": 0
        },
        "negative": {
          "negative": 1,
          "positive": 1,
          "unresolved": 0
        }
      },
      "rejected_flags": {
        "denominator": 1.0,
        "numerator": 0.0,
        "percent": 0.0
      },
      "unresolved": 0
    },
    "negative_weight": 3.0,
    "negatives": 6,
    "new_checks": [
      {
        "count": 1,
        "direction": "weakens",
        "placement": "disclosed"
      }
    ],
    "sampled_negatives": 2,
    "supporting": {
      "denominator": 1.0,
      "numerator": 0.0,
      "percent": 0.0
    },
    "weakening": {
      "denominator": 4.0,
      "numerator": 1.0,
      "percent": 25.0
    },
    "weighted_cells": [
      1.0,
      3.0,
      0.0,
      1.0
    ],
    "weighted_difference_pp": 25.0
  },
  "model_b": {
    "abstentions": 0,
    "false_positive": {
      "denominator": 2.0,
      "numerator": 0.0,
      "percent": 0.0
    },
    "miss": {
      "denominator": 1.0,
      "numerator": 0.0,
      "percent": 0.0
    },
    "miss_with_abstentions": {
      "denominator": 1.0,
      "numerator": 0.0,
      "percent": 0.0
    },
    "raw_table": {
      "abstain": {
        "negative": 0,
        "positive": 0,
        "unresolved": 0
      },
      "flag": {
        "negative": 0,
        "positive": 1,
        "unresolved": 0
      },
      "negative": {
        "negative": 2,
        "positive": 0,
        "unresolved": 0
      }
    },
    "rejected_flags": {
      "denominator": 1.0,
      "numerator": 0.0,
      "percent": 0.0
    },
    "unresolved": 0
  },
  "spread": {
    "counts": {
      "cells": [
        32,
        68,
        12,
        88
      ],
      "checks": [
        100,
        100
      ],
      "histories": 1250,
      "paired_cells": [
        32,
        68,
        12,
        88
      ],
      "paired_papers": 100,
      "papers": [
        100,
        100
      ],
      "zero_classifiable": 1150
    },
    "cross_check": "matched",
    "draw_index_sha256": "d33cd3bb37b1c32fb102921a4cb9025fd7d719939b2a0d0f658b023bb24a4063",
    "draws": 10000,
    "main_release_authorized": false,
    "paired": {
      "bca95_pp": [
        7.526881720430108,
        32.69230769230769
      ],
      "difference_pp": 20.0,
      "failed": 0,
      "upper_below_10": false,
      "valid": 10000,
      "withheld": []
    },
    "pooled": {
      "bca95_pp": [
        7.526881720430108,
        32.69230769230769
      ],
      "difference_pp": 20.0,
      "failed": 0,
      "upper_below_10": false,
      "valid": 10000,
      "withheld": []
    },
    "reader_impact": {
      "denominator": 100,
      "numerator": 8,
      "percent": 8.0,
      "qualification_scenarios_pct": [
        8.0,
        8.0
      ],
      "unknown_either": 0,
      "unknown_placement": 0,
      "unknown_qualification_with_known_placement": 0,
      "weakening": 100
    },
    "rule": {
      "both_inside_band": false,
      "pattern": "both above zero"
    },
    "seed": 61001
  },
  "status": "FICTIONAL EXERCISES ONLY. No study data or live AI. No study decision.",
  "uneven": {
    "counts": {
      "cells": [
        160,
        120,
        80,
        200
      ],
      "checks": [
        280,
        280
      ],
      "histories": 1250,
      "paired_cells": [
        120,
        120,
        80,
        160
      ],
      "paired_papers": 80,
      "papers": [
        100,
        100
      ],
      "zero_classifiable": 1130
    },
    "cross_check": "matched",
    "draw_index_sha256": "d33cd3bb37b1c32fb102921a4cb9025fd7d719939b2a0d0f658b023bb24a4063",
    "draws": 10000,
    "main_release_authorized": false,
    "paired": {
      "bca95_pp": [
        -32.22222222222222,
        -27.809075987128917
      ],
      "difference_pp": -30.0,
      "failed": 0,
      "upper_below_10": true,
      "valid": 10000,
      "withheld": []
    },
    "pooled": {
      "bca95_pp": [
        24.89265332587821,
        33.46835025670523
      ],
      "difference_pp": 28.57142857142857,
      "failed": 0,
      "upper_below_10": false,
      "valid": 10000,
      "withheld": []
    },
    "rule": {
      "both_inside_band": false,
      "pattern": "report separately"
    },
    "seed": 61001
  }
}
```

</details>

<details>
<summary>Test log</summary>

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
test_cluster_intervals (test_main.FrozenExamples.test_cluster_intervals) ... ok
test_conflicting_results (test_main.FrozenExamples.test_conflicting_results) ... ok
test_fixed_draws_and_no_launch (test_main.FrozenExamples.test_fixed_draws_and_no_launch) ... ok
test_verification_only_effect (test_main.FrozenExamples.test_verification_only_effect) ... ok
test_bad_counts (test_main.Inference.test_bad_counts) ... ok
test_degenerate_even_with_both_labels (test_main.Inference.test_degenerate_even_with_both_labels) ... ok
test_draw_boundary_and_margins (test_main.Inference.test_draw_boundary_and_margins) ... ok
test_headline_thresholds (test_main.Inference.test_headline_thresholds) ... ok
test_jackknife_and_midrank (test_main.Inference.test_jackknife_and_midrank) ... ok
test_paper_copies_and_zero_papers (test_main.Inference.test_paper_copies_and_zero_papers) ... ok
test_stop_on_disagreement (test_main.Inference.test_stop_on_disagreement) ... ok
test_undefined_directions_and_jackknife (test_main.Inference.test_undefined_directions_and_jackknife) ... ok
test_very_different_denominators (test_main.Inference.test_very_different_denominators) ... ok
test_duplicates_and_inconsistent_labels (test_main.Sensitivity.test_duplicates_and_inconsistent_labels) ... ok
test_empty_paper_set_membership_is_preserved (test_main.Sensitivity.test_empty_paper_set_membership_is_preserved) ... ok
test_equal_weights_and_mh (test_main.Sensitivity.test_equal_weights_and_mh) ... ok
test_incomplete_directions_against_brute_force (test_main.Sensitivity.test_incomplete_directions_against_brute_force) ... ok
test_known_bounds_and_redaction (test_main.Sensitivity.test_known_bounds_and_redaction) ... ok
test_paired_characteristics_and_direction_rates (test_main.Sensitivity.test_paired_characteristics_and_direction_rates) ... ok
test_predefined_subgroups_and_repeat_only (test_main.Sensitivity.test_predefined_subgroups_and_repeat_only) ... ok
test_unknown_qualification (test_main.Sensitivity.test_unknown_qualification) ... ok
test_binary_ratios (test_main.Validation.test_binary_ratios) ... ok
test_sampling_and_rounding (test_main.Validation.test_sampling_and_rounding) ... ok
test_task_a_reference_and_stratum_checks (test_main.Validation.test_task_a_reference_and_stratum_checks) ... ok
test_task_b_logic_and_keys (test_main.Validation.test_task_b_logic_and_keys) ... ok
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
Ran 74 tests in 3.854s

OK
```

</details>

<details>
<summary>SHA-256 hashes of the software, prompts, schema and dependency list</summary>

```text
bb2b3310dafe43f0246854b1d391ea3ddaac8ab56e9eaa71838b4b4eb875c563  check_main.py
5a7fa08ee10d12b4788d0b1cfcd5172a3e887f82637236fa22b0604c59b6212a  demo.py
9d61fcd6bf5c1dd0dc191675b30c97d6712275afa61bd6e36dda2bdb827f4b25  extract.py
757d7e28232b6a510d3a34f0e9273c7e186b3f902a48cde3b401e77f7939541f  forms.py
181bdc7872bde3e206c589de9831f12061c3b7f1ae41744b0193c62cfc8c68ef  main_analysis.py
23af1aa3382df56aa5d7e2ccf0a3d063b2ee15670f628e16bfce6aee699f3107  main_demo.py
d3f4cf13ef23c2aa9aaf9d22e8463375379b2b8fd0c213eff20beee089d19852  model-instructions.txt
504828a0935c473f4dbe5c0dcfe9d8442593be4922014b6227db225b5f64ed94  pilot.py
f447875cbcd84ed20c352201cf8885cb9212a94cf1242d70da4213c58b28a2df  requirements.txt
6a99cb6764c035f456f695983816e5a4c20ea4f01bf21ec34dc023abc5acad97  response.schema.json
57fcac3b92208e49889abf7ae79b6065e82c567e90ce27ced369aaaeaec6ce40  retrieve.py
2c93888aa145d40b86a838faf6b82c40cd6ea52c5b0a9d17596b3a251c13f774  sensitivity.py
5fd659d5d4154751184e3e3a45edd1dff9a51a1da8a94cfec3aa21474e07227e  test_internal.py
1778e52a77cf8083a357e06f9f34a512e3e0a58388ae225c01be1573e384c79a  test_lock.py
b3c07fbbc63300d50413a8cd8cbf8d2c5e0c24f3e5a573ce9794fc1ac4724ca8  test_main.py
8acfe3eed6d6bfebc59f50c1fd4e5f78158a11ad8c14c2e713a8c52952074274  test_pilot.py
b45f9f362af7b2b1a30860dc41a2a3f56a1c9b1851ddd6b49594b6a096e6f8cc  test_workflow.py
3ea85e9312f78ec05dfc8a743eb87792e9903e10d6e6a8b8785f197414cd7e85  validation.py
05ad72d7cd56d98712fd842db8d9f98cb2c6f704c8359e69c8dd0755b5167aa2  verify_pilot.py
```

</details>
