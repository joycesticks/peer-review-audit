# What happens to the extra work scientists do during peer review?

Imagine you read a paper about a blood test that predicts how quickly people recover. A reviewer asks a good question. Does it work just as well for older patients?

The authors go back to their data. In older patients the prediction actually runs in the opposite direction. They explain this to the reviewer. **Would you know that if you only read the paper?**

That’s what I want to find out. When a reviewer asks scientists to double-check a finding, are the results that weaken it more likely to stay in the back-and-forth with reviewers than the ones that support it?

[Follow the study on ResearchHub](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims) · [Read the proposed rules](PROTOCOL.md) · [Try the software](REPRODUCE.md)

## One result, three different papers

The blood test is made up. Here’s how we’d handle three possible endings.

| What makes it into the paper? | Where is the extra result? | What would the reader take away? |
| --- | --- | --- |
| The article or supplement reports what happened in older patients. | Published | A reader can find the exception. We’ll also check whether the headline reflects it. |
| The paper now says the test works in younger patients. It drops the broader claim everywhere. | Only in the reply | The authors narrowed the claim. That’s a useful outcome of peer review. |
| The paper still says the test works across ages. | Only in the reply | A reader could take away a claim the authors’ own follow-up calls into question. |

If a relevant file is missing, we record that we can’t tell. We won’t count a broken link as a missing result. And none of these cases tells us why the authors or editors made their decision.

## How we’ll check

We picked *Nature Communications* because it publishes [reviewer comments and replies](https://www.nature.com/ncomms/submit/tpr-faq) alongside many papers. The first step will be a trial run on 100 papers after practicing on 15 others. We’ll look at 2024 and 2025 research involving people or mice. We’ll write down our rules publicly before we pick the papers.

Different people will answer two questions independently. Did the extra work strengthen or weaken the claim? Where did the result appear? AI will also look for the checks. We’ll measure what it misses and how often it raises a false alarm.

We’ll compare results across the whole sample and then look within papers that have both kinds of results. That second comparison matters. Some teams might publish more detail about everything they do. We don’t want differences between teams to look like a preference for good news.

## Where things stand

**14 December 2026 · A test with made-up papers.** Would you be as confident in 200 results if they came from 25 papers as you would if they came from 100? We [ran both versions](MAIN_REHEARSAL.md) with the same number of results on each side. The difference was exactly the same. How certain we could be about it changed enough to change the conclusion. These are software checks. We have no study results, the pilot remains unregistered and we haven’t selected papers.

**14 December 2026 · Preparing the pilot.** We [looked for earlier studies](PRIOR_WORK.md) and found researchers who tracked whether scientists did what they promised during review. Our question starts a step later. If the scientists already ran the test and told the reviewer what happened, does the answer predict who else gets to see it?

[Draft 6](PROTOCOL.md) includes a [reader guide with nine examples](CODEBOOK.md#practice-cases-and-answer-key). Take the same surprising result and change just one thing. If it’s in a supplement, it counts as published. If we can’t open the supplement, we can’t tell. Those are two different answers.

The [preparation checklist](REGISTRATION.md) shows what is still open. The [software test record](REHEARSAL.md) includes fictional examples and the exact files we tested.

**13 December 2026 · Design review.** We’ve tested the software with fictional records and simulated AI replies. No papers have been selected for the study. We have no estimate of how often this happens. We still need to confirm the human review team and register the pilot before selecting papers. If the pilot supports going further, the next study would use 1,250 different papers. We’ll report what we learn even if we stop after the pilot.

**What changed in [Draft 5](https://github.com/joycesticks/peer-review-audit/blob/3a5500a745f0b3b15621f26f8c41c073ba0efbb7/PROTOCOL.md#in-house-statistical-checks)?** I originally planned to bring in a separate statistician. We’ll handle the analysis ourselves and run the pilot numbers two different ways. If the answers disagree, we’ll stop and work out why. Both programs could still share a bad assumption. We’ll describe this as an internal check.

The people reading the papers still need to make their own judgments. Running the same paper through AI twice can’t tell us whether two people would agree about what the authors found.

If you read the example above, would you want the result for older patients in the paper even after the authors limited their claim to younger patients? I’d love to hear why in the [ResearchHub discussion](https://www.researchhub.com/proposal/34061/do-papers-omit-results-that-weaken-their-claims/conversation).

## What’s here

- [Pilot protocol and decision rules](PROTOCOL.md) with the proposed analysis for the larger study
- [Reproduction guide](REPRODUCE.md) with the offline demo, software checks and limits
- [Literature search](retrieve.py), [AI preparation and checks](extract.py), [instructions](model-instructions.txt) and [response format](response.schema.json)
- [Main-study rehearsal](MAIN_REHEARSAL.md) with [fictional inputs](main_demo.py), [primary estimates](main_analysis.py), [cross-check](check_main.py), [missing-data scenarios](sensitivity.py) and [model validation](validation.py)
- [Pilot decision software](pilot.py), [internal cross-check](verify_pilot.py), [blank private forms](forms.py) and [fictional example](demo.py)

Please keep identifiable case material, confidential reviews and unverified allegations out of public comments and issues.
