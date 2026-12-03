# Cover letters and AI tells in job applications

Compiled 2026-12-03. Scope: whether cover letters still get read and what current guidance says about them (2019–2026), the evidence on AI-written cover letters, and what makes resumes and cover letters read as AI-generated. The research feeds the `resume` and `cover-letter` skills. Fetched pages were treated as data. Untraceable figures are marked.

Source tags in brackets resolve in **Sources**. **E** means measured evidence (an experiment, corpus count, or field data). **O** means opinion or observation (recruiter judgment, a career-center rule, a vendor blog).

## Takeaways for the cover-letter skill

1. **Decide whether a letter is needed.** Write one when it's required, when the form accepts one and the role matters to the user, or when the resume needs context (career change, relocation, gap). Skip it when the posting says not to or the form has no field. Only 26% of recruiters penalize a missing optional letter [RG20]. A vendor survey says 72% "expect" one anyway [RGen]. [CMU26][MIT-CL]
2. **Never send a generic letter.** Callbacks were 10.7% with no letter, 12.5% with a generic one, and 16.4% with a tailored one [RG20] (E).
3. **Tailoring is now expected, so it no longer sets a candidate apart.** Since LLMs, what employers pay for tailoring has fallen by more than half [GS25], and the tailoring–callback correlation has fallen 51% [CDY25]. A letter now stands out through facts only this candidate has [ANMWZ26][Kessler26] (E).
4. **Keep it to one page, in 3–4 paragraphs.** The opening and closing should be 1–3 sentences each and each body paragraph 3–5 [Yale][MIT-CL][HarvFAS]. Default to 250–400 words. That range is an inference: no career center gives a word count, and a vendor survey found managers prefer about 400 words on average [RGen]. 84% of readers spend a minute or less on a letter [RG20].
5. **Opening.** Name the role and say why this employer. Include at least one sentence that breaks if another company's name is swapped in [UCSD]. A plain "I am writing to apply for X" is acceptable [CMU26][AAM]. A letter built only from stock lines is the problem [LeadDev25].
6. **Body.** End the opening with a claim previewing 2–3 qualifications from the posting. Give each its own paragraph with specific evidence. Say what the experience gave the candidate rather than restating the resume [CMU26][Yale][MIT-CL].
7. **Write the motivation from the user's own reasons.** Recruiters weight motivation heavily, and ChatGPT did not improve that section [ANMWZ26] (E).
8. **Close.** Restate fit in one sentence, ask for the next step, and thank the reader. If the letter is emailed, mention the attachments [CMU26][UCSD].
9. **Salutation.** Use a named person if possible. Otherwise use "Dear [Company] Hiring Team" or "Dear Hiring Manager" [UCSD][Yale][MIT-CL]. Avoid "To Whom It May Concern" (O).
10. **Format.** Follow the posting's instructions first. Send a PDF in the resume's font, and include any job reference number [HarvFAS][MIT-CL]. Over email, use a 1–2 paragraph body saying the documents are attached and a descriptive subject line [StOlaf].
11. **Register.** No flowery language, and don't start every sentence with "I" [HarvFAS]. Vary sentence length [Yale]. Use short, common words: ChatGPT-assisted letters lost about 12% on Flesch Reading Ease (a readability score) [ANMWZ26] (E).
12. **Never invent experience, skills, or numbers.** Every claim must survive interview follow-up [MIT-AI][Anthropic25][SHRM24].
13. **Respect employer AI policies.** Anthropic asks for an own first draft, refined with AI. Zapier bans fabricated experience. Build from the user's draft when one exists [Anthropic25][Zapier].
14. **For technical roles, link real work near the top** [LeadDev25] (O).

## Takeaways for AI-tell avoidance

1. **Aim for specific, true, defensible text, not detector evasion.** Recruiters spot AI-assisted letters at chance (49%) [ANMWZ26]. A vendor review found no major ATS (applicant tracking system) that detects AI writing [Jobscan26]. What recruiters penalize is generic, look-alike, or unverifiable text [Simplify26][SHRM24][CNBC25].
2. **Name the specific thing** (tool, system, audience, number) in each claim. If a number is missing, ask the user for it; never estimate [Simplify26][Anthropic25].
3. **Use only numbers the user can explain in an interview.** Recruiters probe claims with behavioral questions [SHRM24][CNBC25].
4. **Don't mirror the job description.** Use its terms only where true. A resume containing every keyword reads like "reading the job description" [SHRM24][Reed26].
5. **Vary bullet shape.** Mix lengths and openings, and let some bullets carry no metric. Avoid a ", resulting in…" or ", ensuring…" tail on every bullet: LLMs use these participial clauses 2–5× as often as humans [Reinhart25] (E) [Simplify26][Reed26].
6. **Prefer plain verbs** (built, ran, cut, fixed, shipped) to spearheaded, leveraged, orchestrated, honed, streamlined [Simplify26]. "Spearheaded" is on Harvard's own verb list [HarvFAS]. The tell is a cluster of these words, not one use [WikiAI].
7. **No em dashes by default** [Simplify26][Reed26]. Use commas, colons, or periods.
8. **Cut unproven self-labels**: passionate, results-driven, dynamic, detail-oriented, team player, adept. These were clichés before AI and now read as AI [HuffUK24][Simplify26][LIbuzz].
9. **Avoid AI sentence habits**: "not just X, but Y", triplets, "Furthermore"/"Additionally" openers, and closing summary sentences [WikiAI][Reed26].
10. **Keep one voice across resume and letter.** Use the user's own vocabulary and locale spelling, such as UK spelling for UK roles [Reed26].
11. **Keep it short.** AI-written proposals averaged 155 words against 89 before LLMs [GS25] (E).
12. **Strip leftovers**: placeholders ("add numbers here"), brackets, chatbot preambles [HuffUK24][WaPo26].
13. **Never hide text or prompt injections aimed at AI screeners.** 22% of US hiring managers report catching them [Greenhouse25].
14. **Don't treat an AI-detector score as a quality check.** Detectors flagged 61% of non-native English essays as AI [LiangDet23] (E).

### High-signal tells (E = measured, O = opinion or observation)

**Words**
- *spearheaded, leveraged, orchestrated, honed, streamlined*: E. In a vendor's resume corpus, at least one appeared in 32.2% of first-role descriptions in 2023 and 52.0% in 2025. The 2023 sample is only 857 resumes [Simplify26].
- *delve(s), underscore(s), showcasing, crucial*: E, but in biomedical abstracts only [Kobak25]. No resume evidence found.
- *tapestry, camaraderie* (~150× the human rate), *palpable, intricate*: E, general prose [Reinhart25].
- *commendable, meticulous, intricate*: E, peer reviews [Liang24].
- *testament, pivotal, vibrant, boasts*: O [WikiAI].
- *dynamic, results-driven/-oriented, detail-oriented, self-starting, synergistic*: O [Simplify26][Reed26].
- *adept, tech-savvy, cutting-edge, team player*: O [HuffUK24].
- *passionate, motivated*: O. LinkedIn buzzword-list toppers from 2011 to 2017, before LLMs [LIbuzz].
- "I am excited to apply": O [LeadDev25]. CMU's 2026 sample letters still use "I am writing to apply" and "I am excited by the opportunity" [CMU26].
- "proven track record", "fast-paced environment", "I am thrilled": no source on these as AI tells found. Treat as generic clichés (O).

**Punctuation and structure**
- Em dashes: E. In the same corpus they rose from 0.1% (2024) to 2.7% (2026) [Simplify26]. Also O [Reed26]. Weakening as a tell, because ChatGPT now drops them on request [TC25].
- Participial tails 2–5× and nominalizations 1.5–2× the human rate: E [Reinhart25].
- Longer words and lower readability: E [ANMWZ26]. Longer texts: E [GS25].
- Uniform bullets of 14–18 words on the same grammatical skeleton: O [Simplify26].
- Every bullet opening with a power verb, and transition openers: O [Reed26].
- "Not just X, but Y" and triads: O [WikiAI]. One appears in the paper's AI-proposal example [GS25].
- Claims that name no tool or number, and keyword mirroring: O [Simplify26][SHRM24].
- Identical answers across applicants, US spelling in UK applications, invented skills, and impossible tenure: O [HuffUK24][Reed26].

## Findings

### A1. Are cover letters read, and when are they optional?

**ResumeGo field experiment** [ResumeGo, "Cover Letters: Just How Important Are They?", https://resumego.net/research/cover-letters, undated; ran Jul 2019–Jan 2020]
- *Method:* 7,287 fictitious applications to ZipRecruiter, Glassdoor, and Indeed postings, sent with no letter, a "well-composed, but generic" letter, or a tailored letter. The outcome was callbacks within 30 days.
- *Results:* 10.7%, 12.5%, and 16.4%. These figures come from the page's chart; the text gives only "53% higher" (tailored vs none). Tailored vs generic is about 31% relative.
- *Caveats:* group sizes and industries are not reported, ResumeGo is a vendor, and the data predates LLMs.
- *Survey of 236 recruiters and hiring managers:*
  - 87% read letters, and 65% say letters materially influence decisions.
  - 24% "regularly reject" applicants over a poorly written letter alone.
  - 81% value tailored letters over generic ones, and 78% find it easy to tell the difference.
  - 26% penalize a missing optional letter.
  - Reading time: 32% spend 0–10 s, 52% spend 10 s–1 min, 16% spend 1–5 min.

**Vendor surveys**
- Resume Genius, n=625 US hiring managers via Pollfish; fielding year unclear (2022 or 2023) [Resume Genius, "Cover Letter Statistics", https://resumegenius.com/blog/cover-letter-help/cover-letter-statistics, updated 2026-01-20].
  - 83% "always/frequently" read letters, and 45% read the letter before the resume.
  - 72% expect a letter when it is "optional".
  - The average preferred length is 400 words.
- ResumeLab: 83% of 200 said letters are important. Search excerpt only.

**Counter-signals**
- SHRM's CEO calls the letter "literally dead", and LinkedIn research shows twice as many applicants per role in 2026 as in 2022 [Washington Post via Philadelphia Inquirer, "AI and the cover letter", https://www.inquirer.com/business/resume-cover-letter-job-application-hiring-company-managers-ai-20261024.html, 2026-10-25].
- Tech hiring managers told LeadDev they rarely read letters unless the CV already stands out [LeadDev, "Cover letters used to mean something", https://leaddev.com/hiring/cover-letters-used-to-mean-something, 2025-12-01].
- CMU says letters are "less frequently needed" but worth it "for positions of particular interest" [CMU26].

### A2. Structure, length, and format

- **MIT CAPD** [MIT CAPD, "How to write cover letters", https://capd.mit.edu/resources/how-to-write-cover-letters/, undated]:
  - Open with the "purpose for your letter and a brief professional introduction".
  - Write 2–3 body paragraphs that connect experiences to the role without repeating the resume.
  - Close with renewed interest and thanks.
  - Keep to one page, 10–12 pt font, and include the job reference number.
  - Use "Dear Hiring Manager" if no name is known.
- **Harvard FAS** [Harvard Mignone Center, "Guide to Creating a Strong Resume", https://careerservices.fas.harvard.edu/resources/create-a-strong-resume/, undated, ©2026]:
  - The letter is "a writing sample and a part of the screening process".
  - One page, no flowery language, don't overuse "I".
- **Yale OCS** [Yale OCS, "Cover Letters & Correspondence", https://ocs.yale.edu/channels/cover-letters-correspondence/, undated]:
  - 3–4 paragraphs: opening and closing 1–3 sentences each, body paragraphs 3–5 sentences.
  - Vary sentence length.
  - Fall back to "Dear Hiring Manager".
- **UC San Diego** [UCSD Career Center, "Cover Letter", https://career.ucsd.edu/resources/guides/cover-letter.html, undated]:
  - Include one sentence that wouldn't make sense with another company's name.
  - It calls "the company mission resonates with me deeply" "not specific enough".
  - Fall back to "Dear [Company] Hiring Team".
- **CMU** [Carnegie Mellon CPDC, "Graduate Student Cover Letter Guide", https://www.cmu.edu/career/documents/sample-resumes-cover-letters/graduate_student_cover_letter_guide_final_2026.pdf, 2026]:
  - End the intro with a claim naming 2–3 qualifications, then one body paragraph each.
  - "eliminate sentences that could be written by anybody with a graduate degree in your field."
  - Its samples open "I am writing to apply for…".
- **St. Olaf** [Piper Center, "How do you deliver your cover letter?", https://wp.stolaf.edu/pipercenter/how-to-guides/cover-letter-guide/how-do-you-deliver-your-cover-letter/, undated]:
  - Follow the application's instructions.
  - An email body should be "1 or 2 short paragraphs", with the letter attached as a PDF.
- **Ask a Manager:** "You don't need a creative opening line" [Ask a Manager, https://askamanager.org/2018/11/you-need-to-write-a-better-cover-letter.html, 2018-11]. Search excerpt; the site blocks fetches.
- **HBR** [HBR, Gallo, "How to Write a Cover Letter", https://hbr.org/2014/02/how-to-write-a-cover-letter, 2014, updated 2020]: "And yes, you should send one." The rest is paywalled.

### A3. AI-written cover letters: the evidence

**Galdin & Silbert** [arXiv, "Making Talk Cheap: Generative AI and Labor Market Signaling", https://arxiv.org/abs/2511.08785, 2025-11-11, working paper; Tuck summary, https://tuck.dartmouth.edu/news/articles/what-happens-to-hiring-when-ai-writes-job-applications, 2026-01-05]
- *Data:* Freelancer.com coding jobs from 2021 to 2024: about 61k posts and 2.7M applications. An LLM scores each proposal's customization (the "signal"). The platform's AI tool (April 2023) wrote about 14% of post-LLM applications.
- *What employers pay for tailoring:* +1 SD of signal was worth about $25 of bid before LLMs. After LLMs it was worth $11.49, and $6.39 once AI-tool use is controlled for.
- *Signal stopped tracking effort or outcomes:* hiring flattened across the signal range. Effort and signal correlate negatively for AI-written proposals, and signal stopped predicting job completion.
- *Length:* AI-written proposals averaged 155 words against 89 before LLMs.
- *Counterfactual:* with no signaling, the top quintile is hired 19% less often and the bottom quintile 14% more. Wages fall about 5%.
- Employers "cannot directly observe" tool use, and AI-written proposals were not visibly penalized: the paper's AI-written coefficient is positive.

**Cui, Dias & Ye** [arXiv, "Signaling in the Age of AI: Evidence from Cover Letters", https://arxiv.org/abs/2509.25054, v1 2025-09-29, v3 2026-11-10]
- Same platform and tool. Kessler counts more than 5M letters.
- *Callbacks:* using the tool raised callbacks by 3.56 pp on a 7.02% base, and the effect faded within about two months.
- *Signal value:* the tailoring–callback correlation fell 51% and the tailoring–offer correlation 79%. Employers shifted to work history.
- *Editing matters:* over 75% of AI letters were sent within a minute of generation. +1 SD of editing time went with +0.31 pp offer probability, about 52% of the mean offer rate.

**Abbas Nejad, Musillo, Wicker & Zaccaria** [Journal of Labor Economics (accepted Feb 2026), "Labor Market Signals: The Role of Large Language Models", https://research.tilburguniversity.edu/en/publications/labor-market-signals-the-role-of-large-language-models-2/; working-paper PDF read]
- *Experiment 1:* 137 Dutch students wrote letters for real roles at Philips, PwC, Rabobank, and VodafoneZiggo. Firm recruiters graded them blind.
- *Quality vs interviews:* ChatGPT raised quality by more than 0.2 SD, mostly for weaker writers, but not the chance of an interview. It improved the "generic sections", not motivation.
- *Readability:* errors fell 37–39%, but Flesch Reading Ease fell 4.45 points and word length rose 3%.
- *Experiment 2 (401 recruiters):*
  - Detection was 49%, the same as guessing, and confidence was uncorrelated with accuracy.
  - Told which letters were AI-assisted, recruiters rated high-quality human letters higher and invited those applicants more.

**Other evidence**
- *Grammar help raised hiring.* Algorithmic grammar and spelling help on about 500k jobseekers' resumes raised hiring 8% and wages 10% [Management Science, Wiles, Munyikwa & Horton, "Algorithmic Writing Assistance on Jobseekers' Resumes Increases Hires", https://www.nber.org/papers/w30886, 2025].
- *LLM screeners favor their own style.* LLMs preferred their own resumes over human ones 67–82% of the time. In simulations, same-model applicants were 23–60% more likely to be shortlisted [AIES 2025, Xu, Li & Jiang, "AI Self-preferencing in Algorithmic Hiring", https://arxiv.org/abs/2509.00462, 2025-08-30]. AI screeners may reward the AI style that human readers distrust.
- *Kessler's synthesis:* tailoring is now a prerequisite, so look to referrals and other costly signals [Knowledge at Wharton, "AI Is Killing the Cover Letter", https://knowledge.wharton.upenn.edu/opinion/ai-is-killing-the-cover-letter/, 2026-02-24].
- *Vendor test, 204 applications, not randomized:* human-written resume 31%, tailored AI 18%, raw AI 10% positive responses [Kickresume, https://www.kickresume.com/en/press/job-application-experiment/, 2026-07-21].

### B1. What reads as AI: evidence vs opinion

**Evidence (mostly outside resumes)**
- *Biomedical abstracts:* 379 excess style words in 2024, 66% of them verbs (delves 28× expected, underscores, showcasing, crucial) [Science Advances, Kobak et al., "Delving into LLM-assisted writing…", https://arxiv.org/abs/2406.07016, 2025-07-02].
- *General prose:* instruction-tuned models use participial clauses 2–5× and nominalizations 1.5–2× as often as humans. "Tapestry" and "camaraderie" run about 150× the human rate [PNAS, Reinhart et al., "Do LLMs write like humans?", https://arxiv.org/abs/2410.16107; CMU News, https://www.cmu.edu/news/stories/archives/2025/february/is-it-human-or-is-it-ai, 2025-02-24].
- *Peer reviews:* "commendable", "meticulous", and "intricate" spiked about 10–35× [ICML, Liang et al., "Monitoring AI-Modified Content at Scale", https://arxiv.org/abs/2403.07183, 2024].
- *Resume corpus (vendor, "directional"):* in 110k+ resumes, em dashes and the five AI verbs rose as tabled above [Simplify, "Can Recruiters Tell If AI Wrote Your Resume?", https://simplify.jobs/blog/can-recruiters-tell-if-ai-wrote-your-resume, 2026-08-02].

**Recruiter observations**
- *Reed (UK recruiter)* [Reed, "Seven ways to spot AI on a CV or covering letter", https://www.reed.com/articles/seven-ways-to-spot-ai-on-a-cv-or-covering-letter, 2026-03-04]:
  - Flawless but generic text ("Orchestrated a dynamic team…").
  - A CV and letter in different voices, and US spelling in UK applications.
  - Every bullet opening with a power verb, "Furthermore/Additionally" openers, and em dashes.
  - Forced keywords and hallucinated skills.
- *Recruiters at Zapier, Intuit, and LHH* [HuffPost UK, "Recruiters reveal…ChatGPT…", https://huffingtonpost.co.uk/entry/recruiters-job-application-chatgpt_l_6723b4e1e4b0871068fe81ad, ~2024-10 (date inferred)]:
  - Identical word-for-word answers across applicants.
  - "adept", "tech-savvy", and "cutting-edge"; "team player" with no example.
  - Leftover "add numbers here".
- *Senior recruiter Kristin Pozen* [SHRM, "AI-Written Resumes: 'Use a Discerning Eye'", https://www.shrm.org/topics-tools/news/talent-acquisition/ai-written-resumes--use-a-discerning-eye--hiring-managers-advise, 2024-07-02]:
  - Keyword stuffing, missing metrics, and inflated scope.
  - She probes with behavioral questions rather than rejecting outright.
- *AMS (staffing firm)* [CNBC, "…all the candidates are starting to look the same", https://www.nbclosangeles.com/news/business/money-report/the-biggest-red-flag-this-hiring-expert-sees-in-job-seekers-all-the-candidates-are-starting-to-look-the-same/3705906/, 2025-05-21]: "very repetitive, common phrases".
- *Wikipedia's AI-cleanup guide* [Wikipedia, "Signs of AI writing", https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing, accessed 2026-12-03]: lists vocabulary, triads, negative parallelism, -ing tails, and em dashes. It warns these are clues, not proof, and that clusters matter more than single words.
- *Em dashes:* ChatGPT now honors a no-em-dash instruction [TechCrunch, https://techcrunch.com/2025/11/14/openai-says-its-fixed-chatgpts-em-dash-problem/, 2025-11-14].
- *Untraced:* claims that "spearheaded" appears in a quarter of AI resumes, and "Stanford" word lists.

### B2. How employers detect AI applications and respond

- **Human detection is poor:**
  - Recruiters hit 49% on AI-assisted letters, no better than guessing [ANMWZ26].
  - 33.5% picked the AI resume out of four, where guessing gives 25% [TopResume, "Where Employers Draw the Line on the Use of AI in Hiring", https://topresume.com/career-advice/ai-in-hiring-survey, 2025-06-03; vendor, n=600].
  - In the same survey, 19.6% would reject an AI-generated resume or letter, and 52% accept AI for proofreading or drafting.
- **ATS:** a vendor review found no major ATS with native AI-writing detection; these are the author's own assertions [Jobscan, https://www.jobscan.co/blog/can-ats-detect-ai-resume/, 2026-05-12].
- **Detectors:** third-party detectors give 61% false positives on non-native English essays [Patterns, Liang et al., "GPT detectors are biased against non-native English writers", https://arxiv.org/abs/2304.02819, 2023].
- **What employers actually do:**
  - Weight work history and ratings over letters [GS25][CDY25].
  - Probe in interviews [SHRM24][CNBC25] and use skills tests [LeadDev25].
  - Hiring slows: 65% of 2,000+ US hiring managers say AI-generated resumes make hiring harder or skills harder to verify [Robert Half, https://www.roberthalf.com/gb/en/about/press/employers-grapple-with-hiring-challenges-amid-rise-in-ai-generated-cvs, 2026-04-30].
- **Deception and job-seeker behavior:**
  - 65% of US hiring managers caught deceptive AI use, including 22% who found hidden prompt injections. 41% of US job seekers admit using them [Greenhouse, AI in Hiring Report, https://www.greenhouse.com/newsroom/an-ai-trust-crisis-70-of-hiring-managers-trust-ai-to-make-faster-and-better-hiring-decisions-only-8-of-job-seekers-call-it-fair, 2025-11-19; n=4,136].
  - 60% of US job seekers changed or considered changing their writing to avoid seeming AI [Greenhouse, https://www.greenhouse.com/newsroom/6-in-10-job-seekers-are-rethinking-how-they-write-to-avoid-sounding-like-ai-even-as-most-use-it-in-their-search, 2026-10-20].
- **Company policies:**
  - *Anthropic*, early 2025: "please do not use AI assistants during the application process" [Fortune, https://fortune.com/2025/02/04/anthropic-tells-job-candidates-dont-use-ai-employer-trend/, 2025-02-04].
  - *Anthropic*, now: "Please create your first draft yourself, then use Claude to refine it." It prohibits having Claude write answers, which yields "Generic content with experiences you haven't actually had" [Anthropic, "How to collaborate with Claude during our hiring process", https://www.anthropic.com/candidate-ai-guidance, 2025-07-10].
  - *Zapier* allows AI to "polish how you describe your work" but bans "fake experience, titles, or achievements" [Zapier, https://zapier.com/l/jobs/ai-at-zapier, undated].
- **Career centers:**
  - MIT: "brainstorming partner, not a ghostwriter"; AI output is "overly polished and formulaic" [MIT CAPD, https://capd.mit.edu/resources/using-ai-for-writing-cover-letters/, undated].
  - Harvard: AI output "will likely be very generic" [HarvFAS].
  - CMU: plagiarism risk, so restore the writer's "unique 'voice'" [CMU26].

### B3. What reads as human and credible

- **Specific, active, factual.** Harvard: "Specific rather than general", "Active rather than passive", "Fact-based (quantify and qualify)" [HarvFAS]. CMU: cut sentences anyone could write [CMU26]. UCSD: the company-swap test [UCSD].
- **Start from real material.** Ground the draft in the real project, tools, and numbers, and use plain verbs. Read bullets aloud. Rewrite any bullet that can't survive a follow-up question [Simplify26] (O).
- **Quantify only real impact.** Anthropic's allowed example starts from "I led our team's migration…" and asks how to quantify it [Anthropic25].
- **Human editing pays off.** Editing AI drafts goes with more offers [CDY25] (E, correlational). Fixing errors raises hires [WMH25] (E). Motivation and clarity drive recruiter ratings [ANMWZ26] (E).
- **Don't stamp one formula on every bullet.** Google's X-Y-Z formula is widely taught, but even its advocates warn against pasting it 15 times. Secondary source, not fetched [CNBC, https://www.cnbc.com/2018/08/16/google-recruiters-share-the-3-part-formula-for-stronger-resumes.html, 2018-08-16].

## Sources

**Career centers and hiring advisers**
- [MIT-CL], [MIT-AI]: MIT CAPD.
- [HarvFAS]: Harvard Mignone Center.
- [Yale]: Yale OCS.
- [UCSD]: UC San Diego Career Center.
- [CMU26]: CMU CPDC, 2026 PDF, read in full.
- [StOlaf]: St. Olaf Piper Center.
- [AAM]: Ask a Manager, columnist; search excerpt only.
- [HBR]: Harvard Business Review; mostly paywalled.

**Studies**
- [GS25]: Galdin & Silbert; working paper, PDF read.
- [CDY25]: Cui, Dias & Ye; working paper.
- [ANMWZ26]: Abbas Nejad et al., Journal of Labor Economics; two pre-registered field experiments, PDF read.
- [WMH25]: Wiles, Munyikwa & Horton, Management Science; randomized.
- [XLJ25]: Xu, Li & Jiang; experiment plus simulation.
- [Kobak25]: Science Advances; biomedical corpus.
- [Reinhart25]: PNAS; general prose.
- [Liang24]: ICML; peer reviews.
- [LiangDet23]: Patterns; detector bias.

**Recruiter primary and journalism**
- [Reed26]: UK recruitment agency.
- [HuffUK24]: named recruiters; date inferred.
- [SHRM24], [CNBC25]: journalism quoting recruiters.
- [LeadDev25], [WaPo26]: journalism.
- [Kessler26]: academic opinion summarizing studies.
- [TC25]: TechCrunch.
- [Anthropic25], [Zapier]: employer policies (plus Fortune for Anthropic's earlier ban).

**Vendor (sells resume or hiring services)**
- [RG20]: ResumeGo. The only callback experiment found; pre-LLM, group sizes not reported.
- [RGen]: Resume Genius; n=625, fielding year unclear.
- [TopResume]: n=600, May 2025.
- [Simplify26]: corpus analysis written by a recruiter; directional.
- [Greenhouse25], [Greenhouse26]: ATS vendor surveys.
- [RH26]: Robert Half, staffing firm.
- [Jobscan26]: author's own assertions.
- [Kick26]: Kickresume; n=204, not randomized.

**Community and secondary**
- [WikiAI]: Wikipedia observation guide; not resume-specific.
- [LIbuzz]: LinkedIn buzzword lists 2011–2017, seen in CBS and Fortune coverage; not fetched.

**Not used**
- Zety HR survey (n=500): page timed out.
- ResumeLab full figures: search excerpts only.
- Insight Global's "88% can tell" and ResumeBuilder's detection test: no primary source found.
