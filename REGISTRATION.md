# Pilot registration worksheet

**14 December 2026 · Preparation only.** No OSF registration has been filed. No study papers have been selected. No independent readers, specialists or custodian have committed. The $1 proposal does not cover the labor below.

## Study description for the registration

**Do papers omit results that weaken their claims?** We plan an observational audit of published articles and public review exchanges. We will identify completed reviewer-requested checks of original central claims and record whether the result appeared in the publication record. We predict that weakening results will remain in the exchange more often than supporting results. The pilot tests whether we can reliably identify enough checks to study that prediction in a separate sample. It does not test the prediction.

- **Lead and interests.** Patrick Joyce is responsible for analysis. Record the ResearchHub role and funding recusal in the [protocol](PROTOCOL.md#funding-independence-and-publication). Statistics are checked internally.
- **Existing data.** Public records already exist. Prior knowledge includes an eLife planning example, aggregate counts, methods papers, search results and synthetic tests. Obtain individual prior-exposure declarations. Exclude development cases. No study outcomes have been used to set thresholds.
- **Selection.** Use the [registered search and ordering rules](PROTOCOL.md#build-and-freeze-the-sampling-frame). The first 15 eligible histories are for training only. The next 100 form the pilot, including histories with zero checks. No top-ups.
- **Pilot endpoints.** Report retrieval flow, independently detected checks, agreement before adjudication, first-pass directional yield with known placement, paired papers, time and cost. Evaluate model performance separately. Keep joint outcomes masked from the decision team until the scope decision is recorded.
- **Decision.** In order, check five distinct contributing papers per direction, then the [reliability rules](PROTOCOL.md#pilot-agreement-before-adjudication), then eight checks per direction and three paired papers for the projection. A projection shortfall allows estimation only or stopping. Low yield or failed reliability follows its own stopping rule. A passing calculation alone cannot launch the main study.
- **Reporting.** Publish feasibility and limitations even on stopping. Only a separately registered main study with 1,250 new histories can address the planned comparisons. Report departures prospectively when possible and retain prior versions.

## Before filing

| Item | Status and evidence needed |
| --- | --- |
| Scope, prior work and alternative explanations | Documented in [Draft 6](PROTOCOL.md#scope-and-prior-knowledge) and the [search record](PRIOR_WORK.md). |
| Classification and disagreements | [Reader guide](CODEBOOK.md) prepared. Define who will carry out each task. No human calibration data yet. |
| Internal computations | [Rehearsal](REHEARSAL.md) completed on invented inputs. Archive the final public commit, test log and file hashes with the registration. Rerun for any code change. |
| Readers and specialists | Open. Record agreed hours, qualifications, backups, conflicts, exposure and terms privately. Public comments cannot serve as masked ratings. |
| Custody and separation | Open. Name a custodian outside the launch decision. Test access with fictional packets, including an attempted conflicting assignment. Keep the reference file and original hashes separately controlled. |
| Ethics and permissions | Open. Record the applicable determination, permitted access and reuse of exchanges, supplements, links, images and model inputs. Do not infer permission from public visibility. |
| Resources | Open. Confirm the source of human time, computing access, cost authorization and any compensation arrangements. No paid assignments or live model runs are included in this rehearsal. |
| Feedback and sign-off | Record any additional feedback, changes, reasons, timing and who had seen what. Date the final version and include the project commit in the registration. |

## How much work is involved?

These are planning assumptions. They are neither observations nor funded hours. The example assumes 70 candidates, 50 primary checks, 10 qualification comparisons and 15 specialist referrals. Count every required specialist review even if there are more than 15. The two searches alone take 46 person-hours at the assumed pace.

| Work | Calculation | Person-hours |
| --- | --- | ---: |
| Screen training and pilot | 115 histories × 2 people × 12 minutes | 46 |
| Retrieve and log records | 115 × 12 minutes | 23 |
| Establish centrality | 70 × 2 readers × 5 minutes | 11.7 |
| Prepare masked packets | 50 × 12 minutes | 10 |
| Judge direction and placement | 50 × 2 readers × (5 + 10) minutes | 25 |
| Check scope | 10 × 2 readers × 10 minutes | 3.3 |
| Specialist decisions | 15 × 20 minutes | 5 |
| Internal statistics and coordination | Allowance | 16 |
| **Illustrative total** | **Across the team** | **140** |

For 45 specialist referrals instead of 15, add 10 hours. Further calibration, failed retrievals, modeling and administration can add time. Track actual time by task. The estimate does not set a cap on checks or authorize extra sampling.

**Assignment example for a single paper.** Two screeners privately list requests and completions. A curator prepares separate tasks. A pair sees only evidence about centrality. Two people judge direction and two others judge placement. A separate pair reviews qualification. A specialist resolves a disputed task without seeing the other outcomes. Subject experts verify model flags after the reference is locked. Names are kept private where appropriate. People can rotate across papers if conflicts, masking and independent ratings are preserved. Screeners and unmasked curators cannot take masked tasks on the same paper.

## What changed in response to feedback?

The [ResearchHub automated review](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims/reviews) asked about the codebook, agreement, model, alternative explanations, size of a meaningful difference and staff capacity. The protocol now links examples, repeats the model identifier from the code, distinguishes the upper bound from the two-sided 10-point band and describes plausible editorial explanations. We have no independent human review to report. The [previous update](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims/updates) disclosed the decision to handle statistical checking internally.

## After filing

1. Save the permanent OSF record, its UTC timestamp and the exact GitHub commit. On the first UTC day after registration, the custodian runs the export and reconciles the search before posting the frame digest.
2. Determine the eligible future beacon time from the public digest timestamp. Verify the pulse, keep the evidence, and use the single specified order with staged release.
3. Finish 15 training histories, resolve ambiguities and freeze the final guide, forms, model configuration and matching process. Log changes before the 100 pilot histories. Record the independent searches and ratings before adjudication.
4. The custodian locks the two files, checks both implementations and provides the [limited report](REPRODUCE.md#how-to-check-the-calculations). Record the scope decision before unmasking joint outcomes.

Keep identifiable working materials, exposure declarations and completed forms off GitHub. This worksheet summarizes the plan. The complete [protocol](PROTOCOL.md) controls.
