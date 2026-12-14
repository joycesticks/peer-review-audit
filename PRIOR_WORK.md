# Has someone already tested this?

**Search completed 13 December 2026 • Planning evidence for [Draft 6](PROTOCOL.md).**

Imagine a reviewer asks for two more analyses. One supports the paper’s main claim and one weakens it. The authors tell the reviewer about both. If you open the paper, which results can you find?

We looked for a public study in any field that identified completed checks requested by reviewers, classified the evidence relative to a central claim and compared reporting rates for weakening and supporting results. We found close precedents for each step. We did not identify a direct test of this combination. Similar work could be unpublished, unindexed or described in different terms. We make no claim of priority.

## What we learned

| Prior study | How it relates to this audit |
| --- | --- |
| [AutoSupervision · Li and colleagues, 2026](https://arxiv.org/pdf/2607.27845) | The team linked reviewer concerns, replies and article evidence in Nature Communications. From a source corpus of 56,000 papers, it sampled 557 test papers with 6,543 distinct concerns. Its labels concern visible changes, resolution and manuscript locations. The filters exclude concerns whose targets exist only in the rebuttal, an external repository or another unavailable source. Those rules could screen out cases we need. No comparison of disclosure by the direction of a completed result was identified. See Table 1, “Episode Export” on page 6 and Table 5. |
| [Hopewell and colleagues · BMJ, 2014](https://www.bmj.com/content/349/bmj.g4145) | The researchers traced comments, responses and manuscript changes across 93 randomized trial reports. Reviewers requested or recommended additional analyses for 20 manuscripts. Their positive and negative ratings concern the quality of reporting. They do not tell us whether a completed check supported the claim and where readers could find the result. See Tables 4–5. |
| [Cairo and colleagues · Social psychology, 2020](https://doi.org/10.1177/0146167220903896) | Researchers compared dissertations with subsequent articles. Unsupported hypotheses were more likely to disappear. This supports the broader idea of selective reporting. The evidence was in dissertations before publication. Our question concerns tests generated in response to reviewers. |
| [Commitment Checklist · Chen and Gurevych, 2026](https://arxiv.org/html/2603.00003v1) | The authors compared promises in conference rebuttals with final ICLR 2025 and EMNLP 2024 papers. Promises included extra experiments. A missing promised experiment may never have been performed. The proposed audit requires a completed check with a documented result. Their unfulfilled commitment rate cannot estimate our expected omission rate. |
| [Demanding peer review · Jiang and colleagues, 2026](https://arxiv.org/html/2604.14047v1) | The authors classified reviewer pressure on central claims, author strategies and later resolution in Nature Communications exchanges from 2017 through 2024. They allow a concern to count as resolved when it is never raised again. Reviewer satisfaction does not establish that the published record contains the result. See Appendix I. |
| [Reviewer–author exchanges · Dong and colleagues, December 10, 2026](https://arxiv.org/abs/2612.16885) | The authors analyzed 652,900 question–response pairs in Nature Communications from 2017 through 2025. Both proposed publication years are represented. They studied AI use, question content and diversity. The date range and journal are established sources for this research. |
| [Chan and colleagues · JAMA, 2004](https://pubmed.ncbi.nlm.nih.gov/15161896/) | A comparison of trial protocols with publications covered 3,736 outcomes across 102 trials. Statistically significant outcomes were more likely to be fully reported. Here the starting point was a protocol. Statistical significance alone cannot indicate whether a finding weakens the central claim. |
| [Hopewell and colleagues · Trials, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5765661/) | Of 94 authors who reported a request for additional analyses, 83 said they complied. Respondents also reported requests to alter conclusions. Survey answers cannot verify where each completed result appeared. This is a useful comparison for the definition of a request, but the counts are at author level. |
| [Lazarus and colleagues · Journal of Clinical Epidemiology, 2016](https://pubmed.ncbi.nlm.nih.gov/27164274/) | The authors traced examples of misleading presentation identified in peer review and checked what changed in the published articles. This overlaps the secondary question about claims that remain unqualified. A claim can become more cautious even if the result that prompted the change remains in the exchange. |
| [Robustness of evidence reported in preprints during peer review · 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9553196/) | Of 1,606 quantitative estimates in COVID-19 preprints, 173 were absent from the corresponding publications. The starting evidence already existed in a preprint. A comparison of versions alone cannot capture a test that first appears in correspondence and stays there. |
| [Garcia-Costa and colleagues · Royal Society Open Science, 2022](https://pubmed.ncbi.nlm.nih.gov/36117870/) | The study measured how the amount of statistical content changed during review across 27,467 submissions to four journals. A paper can gain statistical content while leaving out a particular result. The direction of individual checks is central to the proposed audit. |

## Public code and data

- [rustlab1/PreprintPaperTracker](https://github.com/rustlab1/PreprintPaperTracker) — Yin and colleagues compared claims and hedging in 72,644 matched biomedical abstract pairs. Their coding rules are relevant to our secondary question about how claims change. The abstracts cannot show which reviewer-generated tests appeared only in replies.
- [allenai/aries](https://github.com/allenai/aries) — Aligns reviewer comments with scientific manuscript edits. It offers a model for linking text across versions. An identified edit alone does not establish the direction of the underlying evidence.
- [RuxueHan/Aspect-Sentiment-Analysis-of-Peer-Review-in-NC](https://github.com/RuxueHan/Aspect-Sentiment-Analysis-of-Peer-Review-in-NC) — Splits Nature Communications review files into rounds and analyzes sentiment in reviewer comments. A critical reviewer can ask for an experiment that ultimately supports the paper.
- [jang1563/bioreview-bench](https://github.com/jang1563/bioreview-bench) — Benchmarks automated peer review against human concerns. Its comparison concerns which problems reviewers spot.

## Related public registrations

- [Quantifying Manuscript Changes Associated with Peer Review](https://osf.io/q2nem/) — Compares preprints with publications on dimensions including statistical reporting and transparency. Its public description does not present the proposed comparison.
- [Are Rebuttals That Narrow Their Claims More Persuasive?](https://osf.io/xaqdz/) — An exploratory ICLR project asks whether narrowing a claim in a rebuttal predicts a higher reviewer rating. That outcome differs from disclosure of a completed check.
- [Publication Bias · Results-blind and transparent peer review](https://osf.io/audfp/) — Compares review models at BMC Psychology, including the distribution of research results and reviewer sentiment. The proposed audit compares findings from the same review process, including tests within the same paper.

## Design implications

- Start with the review exchange. Requiring a visible edit first could remove the very checks under study.
- Keep a promise separate from a completed result. Agreement with a reviewer and statistical significance are both inadequate proxies for whether evidence supports the claim.
- Check supplements and explicitly named deposits. Classify missing relevant files separately. A shortened claim may be a reasonable response even if its supporting analysis stays in the reply.
- Retain the within-paper comparison. Two groups can differ in how much supporting material they publish. The pilot counts papers with both kinds of results before testing whether either kind is less likely to appear.

## Search record

We prioritized likely matches using keywords in titles, descriptions and available abstracts. We inspected the strongest candidates in the papers, repositories and registration materials. This was a targeted search with one screening process. No individual study histories were selected from this search. The public project repository appeared in the results and was excluded as a precedent.

| Source | Queries or citation seeds | Parsed records | Distinct URLs within source |
| --- | ---: | ---: | ---: |
| GitHub repositories | 21 | 954 | 832 |
| PubMed | 8 | 728 | 673 |
| OpenAlex | 12 | 728 | 700 |
| OSF registrations | 11 | 264 | 253 |
| DataCite | 5 | 496 | 480 |
| Crossref | 3 | 300 | 296 |
| Zenodo | 2 | 50 | 50 |
| OpenAlex citations | 3 | 213 | 210 |

The rows overlap. Counts describe retrieved records, not full texts read. Search results and ranks change. The first 100 ranked records per query were taken for GitHub, OpenAlex topic searches and Crossref, up to 250 for DataCite and 25 for Zenodo. PubMed returned 730 hits across searches, of which 728 were parsed as journal articles. OSF screening used registration titles and selected study materials.

The additional GitHub code search surfaced 23 files across two results pages. We checked file and repository names and selected snippets. The Google Scholar check covered the first results page and titles of all 18 citing entries it listed for the 2018 Hopewell survey. Supplementary searches included web-indexed preprints, arXiv full text, public ResearchHub and X results, AsPredicted and conference materials. The list below covers the database and browser searches. It omits ad hoc web lookups.

## Rerun the searches

<details>
<summary>GitHub repositories</summary>

- [gh1](https://api.github.com/search/repositories?q=%22peer+review%22+%22author+responses%22+in%3Areadme&per_page=100) `"peer review" "author responses" in:readme`
- [gh2](https://api.github.com/search/repositories?q=%22peer+review%22+%22Nature+Communications%22+%22reports%22+in%3Areadme&per_page=100) `"peer review" "Nature Communications" "reports" in:readme`
- [gh3](https://api.github.com/search/repositories?q=%22peer+review%22+%22selective+reporting%22+in%3Areadme&per_page=100) `"peer review" "selective reporting" in:readme`
- [gh4](https://api.github.com/search/repositories?q=%22peer+review%22+%22reviewer-requested%22+in%3Areadme&per_page=100) `"peer review" "reviewer-requested" in:readme`
- [gh5](https://api.github.com/search/repositories?q=%22peer+review%22+%22rebuttal%22+%22revision%22+in%3Areadme&per_page=100) `"peer review" "rebuttal" "revision" in:readme`
- [gh6](https://api.github.com/search/repositories?q=%22peer+review%22+%22author+response%22+in%3Aname%2Cdescription%2Ctopics&per_page=100) `"peer review" "author response" in:name,description,topics`
- [gh7](https://api.github.com/search/repositories?q=%22peer+review%22+%22open+peer+review%22+analysis+in%3Areadme&per_page=100) `"peer review" "open peer review" analysis in:readme`
- [gh8](https://api.github.com/search/repositories?q=%22reviewer+comments%22+%22author+responses%22+dataset+in%3Areadme&per_page=100) `"reviewer comments" "author responses" dataset in:readme`
- [gh9](https://api.github.com/search/repositories?q=%22peer+review%22+%22response+letters%22+in%3Areadme&per_page=100) `"peer review" "response letters" in:readme`
- [gh10](https://api.github.com/search/repositories?q=%22peer+review%22+%22changes%22+manuscripts+in%3Adescription&per_page=100) `"peer review" "changes" manuscripts in:description`
- [gh11](https://api.github.com/search/repositories?q=%22peer+review+files%22+%22Nature+Communications%22+in%3Areadme&per_page=100) `"peer review files" "Nature Communications" in:readme`
- [gh12](https://api.github.com/search/repositories?q=%22peer+review%22+%22additional+experiments%22+%22author+responses%22+in%3Areadme&per_page=100) `"peer review" "additional experiments" "author responses" in:readme`
- [gh13](https://api.github.com/search/repositories?q=%22peer+review%22+%22response-only%22+%22claims%22+in%3Areadme&per_page=100) `"peer review" "response-only" "claims" in:readme`
- [gh14](https://api.github.com/search/repositories?q=%22reviewer-requested%22+%22selective+reporting%22+in%3Areadme&per_page=100) `"reviewer-requested" "selective reporting" in:readme`
- [gh15](https://api.github.com/search/repositories?q=%22reviewer-requested%22+%22omission%22+in%3Areadme&per_page=100) `"reviewer-requested" "omission" in:readme`
- [gh16](https://api.github.com/search/repositories?q=%22peer+review%22+%22rebuttal%22+%22camera-ready%22+%22commitments%22+in%3Areadme&per_page=100) `"peer review" "rebuttal" "camera-ready" "commitments" in:readme`
- [gh17](https://api.github.com/search/repositories?q=%22author+rebuttals%22+%22Nature+Communications%22+in%3Areadme&per_page=100) `"author rebuttals" "Nature Communications" in:readme`
- [gh18](https://api.github.com/search/repositories?q=%22open+peer+review%22+%22changes%22+%22revisions%22+in%3Areadme&per_page=100) `"open peer review" "changes" "revisions" in:readme`
- [gh19](https://api.github.com/search/repositories?q=%22peer+review%22+%22reporting+bias%22+%22reviewer+comments%22+in%3Areadme&per_page=100) `"peer review" "reporting bias" "reviewer comments" in:readme`
- [gh20](https://api.github.com/search/repositories?q=%22peer+review%22+%22Nature+Communications%22+in%3Adescription&per_page=100) `"peer review" "Nature Communications" in:description`
- [gh21](https://api.github.com/search/repositories?q=%22rebuttal%22+%22verification%22+%22revisions%22+%22author+responses%22+in%3Areadme&per_page=100) `"rebuttal" "verification" "revisions" "author responses" in:readme`

</details>

<details>
<summary>PubMed</summary>

- [pm1](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review%22%5Btiab%5D+OR+%22peer+reviewers%22%5Btiab%5D%29+AND+%28%28%22additional+analyses%22%5Btiab%5D+OR+%22additional+experiments%22%5Btiab%5D+OR+%22additional+data%22%5Btiab%5D+OR+%22additional+analysis%22%5Btiab%5D+OR+%22new+analyses%22%5Btiab%5D%29+AND+%28manuscript%2A%5Btiab%5D+OR+reviewer%2A%5Btiab%5D%29%29&retmode=json&retmax=500) `("peer review"[tiab] OR "peer reviewers"[tiab]) AND (("additional analyses"[tiab] OR "additional experiments"[tiab] OR "additional data"[tiab] OR "additional analysis"[tiab] OR "new analyses"[tiab]) AND (manuscript*[tiab] OR reviewer*[tiab]))`
- [pm2](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review%22%5Btiab%5D+OR+%22peer+reviewers%22%5Btiab%5D%29+AND+%28%22author+responses%22%5Btiab%5D+OR+%22authors%E2%80%99+replies%22%5Btiab%5D+OR+%22rebuttal+letters%22%5Btiab%5D+OR+%22response+letters%22%5Btiab%5D+OR+%22rebuttals%22%5Btiab%5D+OR+%22authors%E2%80%99+responses%22%5Btiab%5D+OR+%22authors%E2%80%99+response%22%5Btiab%5D%29&retmode=json&retmax=500) `("peer review"[tiab] OR "peer reviewers"[tiab]) AND ("author responses"[tiab] OR "authors’ replies"[tiab] OR "rebuttal letters"[tiab] OR "response letters"[tiab] OR "rebuttals"[tiab] OR "authors’ responses"[tiab] OR "authors’ response"[tiab])`
- [pm3](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review%22%5Btiab%5D+OR+%22peer+reviewers%22%5Btiab%5D%29+AND+%28%22changes%22%5Btiab%5D+OR+%22change%22%5Btiab%5D+OR+%22impact%22%5Btiab%5D+OR+%22influence%22%5Btiab%5D%29+AND+%28manuscript%2A%5Btiab%5D+OR+%22reviewer+comments%22%5Btiab%5D+OR+%22reviewers%E2%80%99+comments%22%5Btiab%5D%29+AND+%28reporting%5Btiab%5D+OR+conclusion%2A%5Btiab%5D+OR+interpretation%5Btiab%5D+OR+revisions%5Btiab%5D+OR+%22statistical+analysis%22%5Btiab%5D%29&retmode=json&retmax=500) `("peer review"[tiab] OR "peer reviewers"[tiab]) AND ("changes"[tiab] OR "change"[tiab] OR "impact"[tiab] OR "influence"[tiab]) AND (manuscript*[tiab] OR "reviewer comments"[tiab] OR "reviewers’ comments"[tiab]) AND (reporting[tiab] OR conclusion*[tiab] OR interpretation[tiab] OR revisions[tiab] OR "statistical analysis"[tiab])`
- [pm4](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review%22%5Btiab%5D+OR+%22reviewer%22%5Btiab%5D%29+AND+%28%22selective+reporting%22%5Btiab%5D+OR+%22outcome+reporting+bias%22%5Btiab%5D+OR+%22spin%22%5Btiab%5D+OR+%22p-hacking%22%5Btiab%5D+OR+%22significance+chasing%22%5Btiab%5D%29+AND+%28revision%2A%5Btiab%5D+OR+manuscript%2A%5Btiab%5D+OR+journal%2A%5Btiab%5D+OR+reviewer%2A%5Btiab%5D%29&retmode=json&retmax=500) `("peer review"[tiab] OR "reviewer"[tiab]) AND ("selective reporting"[tiab] OR "outcome reporting bias"[tiab] OR "spin"[tiab] OR "p-hacking"[tiab] OR "significance chasing"[tiab]) AND (revision*[tiab] OR manuscript*[tiab] OR journal*[tiab] OR reviewer*[tiab])`
- [pm5](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review+reports%22%5Btiab%5D+OR+%22open+peer+review%22%5Btiab%5D+OR+%22transparent+peer+review%22%5Btiab%5D%29+AND+%28empirical%5Btiab%5D+OR+analys%2A%5Btiab%5D+OR+request%2A%5Btiab%5D+OR+dataset%2A%5Btiab%5D+OR+manuscript%2A%5Btiab%5D%29&retmode=json&retmax=500) `("peer review reports"[tiab] OR "open peer review"[tiab] OR "transparent peer review"[tiab]) AND (empirical[tiab] OR analys*[tiab] OR request*[tiab] OR dataset*[tiab] OR manuscript*[tiab])`
- [pm6](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22reviewer-requested%22%5Btiab%5D+OR+%22reviewer+requests%22%5Btiab%5D+OR+%22reviewer-suggested%22%5Btiab%5D+OR+%22requested+by+reviewers%22%5Btiab%5D+OR+%22requested+by+peer+reviewers%22%5Btiab%5D+OR+%22reviewers+requested%22%5Btiab%5D%29+AND+%28experiment%2A%5Btiab%5D+OR+analyses%5Btiab%5D+OR+revision%2A%5Btiab%5D+OR+report%2A%5Btiab%5D%29&retmode=json&retmax=500) `("reviewer-requested"[tiab] OR "reviewer requests"[tiab] OR "reviewer-suggested"[tiab] OR "requested by reviewers"[tiab] OR "requested by peer reviewers"[tiab] OR "reviewers requested"[tiab]) AND (experiment*[tiab] OR analyses[tiab] OR revision*[tiab] OR report*[tiab])`
- [pm7](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22rebuttal%22%5Btiab%5D+OR+%22peer+review+file%2A%22%5Btiab%5D+OR+%22response+to+reviewers%22%5Btiab%5D+OR+%22review+reports%22%5Btiab%5D%29+AND+%28paper%2A%5Btiab%5D+OR+%22author+response%2A%22%5Btiab%5D%29+AND+%28manuscript%2A%5Btiab%5D+OR+%22open+peer+review%22%5Btiab%5D+OR+%22transparent+peer+review%22%5Btiab%5D%29&retmode=json&retmax=500) `("rebuttal"[tiab] OR "peer review file*"[tiab] OR "response to reviewers"[tiab] OR "review reports"[tiab]) AND (paper*[tiab] OR "author response*"[tiab]) AND (manuscript*[tiab] OR "open peer review"[tiab] OR "transparent peer review"[tiab])`
- [pm8](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=%28%22peer+review%22%5Bti%5D+OR+%22peer+reviewers%22%5Bti%5D%29+AND+%28reporting%5Bti%5D+OR+%22conclusions%22%5Bti%5D+OR+%22spin%22%5Bti%5D+OR+%22revisions%22%5Bti%5D+OR+%22experiments%22%5Bti%5D+OR+%22outcomes%22%5Bti%5D+OR+%22claims%22%5Bti%5D%29&retmode=json&retmax=500) `("peer review"[ti] OR "peer reviewers"[ti]) AND (reporting[ti] OR "conclusions"[ti] OR "spin"[ti] OR "revisions"[ti] OR "experiments"[ti] OR "outcomes"[ti] OR "claims"[ti])`

</details>

<details>
<summary>OpenAlex</summary>

- [oa1](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22additional+analyses%22+AND+reviewers&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "additional analyses" AND reviewers`
- [oa2](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22requests%22+AND+%22additional+experiments%22&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "requests" AND "additional experiments"`
- [oa3](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22author+responses%22+AND+%28changes+OR+analysis%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "author responses" AND (changes OR analysis)`
- [oa4](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22reviewer+comments%22+AND+%22manuscript+revisions%22&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"reviewer comments" AND "manuscript revisions"`
- [oa5](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22selective+reporting%22+AND+manuscripts&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "selective reporting" AND manuscripts`
- [oa6](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22statistical+significance%22+AND+revisions&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "statistical significance" AND revisions`
- [oa7](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22Nature+Communications%22+AND+%28%22review+reports%22+OR+%22author+responses%22+OR+%22peer+review+files%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "Nature Communications" AND ("review reports" OR "author responses" OR "peer review files")`
- [oa8](https://api.openalex.org/works?filter=title_and_abstract.search%3A%28%22author+rebuttals%22+OR+%22rebuttal+letters%22%29+AND+%28%22revisions%22+OR+%22changes%22+OR+%22manuscripts%22+OR+%22verification%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `("author rebuttals" OR "rebuttal letters") AND ("revisions" OR "changes" OR "manuscripts" OR "verification")`
- [oa9](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22camera-ready%22+AND+%28%22rebuttals%22+OR+%22author+commitments%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"camera-ready" AND ("rebuttals" OR "author commitments")`
- [oa10](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%28%22manuscript+changes%22+OR+%22reviewer+requests%22+OR+%22reviewer-requested%22+OR+%22reviewers+requested%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND ("manuscript changes" OR "reviewer requests" OR "reviewer-requested" OR "reviewers requested")`
- [oa11](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22spin%22+AND+%28%22reviewers%22+OR+%22reviewer%22%29+AND+%28%22revision%22+OR+%22manuscripts%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "spin" AND ("reviewers" OR "reviewer") AND ("revision" OR "manuscripts")`
- [oa12](https://api.openalex.org/works?filter=title_and_abstract.search%3A%22peer+review%22+AND+%22reviewer+comments%22+AND+%28%22implementation%22+OR+%22incorporated%22+OR+%22addressed%22+OR+%22revisions%22%29&per_page=100&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) `"peer review" AND "reviewer comments" AND ("implementation" OR "incorporated" OR "addressed" OR "revisions")`

</details>

<details>
<summary>OSF registrations</summary>

- [osf1](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=peer+review&page%5Bsize%5D=100) · [page 2](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=peer+review&page%5Bsize%5D=100&page=2) `peer review`
- [osf2](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=peer-review&page%5Bsize%5D=100) `peer-review`
- [osf3](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=reviewer+comments&page%5Bsize%5D=100) `reviewer comments`
- [osf4](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=selective+reporting&page%5Bsize%5D=100) `selective reporting`
- [osf5](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=reporting+bias&page%5Bsize%5D=100) `reporting bias`
- [osf6](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=author+responses&page%5Bsize%5D=100) `author responses`
- [osf7](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=peer+reviewers&page%5Bsize%5D=100) `peer reviewers`
- [osf8](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=peer-reviewers&page%5Bsize%5D=100) `peer-reviewers`
- [osf9](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=rebuttal&page%5Bsize%5D=100) `rebuttal`
- [osf10](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=manuscript+revision&page%5Bsize%5D=100) `manuscript revision`
- [osf11](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=reviewer+requests&page%5Bsize%5D=100) `reviewer requests`

</details>

<details>
<summary>DataCite</summary>

- [dc1](https://api.datacite.org/dois?query=titles.title%3A%28%22peer+review%22+OR+%22peer-review%22%29+AND+%28titles.title%3A%28manuscript%2A+OR+reporting+OR+revision%2A+OR+%22author+responses%22+OR+results+OR+experiments+OR+conclusion%2A+OR+%22Nature+Communications%22+OR+%22additional+analyses%22+OR+reviewers%29%29&page%5Bsize%5D=250&fields%5Bdois%5D=doi%2Ctitles%2Cdescriptions%2Curl%2Cpublished) `titles.title:("peer review" OR "peer-review") AND (titles.title:(manuscript* OR reporting OR revision* OR "author responses" OR results OR experiments OR conclusion* OR "Nature Communications" OR "additional analyses" OR reviewers))`
- [dc2](https://api.datacite.org/dois?query=titles.title%3A%28%22reporting+bias%22+OR+%22selective+reporting%22%29+AND+descriptions.description%3A%28%22peer+review%22+OR+%22reviewers%22%29&page%5Bsize%5D=250&fields%5Bdois%5D=doi%2Ctitles%2Cdescriptions%2Curl%2Cpublished) `titles.title:("reporting bias" OR "selective reporting") AND descriptions.description:("peer review" OR "reviewers")`
- [dc3](https://api.datacite.org/dois?query=titles.title%3A%28%22reviewer+comments%22+OR+%22peer+review+reports%22+OR+%22peer+review+files%22+OR+%22author+rebuttals%22+OR+%22reviewer+requests%22+OR+%22author+responses%22%29&page%5Bsize%5D=250&fields%5Bdois%5D=doi%2Ctitles%2Cdescriptions%2Curl%2Cpublished) `titles.title:("reviewer comments" OR "peer review reports" OR "peer review files" OR "author rebuttals" OR "reviewer requests" OR "author responses")`
- [dc4](https://api.datacite.org/dois?query=titles.title%3A%28%22peer+review%22+OR+%22peer-review%22%29+AND+titles.title%3A%28%22changes%22+OR+%22impact%22+OR+%22revisions%22+OR+%22influence%22+OR+%22effect%22+OR+%22reporting%22%29+AND+%28client-id%3Aosf.osf+OR+client-id%3Afigshare.figshare+OR+client-id%3Adryad.dryad+OR+client-id%3Adataverse.harvard%29&page%5Bsize%5D=250&fields%5Bdois%5D=doi%2Ctitles%2Cdescriptions%2Curl%2Cpublished) `titles.title:("peer review" OR "peer-review") AND titles.title:("changes" OR "impact" OR "revisions" OR "influence" OR "effect" OR "reporting") AND (client-id:osf.osf OR client-id:figshare.figshare OR client-id:dryad.dryad OR client-id:dataverse.harvard)`
- [dc5](https://api.datacite.org/dois?query=titles.title%3A%28%22reviewer+requests%22+OR+%22reviewer-requested%22+OR+%22peer+review+files%22+OR+%22author+rebuttals%22+OR+%22rebuttal+letters%22+OR+%22peer+review+and+manuscript%22%29&page%5Bsize%5D=250&fields%5Bdois%5D=doi%2Ctitles%2Cdescriptions%2Curl%2Cpublished) `titles.title:("reviewer requests" OR "reviewer-requested" OR "peer review files" OR "author rebuttals" OR "rebuttal letters" OR "peer review and manuscript")`

</details>

<details>
<summary>Crossref</summary>

- [cr1](https://api.crossref.org/works?query.title=peer+review+author+responses+impact+changes+manuscript+reporting&rows=100&select=DOI%2Ctitle%2Cabstract&filter=type%3Ajournal-article) `peer review author responses impact changes manuscript reporting`
- [cr2](https://api.crossref.org/works?query.title=peer+reviewers+requests+additional+analyses+experiments+revisions+rebuttal&rows=100&select=DOI%2Ctitle%2Cabstract&filter=type%3Ajournal-article) `peer reviewers requests additional analyses experiments revisions rebuttal`
- [cr3](https://api.crossref.org/works?query.title=peer+review+changes+statistical+significance+reporting+bias+manuscripts&rows=100&select=DOI%2Ctitle%2Cabstract&filter=type%3Ajournal-article) `peer review changes statistical significance reporting bias manuscripts`

</details>

<details>
<summary>Zenodo</summary>

- [zen1](https://zenodo.org/api/records?q=metadata.title%3A%28%22peer+review%22+OR+%22peer-review%22%29+AND+metadata.title%3A%28revision%2A+OR+reporting+OR+manuscript%2A+OR+author%2A+OR+effect%2A+OR+impact%2A+OR+changes%29&size=25) `metadata.title:("peer review" OR "peer-review") AND metadata.title:(revision* OR reporting OR manuscript* OR author* OR effect* OR impact* OR changes)`
- [zen2](https://zenodo.org/api/records?q=metadata.title%3A%28%22reviewer+comments%22+OR+%22peer+review+reports%22+OR+%22peer+review+files%22+OR+%22author+rebuttals%22+OR+%22reviewer+requests%22+OR+%22author+responses%22%29&size=25) `metadata.title:("reviewer comments" OR "peer review reports" OR "peer review files" OR "author rebuttals" OR "reviewer requests" OR "author responses")`

</details>

<details>
<summary>OpenAlex citations</summary>

- Impact of peer review on reports of randomised trials published in open peer review journals: retrospective before and after study — [page 1](https://api.openalex.org/works?filter=cites%3AW2043169285&per_page=100&page=1&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index) · [page 2](https://api.openalex.org/works?filter=cites%3AW2043169285&per_page=100&page=2&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index)
- Influence of peer review on the reporting of primary outcome(s) and statistical analyses of randomised trials — [page 1](https://api.openalex.org/works?filter=cites%3AW2770628669&per_page=100&page=1&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index)
- No time for that now! Qualitative changes in manuscript peer review during the Covid-19 pandemic — [page 1](https://api.openalex.org/works?filter=cites%3AW3119051853&per_page=100&page=1&select=title%2Cdoi%2Cid%2Cpublication_year%2Cabstract_inverted_index)

</details>

- [GitHub code search](https://github.com/search?type=code&q=%28%22response-only%22%20OR%20%22rebuttal-only%22%20OR%20%22response_only%22%20OR%20%22rebuttal_only%22%29%20%28%22reviewer-requested%22%20OR%20%22peer%20review%20files%22%20OR%20%22author%20rebuttals%22%20OR%20%22selective%20reporting%22%29) `("response-only" OR "rebuttal-only" OR "response_only" OR "rebuttal_only") ("reviewer-requested" OR "peer review files" OR "author rebuttals" OR "selective reporting")`
- [Google Scholar](https://scholar.google.com/scholar?q=%22peer%20review%22%20%22additional%20analyses%22%20%22reviewers%22%20%22reporting%20bias%22%20manuscript%20changes%20peer%20review%20process) `"peer review" "additional analyses" "reviewers" "reporting bias" manuscript changes peer review process`
