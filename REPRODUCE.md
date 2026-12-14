# Reproduce the rehearsal

This version has no study data. The demo uses invented PubMed responses, original fictional passages, simulated model replies and two sets of 100 fictitious histories. It makes no external requests. No API key is needed.

## Run offline

Use Python 3.12 from this directory.

```sh
python3 -B demo.py
python3 -B -m unittest discover -v
```

The optional PDF check skips if the packages listed in [requirements.txt](requirements.txt) are absent. To include it, use a separate environment with those packages installed.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B -m unittest discover -v
```

### What to expect

| Exercise | Expected behavior |
| --- | --- |
| Search replay | The three invented records include a duplicate DOI and one missing DOI. |
| Two AI tasks | Accept the deliberately well-formed simulated answers. Treat missing answers as abstentions. |
| Two fictional papers with both kinds of checks in a pilot of 100 | The proposed projection is too low for a confirmatory study. |
| Three such papers, other conditions met | The team may consider the larger study. The program cannot authorize it. |

The two-versus-three example is deliberately close to the cutoff. It illustrates a decision we want independently reviewed. Passing a software test tells us nothing about reviewer agreement, the accuracy of an AI model or the actual frequency of missing results.

## What the software does

**Search.** [retrieve.py](retrieve.py) has an offline test double in [demo.py](demo.py) and a separate live PubMed client. The client requires an explicit after-registration flag, a registration link and the correct UTC date. These are operator declarations. The code cannot verify the contents of an OSF registration. Only the appointed custodian should run it on the specified day. Use `python3 retrieve.py --help` to inspect options offline.

The client retrieves PubMed metadata by publication month, subdivides oversized months, reconciles unique identifiers, and saves private responses, translations, timestamps and hashes. It normalizes DOI values, retains the lowest numerical PMID per DOI and flags potential exclusions. Review the translation, missing identifiers, publication types and every exclusion manually. Never open fetched CSVs as trusted spreadsheet formulas. [NCBI explains the retrieval limit here.](https://ncbiinsights.ncbi.nlm.nih.gov/2022/09/13/updated-pubmed-eutilities/)

The custodian must post the frame digest, independently verify the public randomness pulse and retain evidence of verification. Apply `order_key(doi, pmid, verified_output_hex)` to each retained record and sort the tuples in ascending order. The quality-control variant has its own prefix and pulse. The helper computes ordering keys only. It cannot authenticate a beacon or authorize release. The custodian locates review histories and supplements, checks access rights, verifies all rounds, retries missing material, records prior exposure and supplies permitted local files. No automated scraping of publisher sites is included.

**Source packets.** The [protocol](PROTOCOL.md) and [model instructions](model-instructions.txt) control the evidence each task may see. The `packet` function in [demo.py](demo.py) shows the input fields. Supply a JSON array of records, with paths relative to the manifest in a private directory. Files can be UTF-8 text with form feeds between pages or accessible PDFs. Render image-bearing and sparse PDF pages. Add one-based page numbers to each document's `render` list for vector plots and any pages needing visual checks. Confirm legibility, masking and reuse rights separately. Keep identifiers opaque.

**AI workflow.** The following commands work on local files. Replace the example paths with separate, access-controlled locations. Never submit the example commands against the real study until the relevant stage is authorized.

```sh
python3 extract.py prepare A ../private/screen.json ../private/job-a
python3 extract.py check ../private/job-a ../private/output-a.jsonl
```

Preparing a job writes a private requests file and ledger for the [Batch API](https://developers.openai.com/api/docs/guides/batch). The ledger hashes the assembled requests, sources, prompt and schema. Archive the model version, file settings and exact environment. A separate authorized operator must review costs and permissions before submission. This software never submits a request. The check command accepts one or more returned JSONL files, including error files. It matches IDs across unordered results. Unexpected IDs and duplicates halt reconciliation. Invalid or absent answers produce an abstention and a hold for investigation. Preserve raw returns and record deviations. Schema checks cannot establish that a quote is accurate or that a judgment is scientifically correct.

For B, use a separate manifest and job folder only after independent human decisions are frozen. Confirm the digest against the signed lock record. The program checks its format only. Never give the model human labels or earlier predictions. Hold any model drift for review before continuing.

**Independent reading.** Use `python3 forms.py ../private/blank` to generate empty forms. Keep per-reader copies separate. Match the two searches with the recorded crosswalk. Preserve the original independent decisions before adjudications. Never publish completed forms without a separate rights and disclosure review.

**Pilot assessment.** The analyst runs `python3 -B pilot.py ../private/locked` on a reconciled roster and check file. Keep source IDs, inputs and outputs private until authorized for release. The decision report withholds the comparison of omission rates. It cannot verify underlying evidence, staffing or contracts.

### Two inputs to the pilot assessment

pilot_roster.csv contains one row per eligible history. Use stage pilot, ranks 1 through 100, unique paper_id, A for odd and B for even first_reader, both_screens_locked yes, and the unique candidate totals before centrality exclusion after matching for a_total and b_total. Preserve every zero.

locked_checks.csv contains one row per candidate in the human union after deduplication. Use each paper_id and check_id combination once. found_a and found_b are 1 or 0. Each pair of numbered ratings precedes the final adjudicated label. Provide a nonempty adjudication_ref when any disagreement or override occurs.

- central has three levels, primary, indirect and exclude. Rate every matched candidate on the neutral description of work performed, request and claim anchor. For indirect and exclude leave the direction and placement fields empty in this file. Use secondary logs for sensitivity analyses.
- direction has four levels, weakens, supports, mixed and unclear. Use concealed in all three direction columns only if no direction is rateable due to complete concealment. Before coding, the curator flags such tasks for the missingness log. A genuinely conflicted interpretation is distinct from imprecision.
- placement has three levels, disclosed, response_only and unresolved. Code unresolved for a relevant redaction, incomplete access or timeout. Unknown placement never enters directional yield.
- The qualification task uses qualified, unqualified or unresolved in its own file. Its labels never feed the pilot decision.

The code uses exact fractions for gate decisions. With K fixed labels and pooled rater proportions p, chance agreement for nominal AC1 is the sum of p times (1 − p) across labels divided by K − 1. AC1 is observed minus chance agreement, divided by one minus chance agreement. Positive agreement for a label is twice the number of joint calls divided by the total individual calls. A rate is undefined for a zero denominator. The rare-label threshold uses the union of calls, not the sum of ratings.

## Limits of this release

The rehearsal has not tested live PubMed responses, model performance, actual reader independence, payment mechanisms or availability of review files. The larger study’s final analysis, including bootstrap intervals and redaction bounds, is specified in the protocol. It is outside the pilot decision program and will need separate validation before the main registration.
