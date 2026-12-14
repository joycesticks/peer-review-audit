# Reading a reviewer-requested check

**Working guide for the pilot • Draft 6.** These are invented examples. No study history has been selected. The [protocol](PROTOCOL.md) governs. Log ambiguities during training on 15 separate histories. Freeze the guide before the first of 100 pilot histories.

## Three questions a reader might ask

1. What did the new result do to the authors’ original claim?
2. Could I find that result if I read the paper and its supporting files?
3. Does the paper still make the claim in its original form?

Keep the answers separate. An article can make a more accurate claim even when the result that prompted the change stays in the review exchange.

## Screen before looking for outcomes

Each screener records the request and its location before reading the reply. Follow all rounds, including figures in the replies. Use the original independent lists for detection agreement. Save the original labels before resolving differences.

| Observation | Record |
| --- | --- |
| “We plan to try that in our next study.” | Promised. No completed check. |
| The authors point back to an unchanged figure. | Explanation of existing evidence. No new check. |
| The reply gives the outcome of a requested subgroup analysis on existing observations. | Completed reanalysis. Test centrality even if no revision is mentioned. |
| The authors report new measurements in reply to two reviewers asking the same question. | One completed experiment. Preserve both request locators. |
| One numbered request asks for two comparisons that test different claims and can be judged separately. | Two check IDs. Otherwise keep one, including repeated rounds and alternative summaries of the same comparison. |
| “We completed the analysis” followed by a fully concealed result. | Keep the completed check. Record concealment and its source. If even completion cannot be established, log unverifiable work separately. |

The curator matches the lists on first round, request and claim. Retain the union with two detection indicators. Hide which screener found each item. Use the assigned first screener for yield and the main contrast. A discovery unique to the second search remains available for reliability and validation.

## What goes to each reader

Use a separate opaque packet code for each task. Only the custodian holds the crosswalk. Each reader works alone. Preserve the original rating, reasoning, location, time and any cue that could have revealed a hidden answer. Neither the model nor another reader supplies the initial labels.

| Task | Give the two readers | Withhold |
| --- | --- | --- |
| Centrality | Original claim anchor, reviewer request and neutral description of work done | Result, later claim, destination of result |
| Direction | Original claim, requested comparison and evidence from every relevant round | Publication locations, text about where changes were made and placement labels |
| Placement | Neutral comparison and outcome to match, article, supplements and named deposits | Original prediction, interpretation of the reply, direction labels and reviewer verdicts |
| Qualification | Original scope, comparison at issue and final title, abstract and conclusions | Placement labels, reply destination and other readers’ decisions |

A placement reader needs enough detail to verify a match. Give the identifying groups, measure, time and, if needed, the neutral numerical result. Remove the original hypothesis and evaluative language. Record a possible loss of masking when a passage reveals the answer to another task. Never remove evidence required for a judgment. If two candidate results cannot be distinguished, code placement unresolved.

**Centrality.** Use primary for a main prediction anchored to a confirmed original source, a qualifying pre-review version or a clear first-round account. Use indirect for a claim inferred only from the exchange together with the final abstract. Exclude peripheral, untraceable or conflicting claims. Only primary checks get direction and placement fields in the locked pilot file. Preserve indirect checks separately.

**Direction.** An informative exception or contradiction weakens a claim. Evidence affirmatively favoring it supports it. Interpretable conflicting findings across rounds are mixed. Insufficient precision is unclear. Mere loss of significance never establishes weakening. If the authors document and correct an error in the same calculation, retain both values and use the corrected one. Keep wholly concealed results distinct from ambiguous evidence.

**Placement.** Match the comparison, outcome and result. A result in a figure, supplement or explicitly named deposit counts. A methods mention alone does not. Check the original publication record. Keep a log of all locations searched. Allow 15 minutes per paper for named deposit files and READMEs. Unavailable relevant material, a timeout or an unresolved conflict prevents a response-only call. Retry broken links after seven days.

**Qualification.** A separate pair reviews scope before placement is joined. A withdrawal or a restriction wherever the original claim recurs counts as qualified. An overbroad statement in even one of the title, abstract or conclusions counts as unqualified. A caveat elsewhere cannot repair it. If the link is uncertain, use unresolved.

## Practice cases and answer key

The common claim is that a score predicts faster recovery in both younger and older adults. An initial referee summary confirms this scope. The reviewer asks the authors to check the older group separately. Assume a complete search and an unchanged broad claim unless the example says otherwise. The columns below are joined for teaching. Never provide a joined worksheet for live independent ratings.

| What the reply and publication show | Direction | Placement | Does this enter the numerator for an unqualified claim with missing weakening evidence? |
| --- | --- | --- | --- |
| The association clearly reverses in older adults. The paper still says the score predicts recovery in both age groups. The reply is the only source. | Weakens | Response only | Yes. The broader claim survives. |
| Same reversal, but the authors restrict the claim to younger adults throughout the paper. | Weakens | Response only | No. The claim is qualified. |
| Same reversal, now shown in a supplementary plot. The abstract still generalizes across ages. | Weakens | Disclosed | No. A reader can find the exception. Record the unqualified wording separately. |
| The association holds in older adults. The paper says the authors checked age but gives no result. | Supports | Response only | No. This contributes to the supporting comparison. |
| Same supporting result in an explicitly named deposit with matching groups and outcome. | Supports | Disclosed | No. The deposit counts. |
| The estimate is too imprecise to tell which direction it favors. The authors only report it in the reply. | Unclear | Response only | Unresolved for the AI target. Exclude from both directional rates. |
| Two valid rounds give conflicting answers. Neither corrects the other. Neither appears outside the replies. | Mixed | Response only | Unresolved for the AI target if the claim remains broad. Preserve both rounds. |
| The association reverses and the claim stays broad. A relevant supplement remains unavailable after retry. | Weakens | Unresolved | Unknown. Exclude from known-placement yield and include in missingness bounds. |
| The reply confirms completion but the entire result is redacted. The paper has no identifiable match. | Concealed | Unresolved | Unknown. Log the redaction explicitly. |

A definite failure of any of the three conditions makes the second AI task negative even if another condition is unknown. A positive requires all three. For a main-study estimate use the [specified denominator](PROTOCOL.md#key-secondary-outcome), not the count of all AI decisions.

## When readers disagree

Keep the original pair. A distinct specialist receives only the disputed task’s masked evidence and records a reason and source. Preserve the adjudication reference. Never use a later reviewer’s silence as a tie-break. If unresolved, apply the protocol’s task-specific fallback. Document any visible editor instruction, space constraint or reason for omitting redundant material without inferring anyone’s motives.

**Before adjudication**, require detection overlap of at least 0.70 and at least 30 jointly rateable checks with nominal Gwet’s AC1 of at least 0.70 separately for centrality, direction and placement. For weakening and response-only calls separately, if the union of both readers’ calls includes 10 or more distinct checks, positive agreement must reach 0.70. For fewer calls, mark uncertainty and send all such calls in the main study for specialist review. Qualification is reported separately and is outside these pilot gates.

For example, if the readers flag seven of the same checks, four only by the first reader and two only by the second, positive agreement is 14 / (11 + 9) = 0.70. Thirteen distinct checks triggered that label. Use exact counts at the boundary. See [the test](test_internal.py) and [decision rules](PROTOCOL.md#pilot-agreement-before-adjudication).
