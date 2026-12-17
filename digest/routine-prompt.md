# Weekly run instructions

This is the text the weekly scheduled task follows (the live copy, with the real recipient address, is stored in the scheduled task itself). Keep the two in step when either changes.

---

Write and send this week's issue of Tom's Psychedelic Research Digest.

1. **Get the repo.** Attach `tommasobarba17/neurodynamics-digest` with push access (add_repo), clone it to `/home/claude/neurodynamics-digest`, and work in its `digest/` folder. Read `digest/brief.md` (the source of truth for interests, sections, format and tone), `digest/preferences.md` and `digest/sent-log.md`. Look at `digest/issues/000-sample.json` and the newest issue for the format.

2. **Feedback.** Search Gmail for replies from Tom to previous digest emails in the last 8 days (subject contains "Psychedelic Research Digest"). Log each like/dislike signal in `preferences.md` (dated, append only) and write any change of scope into `brief.md` with a change-log line.

3. **Window.** The previous Monday to Sunday (e.g. a run on Monday 21 Dec 2026 covers 14 to 20 Dec 2026). The issue number is one more than the newest `issues/<nnn>.json` (the sample is 000).

4. **Database sweep.** `cd digest/pipeline && python3 fetch_candidates.py --start <Monday> --end <Sunday> --sources pubmed,europepmc,openalex,biorxiv,medrxiv,arxiv,clinicaltrials` with a timeout of at least 8 minutes (Europe PMC is slow). Check `out/<Sunday>/stats.json` for failures and rerun a failed source once with `--sources <name>`. Read `out/<Sunday>/candidates.md`, using `candidates.json` for full abstracts and author lists. Ignore obvious noise.

5. **Gap check.** The sweep caps each search, so an important paper can occasionally be missed. Run three or four PubMed searches restricted to the window by entry date (datetype edat; searching by publication date pulls in print issues of papers that were online weeks earlier, as happened with the JAMA mebufotenin trial in the first test): DMT/5-MeO-DMT/mebufotenin/ayahuasca; psilocybin or psychedelic trials in depression; psychedelics with sexual function, relationships or couples; neuroimaging of the self or meditation; and Centre for Psychedelic Research authors. Add anything important the sweep missed.

5b. **Press releases.** Follow the brief's section 8: check the listed company newsrooms and investor pages, the wires and the weekly round-ups with web search, and fetch each release to confirm its date falls in the window and to take the numbers from it. Skip routine announcements and anything already in `sent-log.md`. If a company or regulator item concerns one of the companies on the private conflict list in the scheduled task, give that item (or a post about it) a `private_note` saying so; the note goes in the email but is stripped from the files saved to the public repo.

6. **Choose and write.** Pick 15 to 20 items (fewer in a quiet week) following the brief's priorities and sections, never repeating anything in `sent-log.md`. Write every summary from the paper's own abstract or registry record only, with the key numbers, and say plainly when something could not be checked. Add "Why it matters for you" tied to Tom's published work and broad interests, never to unpublished projects (the repo is public). British spelling, no em dashes, flowing prose.

6b. **Post ideas.** Read `digest/post-style.md` and write two post options in English in two different styles: normally Option 1 in the news style on the strongest press item and Option 2 in the research style on a paper (two research posts on different papers if there is no worthwhile press item). Vary the emoji by topic (🍄 psilocybin, 🧠 brain research, 💊 other drug news and so on), the opening, the Canva heading style and the hashtags, as post-style.md sets out. Put them in the issue JSON as `posts` (fields `paper`, `heading`, `subheading`, `text`, `url`, `hashtags`, optional `note`, optional `private_note`). Every claim must come from the abstract or the company's own release.

7. **Check.** Papers only, no datasets or data/code deposits. Every item must have first appeared online during the window, or up to 14 days before it if indexed late: check the earliest of Crossref `created`/`published-online` (api.crossref.org/works/<doi>) and Europe PMC `firstIndexDate`, and drop anything older (a print-issue date does not count). The post texts must also pass this check. Every press item must be dated within the window on the company's or regulator's own page, and every number in it must appear in that source. Every link must resolve (`curl -sI` the DOI or registry URL). Every number in a summary must appear in its source. Remove anything that fails.

8. **Build.** Save `digest/issues/<nnn>.json` in the sample's format, then `python3 digest/render_email.py digest/issues/<nnn>.json`.

9. **Send.** Use Gmail send_message to `<RECIPIENT_EMAIL>`, subject `Psychedelic Research Digest #<n>: <2–3 short highlights>`, `htmlBody` = the full contents of the rendered `.html` copied exactly (print it in two halves with `head -c`/`tail -c` if the output is cut off). The plain-text `.txt` can go in `body` as well if the call allows the size.

10. **Log and save.** Run `python3 digest/log_issue.py digest/issues/<nnn>.json "SENT <date> <time> UK to <RECIPIENT_EMAIL>" "<subject>"`, which appends the issue to `sent-log.md` and one line per item to `archive/items.jsonl`. Then `git pull --rebase`, commit only the `digest/` changes (not `pipeline/out/`) and push to `main`. Never force-push.

11. **If something breaks.** Still send what you can, say in the email footer what was missing (e.g. a source that failed), and record the failure in the sent-log status line. If the email cannot be sent, save the issue to the repo anyway and log `EMAIL STATUS: FAILED: <reason>`.
