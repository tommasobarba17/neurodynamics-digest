# Tom's Psychedelic Research Digest

A weekly email of new papers matched to Tom's research interests, written by Claude. It reuses the paper-search pipeline from Patrick Kleine's [Neurodynamics Digest](https://github.com/Pattricksk/neurodynamics-digest) (the rest of this repo is Patrick's original project, left as it was).

| File | What it is |
|---|---|
| `brief.md` | What Tom wants: interests in priority order, sections, tone. **Edit this to change the digest.** |
| `pipeline/queries.json` | The search terms and weights the database search uses. |
| `pipeline/*.py` | Patrick's search scripts (PubMed, Europe PMC, OpenAlex, bioRxiv/medRxiv, arXiv, ClinicalTrials.gov), unchanged. |
| `routine-prompt.md` | Step-by-step instructions the weekly scheduled task follows. |
| `render_email.py` | Turns an issue file into the email (HTML + plain text). |
| `issues/` | Every issue as JSON, HTML and text. `000-sample` is the first test. |
| `sent-log.md`, `archive/items.jsonl` | Everything already sent, so nothing repeats (and a website could be built later). |
| `preferences.md` | Likes and dislikes Tom has given, which push similar papers up or down. |

To run the search by hand for one week:

```
cd digest/pipeline
python3 fetch_candidates.py --start 2026-12-07 --end 2026-12-13 --sources pubmed,europepmc,openalex,biorxiv,medrxiv,arxiv,clinicaltrials
```
