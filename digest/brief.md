# Psychedelic Research Digest: brief (source of truth; last updated 17 Dec 2026)

This file decides what goes into Tom's weekly digest. Every weekly run reads the latest version before choosing papers. When Tom asks for a change, in chat or by replying to an issue, write it here and add a dated line to the change log at the bottom.

This repo is public, so nothing in this file, the issue files or the logs may describe Tom's unpublished work. Refer only to his published papers and broad research interests.

## Reader
- Tom (Dr Tommaso Barba), Research Associate at the Centre for Psychedelic Research, Imperial College London.
- Human psychedelic research: the brain and experiential effects of short-acting psychedelics (N,N-DMT and 5-MeO-DMT, studied with EEG), and the therapeutic role of psychedelics in depression, wellbeing and sexual functioning, including relationships and couples.
- Published work includes the first study of psychedelics and sexual functioning (lead author) and the phase IIa trial of intravenous DMT in major depressive disorder (Erritzoe et al., 2026, Nature Medicine).
- He works across academic research, the delivery of psychedelic therapies in practice, and public science communication, so practical and public-facing angles are welcome.
- Not medically trained: briefly explain clinical scales and terms (e.g. "MADRS, a clinician-rated depression scale scored 0 to 60"). Preclinical rodent work and chemistry are outside his expertise: include them only when they are big, and keep the explanation plain.

## Interests, in priority order
1. DMT and 5-MeO-DMT (incl. ayahuasca and the clinical programmes such as intranasal and inhaled 5-MeO-DMT and intravenous DMT): trials, mechanisms, EEG/imaging, phenomenology, naturalistic use.
2. Psychedelic therapy for depression: trials, secondary analyses, predictors and moderators of response, durability and relapse.
3. Psychedelics and sexuality, romantic relationships, couples, social connection and empathy.
4. Psychological mechanisms and the acute experience: mystical experience, ego dissolution, emotional breakthrough, insight, expectancy, set and setting, blinding.
5. Safety and pharmacology in practice: adverse events, dosing, interactions with SSRIs and other medication.
6. Wellbeing, healthy volunteers, naturalistic and retreat settings.
7. Brain mechanisms in humans (EEG, fMRI, PET), especially complexity/entropy, spectral power and receptor-informed analyses, plus neuroimaging of the self (sense of self, self-referential processing, ego dissolution) and of meditation and related non-drug altered states such as breathwork and hypnosis, with or without psychedelics. Include one to three of these each week when good ones appear.
8. Delivering psychedelic care: implementation, regulation, access, training, health economics.
9. Lower priority: MDMA-assisted therapy, ibogaine, ketamine/esketamine as comparators, big preclinical findings.

## People to watch
Christopher Timmermann, Robin Carhart-Harris, David Erritzoe, David Nutt, Kate Godfrey, Leor Roseman, Matthias Liechti, Frederick Barrett, Gitte Knudsen, Malin Uthaug, Alan Davis. Papers from the Centre for Psychedelic Research are always worth flagging. (The search script's copy of this list is in `pipeline/queries.json`.)

## Skip
- Job adverts and conference announcements.
- Routine company announcements: employee inducement grants, conference or webinar appearances, investor-day logistics, board changes at small companies.
- Datasets and data or code deposits: papers only for now (Tom, 16 Dec 2026); datasets may be added later.
- Non-psychedelic uses of "DMT" (disease-modifying therapy in MS, dance movement therapy).
- Papers with no abstract online, unless they are clearly important; then give the title only and say the abstract was not yet available.

## Sections (in this order; leave a section out in a quiet week)
1. DMT and 5-MeO-DMT
2. Psychedelic therapy and what drives the effect
3. Sexuality, relationships and wellbeing
4. Brain, self and meditation
5. Delivering psychedelic care
6. Reviews worth reading
7. New trials on ClinicalTrials.gov
8. Industry and press releases

## Format and tone
- 15 to 20 items in a normal week (Tom chose this length on 16 Dec 2026); fewer is fine when the week is quiet. Quality over quantity.
- Each item: title (linked to the DOI or registry page), byline (first three authors … last author, number of authors, any people to watch, venue, date), a tag for Preprint or Dataset, then a summary paragraph of what they did and found with the key numbers, then "Why it matters for you" in one or two sentences, including the main caveat.
- Two short intro paragraphs that name the week's headline paper and the main threads.
- British spelling. No em dashes. Flowing, connected sentences rather than strings of short statements. No hype, no filler.
- Only papers first published online during the window, or up to 14 days before it if they were indexed late and have not been sent. A print-issue date is not the publication date: journals such as JAMA print papers weeks after they appear online, so check the first-online date (Crossref `created` or `published-online`, or Europe PMC `firstIndexDate`, whichever is earliest) and drop anything older.
- Never invent a paper, author, number or finding. Every item must come from its abstract or registry record, and every link must resolve.

## Industry and press releases (section 8)
Tom finds pharma and regulator news very useful (17 Dec 2026), so every issue has this section, kept separate from the papers.
- What goes in: company announcements about psychedelic or psychedelic-adjacent drugs (trial results, including topline data shown at investor events; regulatory filings and decisions; new trials starting; financings, acquisitions and partnerships that change a programme), and regulator or government steps (FDA, EMA, MHRA, TGA, DEA scheduling and quota notices, US state programmes such as Oregon, Colorado and New Mexico).
- Where to look each week: the newsrooms or investor pages of Compass Pathways, Usona Institute, Definium Therapeutics (formerly MindMed), GH Research, Helus Pharma (formerly Cybin), AbbVie (bretisilocin), Eli Lilly (the former AtaiBeckley programmes BPL-003 and VLS-01), Resilient (formerly Lykos), Reunion Neuroscience, Gilgamesh, Psyence BioMed, Optimi Health and similar; the wires (GlobeNewswire, Business Wire, PR Newswire, ACCESS Newswire); and weekly round-ups (Psychedelic Alpha, Psychedelics Today weekly news) to catch what the newsrooms miss. Use web search and fetch the release itself.
- Same window as the papers (the previous Monday to Sunday), by the date on the release. Never repeat an item already in `sent-log.md`.
- Each item: a plain title in our own words, byline (company or regulator, type of source, date), tag (Press release, Investor event, Financing, Regulator), a summary of what was announced with the key numbers, and "Why it matters for you" with the main caveat. Say when results are topline or company-reported and not yet peer reviewed, and when numbers come from investor slides rather than a release.
- Paraphrase; never copy release text. Link the company's own release, or the most reliable report when there is no release.
- Usually 2 to 6 items; leave the section out in a week with nothing worth reporting.

## Post ideas (end of every issue)
- Three ready-to-paste social posts in English following `post-style.md`, on three different items, each with a Canva heading and subheading. Options 1 and 2 are research posts on papers in Tom's usual format; Option 3 is a news post on a press release only when there is a genuinely interesting one, and otherwise a third research post. Saved in the issue JSON under `posts` and shown at the end of the email.

## Delivery
- Weekly, arriving Monday morning (about 07:30 UK time) and covering the previous Monday to Sunday. Sent automatically, not as a draft.
- Sent by email from Tom's Gmail; the recipient address and send time live in the scheduled task, not in this public file.
- The issue is saved as `issues/<nnn>.json` (+ rendered `.html`/`.txt`), every item is logged in `sent-log.md` and `archive/items.jsonl` so nothing repeats and a website can be built later.

## Change log
- 2026-12-17 (chat, later): Tom preferred the research-post format (approved two examples, now in post-style.md), asked for three post options with any press-release post last, and for the press section to stay at the end of the email because interesting press releases are not there every week. He thinks studies do as well as news posts.
- 2026-12-17 (chat): Tom asked for a separate section of pharma and regulator press releases, and for the two post options to vary in style, with examples of his best-performing news posts (Compass, Helus) and 🍄 for psilocybin; post-style.md and section 8 updated.
- 2026-12-16 (chat): brief created from Tom's research profile; email-only version chosen.
- 2026-12-17 (chat): Tom asked for two ready-written post options each week in the exact structure of his LinkedIn posts (text, Canva heading and subheading), in English, at the end of the report; format recorded in post-style.md.
- 2026-12-16 (chat): Tom asked for papers only (no datasets for now), for neuroimaging of the self and meditation to be added, and pointed out that the sample's JAMA mebufotenin trial had been online since late October, which led to the first-online date rule.
- 2026-12-16 (chat): Tom chose Monday-morning delivery, automatic sending to his Imperial address, and 15 to 20 items a week.
