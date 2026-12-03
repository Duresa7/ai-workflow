# What the evidence says

For answering the user's questions about applicant tracking systems (ATSs), their odds, and scores, and for explaining why a rule exists. Evidence ranks: randomized or field experiment, then platform data, then survey, then vendor claim. Compiled December 2026.

## What an ATS does

- It parses the file into fields, stores it, and lets recruiters search with keywords and Boolean queries. A file that fails to parse is attached without its fields filled in, not rejected (Greenhouse and Workday documentation).
- The documented automatic rejections act on application-form answers: work authorization, location, licenses, years of experience (Greenhouse, Ashby, Workday, Lever documentation).
- AI rankers sort, and their vendors say a person decides. Workday HiredScore grades candidates A–D on basic and preferred qualifications; since August 2026 an LLM checks each qualification against the parsed resume. Greenhouse Talent Matching scores against employer-weighted skills, titles, years, and industry and "does not auto-reject or auto-advance".
- Matching is partly literal (recruiters' Boolean searches) and partly semantic (Greenhouse embeddings, Textkernel's synonym lists). Stating each real qualification once in the posting's words covers both; Greenhouse says more matched terms don't raise its score.
- Parser vendors report more text-conversion errors from PDFs than DOCX (Textkernel, RChilli), and degraded extraction from columns, tables, text boxes, and contact details in headers. Every major ATS accepts text-based PDFs.
- Parsing strips formatting, so hidden white text and prompt injections reach recruiters as plain text. Greenhouse found hidden prompts in about 1% of resumes in early 2025, and recruiters describe rejecting those candidates.

## Myths

| Claim | What the record shows |
|---|---|
| "75% of resumes are rejected by ATS" | Traced to Preptel, a resume-optimization seller, around 2012. No data or method was ever published. |
| "ATSs can't read PDFs" | Text-based PDFs are accepted everywhere checked. Scanned PDFs need OCR. |
| "You need an 80% match score" | Third-party scanners use invented weights, and their own targets disagree (Jobscan 75–80, Teal 80, Resume Worded 85, Rezi 90). Real scores use each employer's private criteria. |
| "Recruiters spend 6 seconds on a resume" | A vendor eye-tracking study of 30 recruiters (TheLadders 2012), never independently replicated. The usable part: key facts belong where the eye lands first. |
| "Two-page resumes get 2.3x more interviews" | A vendor's simulated preference test (ResumeGo 2018). Platform data shows little difference by page count. |
| "Tailoring gets 6–10x more interviews" | Vendor association data. Better platform data shows about 1.6–1.85x, unadjusted, and the gap narrows when the same person is compared with themselves (Huntr 2026). |
| "Hiring managers can always spot AI writing" | Recruiters identified AI-assisted letters at chance, 49% (Abbas Nejad et al. 2026). |

## What moves outcomes

- **Errors.** In a randomized trial with about 481,000 jobseekers, a spelling and grammar tool (not an LLM) raised hires 8%, and employers rated those hires no worse (Wiles, Munyikwa & Horton, *Management Science* 2025). Two typos cut interview odds by 7.3 percentage points in a recruiter experiment (Sterkens et al., *PLOS ONE* 2023).
- **Relevant experience.** A randomly assigned internship raised interview rates 14% (Nunley et al., *Labour Economics* 2016).
- **Gaps.** Callbacks fall about 45% between 1 and 8 months of unemployment, then level off (Kroft, Lange & Notowidigdo, *QJE* 2013). A gap explained in the cover letter did no better than an unexplained one in a UK field audit (Kristal et al., *Nature Human Behaviour* 2023). True activity in the gap is what helps.
- **Channel.** About 40% of referred applicants reach an interview against 3–5% of cold applicants (Ashby ATS data, 2025). At one large firm, referrals were 6% of applicants and 29% of hires (Brown, Setren & Topa 2016). Greenhouse says applications are reviewed in the order received.
- **Skills lists.** Listing AI skills alone didn't raise callbacks (Firpo, Niemann & Danilov 2025). Skills need bullets that show them used.
- **Base rates.** About 300 applications per hire; 3.6–4.7% of applications reach an interview; 7–10% of interviewed candidates get an offer (Ashby data for Q1 2026, mostly US tech companies).

## AI-written applications

- After an LLM writing tool reached Freelancer.com, employers stopped paying a premium for tailored proposals (Galdin & Silbert 2025) and the link between tailoring and callbacks fell 51%. Time spent editing the AI draft tracked with offers (Cui, Dias & Ye 2025–26).
- ChatGPT raised cover-letter quality but not interview invitations. It improved the generic parts, not the motivation that recruiters weigh (Abbas Nejad et al., *Journal of Labor Economics* 2026).
- LLM screeners favor text written by the same model (Xu, Li & Jiang 2025), and embedding-based retrieval showed name bias in audits (Wilson & Caliskan 2024). People still make the decisions, so the writing is for them.
- 49% of US hiring managers call heavily AI-generated materials a red flag (Resume Genius survey, n=1,500, 2026).

## Why no score or percentile

No public dataset links resume text to hiring outcomes with controls, so a "top X%" claim or a match score has nothing behind it. Outcomes depend on the person, the job, the channel, and the market. What can be said honestly: this resume passes N of M checks, each grounded in the findings above.
