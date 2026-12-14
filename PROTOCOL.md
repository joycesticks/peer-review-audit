# Do papers omit results that weaken their claims?

**Pilot preregistration · Draft 6 · 14 December 2026**

[ResearchHub proposal 34061](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims) · Patrick Joyce · Contact via the proposal discussion

**Status.** This is a proposed plan for secondary analysis of public documents. It has not been registered on OSF. No training, pilot or main papers have been selected. The main study would require a separate linked registration.

**Change from [Draft 5](https://github.com/joycesticks/peer-review-audit/blob/3a5500a745f0b3b15621f26f8c41c073ba0efbb7/PROTOCOL.md).** We added the prior-work search, an illustrated [reader guide](CODEBOOK.md), the proposed model identifier and the [registration checklist](REGISTRATION.md). The decision software now checks both input files against a separately preserved record of their original hashes and can produce a limited summary for the decision team. No pilot or main records informed these changes. Sample sizes, predictions, outcomes, agreement thresholds and statistical decisions are unchanged.

**Earlier change from [Draft 4](https://github.com/joycesticks/peer-review-audit/blob/9e2e80ae5d8a57954a7a48d038fd005e49664a61/PROTOCOL.md).** The original ResearchHub proposal promised an independent statistician. Before sampling, we changed that plan so the study team can conduct and check its own statistical work without hiring a separate reviewer. Patrick Joyce is accountable for the analysis, including AI-assisted code. We disclosed this change in the [ResearchHub updates](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims/updates) and will report our work as internally checked. Outside statistical feedback is welcome and optional. We retain the same sample sizes, comparisons, thresholds, independent human judgments and specialist verification. No study outcomes informed this change.

**Before filing.** Archive the internal checks below, record any feedback received and explain each revision. Confirm named contributors, training, hours, conflicts, financial arrangements, appropriate ethics determination, reuse permissions and computing access. Preserve the public commit identifier and all prior exposure disclosures with the dated OSF registration. Any changes after filing must identify who changed what, when, why and what they already knew.

When a reviewer asks for evidence about a central claim, does the new result appear only in the review exchange more often when it weakens that claim? We will audit published Nature Communications papers and distinguish where the result appears from whether the final claim reflects the evidence.

## What the study will estimate

| Decision | Prespecified approach |
| --- | --- |
| Population | Original 2024–2025 research indexed for humans or mice with a public, traceable review history and an identifiable publication record. |
| Samples | 15 training histories, 100 pilot histories and a fixed 1,250 new main histories. The samples are disjoint. Only the last set contributes to the main estimates. |
| Unit | A completed, reviewer-requested check of a central claim. A paper may have several checks. A paper with none remains in the screening flow. |
| Primary contrast | Percentage of weakening checks found only in the exchange minus the corresponding percentage of supporting checks. Each check counts once. |
| Within papers | For papers with both directions, average the paired differences. A general claim of preferential omission requires corroboration within papers. |
| Reader impact | Among weakening checks, estimate how often the result appears only in the exchange and the published claim remains unqualified. |

### Scope and prior knowledge

Reviewers can generate evidence that exists in neither the original submission nor a preprint. [Hopewell and colleagues](https://www.bmj.com/content/349/bmj.g4145) traced requests and manuscript changes in trial reports. [Cairo and colleagues](https://doi.org/10.1177/0146167220903896) compared supported and unsupported dissertation hypotheses with published reports. [AutoSupervision](https://arxiv.org/pdf/2607.27845) links reviewer concerns with manuscript evidence and filters out some concerns whose targets exist only in replies. Our [search through 13 December 2026](PRIOR_WORK.md) found no direct comparison of disclosure by direction for completed reviewer-requested checks of central claims. We make no claim of priority.

We predict more response-only results for weakening checks. The study concerns documented work in published articles. It cannot detect unreported experiments or establish an author’s intent. A reviewer may have prompted a defensible narrowing of the claim even when the new result stayed in the exchange.

Teams may address an unexpected result by restricting the scope of the claim, while adding supportive observations as corroboration. Differences in relevance, editorial requests, space, access or check type could also affect placement. Record documented explanations without assigning motives. The paired comparison addresses stable differences between papers. It cannot eliminate differences between checks on the same paper. Findings apply to traceable public review histories in this population.

Use the original version of record, contemporaneous supplements and directly named result deposits to establish disclosure at publication. Flag later changes. If an original cannot be recovered, code the affected placement unresolved and repeat descriptively on the current article. Retry broken links after seven days.

Planning included an [eLife exchange](https://pmc.ncbi.nlm.nih.gov/articles/PMC4298698/), a [review corpus description](https://data.mendeley.com/datasets/3zcx3xdgp5/1), [prior research on manuscript changes](https://doi.org/10.1136/bmj.g4145) and aggregate search counts. Exclude every paper used for development. Log each investigator’s prior exposure before drawing records.

## Build and freeze the sampling frame

### Search and audit trail

Run the following [PubMed search](https://pubmed.ncbi.nlm.nih.gov/help/) on the first UTC day after pilot registration. On 13 December 2026 the count-only check returned 10,167 candidates. No eligibility rate can be inferred from this count.

```text
"Nat Commun"[ta] AND 2024/01/01:2025/12/31[dp] AND ("Humans"[mh] OR "Mice"[mh])
```

Save the translated query, timestamp and count. To avoid [retrieval limits](https://ncbiinsights.ncbi.nlm.nih.gov/2022/09/13/updated-pubmed-eutilities/), export by publication month. Subdivide oversized partitions by day. Reconcile the union of unique PMIDs to the full count. If tags are ignored, a date is dropped or counts disagree, halt, resolve and log any revised search before inspecting papers. Freeze the export and publish its SHA-256 digest after reconciliation. Mark known exclusions in a separate log before applying the randomized order.

Deduplicate on lowercase DOI without its URL prefix, retaining the smallest PMID. Exclude missing DOI, prior development, retraction, preprint, correction notice, review or nonempirical article in that order. Keep the research article, recording corrections. Log one first reason and all applicable flags.

### An order no one can choose in advance

Use the first signature-verified [NIST Beacon 2.0](https://csrc.nist.gov/projects/interoperable-randomness-beacons/beacon-20) pulse at or after 12:00 UTC on the third UTC calendar day after the dated frame hash is posted publicly. Hash the complete UTF-8 candidate CSV including header, in numeric PMID order with LF endings. Preserve duplicate and exclusion indicators in the separate private screening log. Archive the pulse and its outputValue in lowercase hex. If unavailable, wait for the first valid subsequent pulse. Publish any necessary source change prospectively. Never redraw for yield.

Sort ascending by SHA-256 of the UTF-8 string formed by joining PR3, pulse value and normalized DOI with slashes. Break ties by numeric PMID. Use this one order for training, pilot and main selection. A custodian releases only the records needed for each stage.

### Review-file eligibility

Require a matching first-round referee report and response for an original research article. Log all requests and later replies with page references. Retry missing files after seven days. Record unavailable histories in the flow. Identify earlier review from transfer headers, editor statements or explicit references to missing earlier decisions. Exclude known transfers and starts after an omitted round. Log suspected transfers separately. Do not infer transfer from numbering alone. Exclude uncertain histories from the complete-history sensitivity analysis.

The [journal’s policy](https://www.nature.com/ncomms/submit/tpr-faq) provides for omitted prior-journal reviews. Record receipt date, submission date if available and whether the 1 November 2022 policy applies. Earlier submissions had an opt-out option. Keep dates of uncertain status separate.

## Training, pilot and fixed main sample

### Workflow before outcome comparisons

After registration, take the first 15 eligible histories for training. Practice splitting requests and masking with the [reader guide](CODEBOOK.md). Freeze the manual, forms, matching algorithm and model before the next 100 histories. Two people independently screen every pilot history. Assign the primary screener in advance by alternating pilot rank. Collect minutes per role, failed retrievals and counts at every stage. Do not reuse training cases for reliability estimates.

At 12 minutes per reading, dual screening of training and pilot records alone takes 46 hours. Reader A supplies the first search for odd pilot ranks and B for even ranks. A coordinator reports marginal yields, paired-paper counts and agreement. Withhold omission rates by direction from the planning team. Assess yield on adjudicated first-pass checks with known placement. A paired paper has at least one such check in each direction.

| Decision | Rule fixed before the pilot |
| --- | --- |
| Minimum yield | Require at least five distinct papers per direction. If either fails, stop and publish feasibility. Do not screen extra papers to reach a threshold. |
| Reliability | Apply the agreement rules in the reliability section before resolving disagreements. A failed or unmeasurable core reliability gate requires retraining and a separately registered fresh pilot. |
| Planning targets | Project each check count and paired-paper count by multiplying pilot counts by 12.5. Target 100 weakening checks, 100 supporting checks and 30 paired papers in the main sample. The pilot needs at least eight checks in each direction and three paired papers to project those counts. |
| Scope decision | If projected counts miss any target, label the main analysis estimation-only in the linked registration or stop for lack of resources. Never reinstate confirmatory status on seeing the main results. |
| Main commitment | With gates met and resources committed, register exactly 1,250 additional eligible histories. No early looks or expansion based on observed differences. On exhaustion, publish the shortfall and descriptive estimates only. |

### Why start with 100 papers?

At a true weakening-paper prevalence of 8%, the probability of missing a six-of-60 cutoff is 65.3%. The probability of missing five of 100 is 9.0%. These binomial examples address one gate alone. They neither guarantee power nor account for failed reliability or too few paired papers.

The three-paired-paper rule is sensitive to chance. If each history independently has a 2% probability of containing both qualifying directions, the probability of reaching three in 100 is 32.3%. At 3% it is 58.0%. These are hypothetical binomial probabilities for the pairing condition alone. They do not estimate how often the pilot passes all requirements. We retain the original thresholds and will report uncertainty rather than adding histories.

Record yields for all completed checks, including mixed, unclear and redacted results. Do not use the observed omission contrast, its significance or its sign to authorize the main study.

## Reconstruct the claim and follow every round

### Establish the original claim

Trace the claim before coding the finding. Search Crossref and Europe PMC for linked versions, then bioRxiv, medRxiv and Research Square including In Review. Search by DOI relationship, then normalized title plus first or senior author. Log hits, dates, version IDs and failed searches. Require a direct link or agreement on authors, population and distinctive experiment. Two readers resolve proposed links independently. Document disagreements and resolve using a third reviewer before using the link.

Prefer the dated original submission. Otherwise use the last version publicly posted before initial submission. Later or same-day versions without a known order cannot establish the starting claim. Code confirmed pre-review version, none located or uncertain. A preprint is a proxy unless documented as identical to the submitted text.

| Evidence priority | When a claim is central |
| --- | --- |
| Original source | A presubmission title, abstract or explicit statement of the principal finding makes the prediction and scope clear. |
| First-round text | Absent that source, a referee’s first-round summary or author quotation identifies a main conclusion and its original scope. A verbatim abstract quote is unnecessary. |
| Indirect evidence | A claim preserved in the exchange and final abstract without a clear original anchor enters a sensitivity analysis only. Exclude conflicting or untraceable original claims from the primary contrast. |

### Count checks consistently

Start with one check per numbered reviewer request or coherent unnumbered request. Split only if separately requested comparisons test distinct claims and can be judged independently. Merge duplicates across reviewers. Link every round, response, assay, estimate and revision to the same ID. Keep a separate record of requested, declined, promised, completed and unverifiable work.

Require evidence of a completed check first supplied during review. A mere promise or restatement of original evidence is insufficient. For a visible completed request with a concealed result, keep its ID and redaction code. A generic redaction unrelated to the check does not invalidate the paper. If completion itself is unknown, count it separately.

Count a new experiment if new observations were generated. Classify work on existing observations as reanalysis. Combined requests remain one new experiment unless the split rule applies. Exclude editorial fixes, unsolicited work and explanations of existing findings.

Record the result and first completion round for every check. Preserve results from every round. Genuine contradictory results yield “mixed.” A documented correction of the same calculation supersedes the invalid value, with both retained. Repetition, a later omission or a change in emphasis cannot erase an earlier result.

## Masked decisions and reliability

### Separate the two judgments

Preserve each independent list before matching the union. Conceal which checks are unique to a second search. A curator builds a claim-and-result packet with placement cues removed and a request-and-publication packet with direction labels and rebuttal conclusions removed. Two independent human readers per task code each eligible check. Different people handle the two tasks on a given paper. Specialist adjudicators receive only the packet for their assigned task. Lock decisions before joining. Record possible unmasking and reasons.

| Label | Operational rule |
| --- | --- |
| Weakens | A result contradicts a stated prediction, establishes a limiting exception or supports an alternative the claim excluded. Require affirmative evidence. Lost significance alone is insufficient. |
| Supports | Interpretable evidence favors the stated prediction or resolves the challenge in its favor. Record later referee agreement separately. Silence and editorial acceptance cannot determine direction. |
| Mixed or unclear | Use mixed for interpretable conflicting results, unclear for imprecision or ambiguous interpretation. Track redactions separately. Neither category enters the primary comparison. |
| Disclosed | Match comparison, outcome and result in text, figures, supplement or a directly named deposit. A methods mention alone fails. Search named files and READMEs for at most 15 minutes per paper. |
| Response only | An exchange result has no match after a complete search. A timeout, missing file, conflicting match or relevant redaction means unresolved. Record the reason. Never infer who requested redaction. |

### Adjudication and documented explanations

Use a separate specialist who sees only the disputed task's masked packet. Preserve both original decisions, rationale, locators and the independent adjudication. An unresolved direction becomes unclear, an unresolved placement or qualification stays unresolved, and a confirmed wholly hidden result stays concealed. Record documented editor instructions, redundancy, limits on length, access restrictions and narrowed claims separately. Allow multiple reasons or no documented reason. Do not infer intent.

### Pilot agreement before adjudication

Match screens on round, request and claim. Report detection agreement as twice the overlap divided by the sum of both readers’ counts. Require at least 0.70. Mask and independently code the union of eligible checks. Require 30 jointly rateable pairs per task. Require nominal [Gwet’s AC1](https://support.sas.com/kb/25/006.html) of at least 0.70 separately for three centrality labels (primary, indirect, exclude), four direction labels and three placement labels, including unresolved. Two readers independently rate centrality using the request, a neutral description of completed work and the original claim. Hide the outcome and placement. Resolve conflicting original anchors as exclusions. A fully concealed result with no rateable direction remains in the missingness log.

Also report raw agreement, confusion tables and positive agreement by label using the same overlap formula. Require at least 0.70 for weakening and response only when either reader uses that label on at least ten unique checks. Below ten, mark reliability uncertain and require specialist review of all such calls by either reader in the main study.

## Equal search effort and independent verification

### What enters the primary dataset

The first human screener searches every history using the same form, without model suggestions. Record requests before reviewing replies. Freeze the roster of completed candidates, including unclear and potentially redacted cases, before revealing any flag. Code all eligible first-pass checks before releasing second-pass discoveries. Disagreements within this roster may be corrected by masked adjudication. Keep histories without checks in the flow table.

A second search can identify omissions by the first screener. Newly discovered checks enter a separate validation dataset only. This design prevents a targeted second look from adding disproportionately to any primary cell. It still depends on what humans can find in the first pass.

### What the model does

Run a separate machine screen on every file. Extract reviewer, round, request ID, evidence of completion, central-claim anchor, source page and evidence text into validated JSON. Render image-bearing or unreadable pages for visual extraction where permitted. Flag any predicted completed reviewer-requested check of a central claim. Never request direction or placement for selection. Abstain for failed parsing, missing material or inability to determine whether a request was completed.

Freeze predictions before human comparisons. In the main sample, repeat the search independently on all flagged and abstaining histories plus 20% of negatives. For L negatives, sample m = ceiling(0.20 × L) by the lowest hashes under the sampling rule with PR3-QC replacing PR3 and the first signature-verified pulse at or after noon UTC on the third day after posting the flag-file hash. Keep verifiers blind to stratum. Adjudicate the union with the same masked rules.

### Validation estimates

For the main verification subset, assign weight 1 to flags and abstentions and L/m to sampled negatives. If L is zero, omit that stratum. Sum weighted counts across papers before taking ratios. Compare the model with the dual-screen reference for any eligible check. Report false positives among expert negatives, misses among expert positives and rejected flags among flags. Exclude abstentions and unresolved reference labels from binary ratios. Show their counts and recalculate misses counting abstentions on positives as misses. Mark zero denominators undefined.

Use the same paper weights on all eligible dual-screen checks to estimate both response-only rates and their difference as a sensitivity analysis. Show the number of newly found checks by direction and placement. Do not combine these weights with the first-pass sample.

This [verification design](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276270/) estimates missed checks relative to the dual search. Neither search is a perfect reference standard.

## Second AI task and pilot reporting

After locking human decisions, test each primary first-search check separately. A separate model request gets a neutral request locator, the original claim, the complete exchange and the publication record without human labels or earlier predictions. A positive prediction needs both the result from the reply and the still-overbroad published claim, with locators. A specialist independently checks every flag from either AI task after the human reference for that task is locked. Keep discrepancies separate from the original judgments.

For this second task a human positive requires all three findings together. The check weakens the original claim, appears only in the response and leaves the claim unqualified. A definite failure of any condition is negative. Otherwise missing conditions, including mixed, unclear or concealed direction, are unresolved. Two independent reviewers judge qualification using the original scope, final title, abstract and conclusions before joining placement labels. Use the same validation measures as for the first task, without the verification weights. Report the numerator and denominator of each rate.

Run both tasks on the proposed `gpt-5.4-mini-2026-03-17` [model snapshot](https://developers.openai.com/api/docs/models/gpt-5.4-mini), with medium reasoning effort, [instructions](model-instructions.txt), [schema](response.schema.json) and separate contexts. During training refine the wording and file rendering only. Before any pilot use, freeze the executable version, full prompts, model, PDF settings, environment, matching rules, hashes and schema. Record inputs, invalid answers, token counts, failures, retries and costs. If the model changes, repeat the pilot benchmark and regenerate all main predictions before drawing verification records. Never optimize prompts against pilot outcomes.

## In-house statistical checks

1. **Before the pilot registration.** Archive the exact code revision, environment, test log and synthetic examples. Check threshold cases, duplicate records, missed checks, concealed results and disagreement between calculations. Freeze the decision rules before sampling. Any subsequent correction requires a dated record of the defect, the change and prior access to results.
2. **At the pilot decision.** The internal data custodian reconciles and locks the two original search lists, adjudications and full roster, including zero-yield papers. Keep the combined case data inaccessible to every person making the launch decision until that decision is recorded. The custodian runs [the verification program](verify_pilot.py) privately. At lock time, preserve the original checksums separately from the working files. The custodian authenticates that record, then supplies it to the [verification command](REPRODUCE.md#how-to-check-the-calculations). A missing or mismatched checksum stops the command before calculation. The software checks input hashes before and after the run and compares [the original calculation](pilot.py) with a second implementation based on counts and sets. Both must agree exactly on all reported counts, agreement metrics, thresholds and the decision. Record input and output hashes, software revision, run date and operator.
3. **If a check fails.** Withhold the decision. Preserve the inputs, log the discrepancy privately, identify the cause without viewing the omission contrast and repeat both calculations on the reconciled files. Disclose corrections and any accidental access. An unresolved discrepancy or inability to preserve masking blocks a confirmatory launch. Do not choose the more favorable answer.
4. **Before any main registration.** Freeze and test the main analysis separately. Recompute the check-weighted and within-paper estimates from paper totals, verify sampling weights, and test whole-paper resampling on known-answer and degenerate examples. Store the exact seed and expected outputs. Require matching counts and decisions, and agreement within 0.000001 percentage points for numerical estimates using identical resamples. Resolve and document discrepancies before inference. The present pilot software does not calculate the main intervals.

Two programs can share the same mistaken assumption. These checks can catch coding and file errors, but they cannot substitute for external methodological judgment. Disclose that limitation in the report. The lead may write and rerun the analysis and still participate in the launch decision if a separate internal custodian restricts access to the combined records until that decision is dated.

### What the decision team sees

Use the decision-only export. Release only the checked summary of marginal counts by direction, numbers of paired papers, agreement and the decision rules, plus a separate summary of time, costs and staffing. Keep the joint table, omission contrasts, confusion tables, model performance and identifying evidence concealed until the decision is dated. Record all completed checks, including mixed or unrateable ones. Apply the minimum yield rule first, then the reliability rules, then the projection and resource requirements. An empty detection denominator fails reliability. Report exact counts, the observed proportion of agreements and confusion tables. For nominal AC1 with K fixed labels and pooled reader frequencies p, chance agreement is the sum of p × (1 − p) over labels divided by K − 1. Subtract chance from observed agreement and divide by one minus chance. The projection is a feasibility rule, not a power calculation.

## Statistical plan and interpretation for a possible main study

### Two complementary estimates

For each direction, divide response-only checks by response-only plus disclosed checks. Subtract the supporting rate from the weakening rate and multiply by 100. This pooled difference gives each check equal weight. For every paper containing both directions calculate the same difference within paper, then take the unweighted mean. Report the number and characteristics of paired papers. These estimates describe different populations.

Include all main papers in a whole-paper bootstrap, drawing the original number of histories with replacement. Keep all checks together and treat repeated copies as separate sampled clusters. Use 10,000 draws with NumPy PCG64 seed 61001. Recompute both contrasts in each draw. Compute two-sided 95% [bias-corrected and accelerated (BCa) intervals](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) using leave-one-paper-out jackknife acceleration, midranks for ties and linear quantile interpolation.

### Minimum information

Require 30 classifiable checks from at least 20 papers in each direction for pooled inference and 20 paired papers for paired inference. No minimum count applies to an individual cell. Always show raw counts. Missing denominators yield undefined estimates. Report each draw failure count.

If fewer than 9,500 draws are valid, a jackknife estimate is undefined, acceleration fails, a direction has no variation in placement or the bootstrap degenerates, withhold the affected inferential claim. Show descriptive estimates and label any percentile interval exploratory. Do not treat a zero-width interval as precision.

| Decision | Rule fixed before data collection |
| --- | --- |
| Prediction | Declare concordant evidence only when both intervals lie entirely above zero and pilot conditions allow confirmation. For both below zero, report a concordant reverse pattern. Otherwise report the two findings separately. |
| Practical size | Use 10 percentage points as a proposed editorial threshold, equivalent to ten additional omissions per 100 checks. An upper limit below +10 rules out that excess for that estimand at the stated interval level. This alone does not establish a small difference in both directions. |
| Small difference | Only when both intervals lie inside −10 to +10 describe the differences as bounded within that band. Statistical direction and practical size are distinct. An interval crossing zero alone is inconclusive. |

At 100 independent checks per direction, rates of 25% and 10% yield an approximate 95% margin of 10.3 points for the pooled difference. Clustering can widen it. The paired target measures feasibility only.

The conjunction guards the headline claim. Neither contrast demonstrates causation. Do not permute direction labels across observational papers or interpret agreement in sign as two independent replications.

## What readers would miss

### Key secondary outcome

Report alongside the pooled contrast the proportion of all weakening checks with known placement and qualification that are both response only and attached to an unqualified published claim. Show the numerator, denominator and unknowns. For each weakening check use a separate reviewer pair, blind to the placement code, to compare the original claim with the title, abstract and conclusion.

A claim is qualified if withdrawn or narrowed wherever it is repeated to reflect the demonstrated exception. It is unqualified if any headline statement repeats the overbroad claim. If the link is uncertain, keep it unresolved. A limitation buried in discussion cannot override an unqualified abstract. Adjudicate before joining the placement labels.

**Example.** A referee asks if an effect occurs in both sexes. A credible exception appears in the reply. The abstract and conclusions now confine the claim to one sex. Count the check as weakening and response only, but qualified. It does not enter the key secondary numerator.

### Prespecified sensitivity analyses

| Potential bias | Repeat the comparison as follows |
| --- | --- |
| Check type | Compute a Mantel–Haenszel risk difference across new experiments and reanalyses. Weight each stratum difference by W × S / (W + S), where W and S are classifiable counts. Normalize over strata with both groups and disclose omitted strata. |
| Prolific papers | Within each direction average each contributing paper’s rate equally, then subtract. Also report the paired subset. Tabulate the distribution of checks per paper. |
| Claim source | Compare confirmed pre-review versions with none located. Repeat for direct anchors alone, with indirect anchors added, and with complete histories restricted to the mandatory-policy era. |
| Result coding | Add mixed to weakening. Separately restrict to reply-contained results, then to packets without possible unmasking. Show results by check type and by first versus later rounds. |

### Redaction and missingness

For each confirmed check with an unknown direction or location, list all compatible cells, including exclusion for an unclear direction. Enumerate attainable aggregate cell counts by updating a set of feasible tables one check at a time. Report the lowest and highest defined contrasts for redactions alone, then for all missing cases. Show missing qualification as both qualified and unqualified. Wholly hidden work with unknown completion cannot be bounded this way.

## Funding, independence and publication

The public proposal requested $1 toward computing and assumed donated time. The [workload illustration](REGISTRATION.md#how-much-work-is-involved) describes the human effort separately. Reader, specialist and custodian commitments are unconfirmed. Separate compensation for independent work is under consideration. No such payment is committed. Before sampling, disclose the source, terms, reviewer protections and any change from the original plan. Pay for completed work regardless of conclusion if paid assignments are used. Require a private way to submit independent decisions and verify that each assigned reader can be paid separately.

Patrick Joyce is a ResearchHub cofounder and a backer of the call. He will recuse himself from funding decisions on this proposal. Separate fund allocation, review assignments, scientific judgments and acceptance of paid work. Record who handles the analysis, who controls the locked data, their qualifications, prior exposure and backups. Existing team members may fill compatible roles. Distinct human readers must still work independently on each assigned task. No person may supply both ratings, judge a dispute they coded, or see a masked outcome through another role on the same paper. AI runs and repeat readings by one person cannot count as independent human ratings. If sufficient readers or qualified specialists are unavailable, limit work to rehearsal and report the staffing gap. Do not substitute a single-reader audit for this design. Exclude authors, collaborators and conflicted readers from the relevant records. Keep reviewer identities and evidence crosswalks private.

Report null results, exclusions, missing information, reliability, methods, validation, costs and any decision to stop. Release permitted de-identified data and reproducible code only after checking rights and re-identification risks. Do not post case-level allegations. An omitted result is not evidence of misconduct. Follow the [audit call](https://www.researchhub.com/audit) for any actual errors, with independent expert confirmation and 30 days for authors to reply before identification. AI assisted with drafting and software development.

[OSF registration guidance](https://help.osf.io/article/330-registrations) · [Preregistration for secondary data](https://www.cos.io/blog/preregistering-secondary-data-analyses-yes-you-can)
