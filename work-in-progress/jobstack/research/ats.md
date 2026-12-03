# ATS and AI screeners: what they actually do

Compiled 2026-12-03. Scope: what applicant tracking systems (ATS), their resume parsers, and 2024–2026 AI screeners do with a resume, separated from resume-industry myth. US-centric, with brief EU notes. All pages were accessed on 2026-12-03. "(summary)" means a source was read only through a search-result summary. Two bias labels appear throughout: **[seller]** means the publisher sells resume-optimization or job-search products, and **[vendor]** means it sells the ATS or screener it describes.

## Takeaways for the skill

Strength tags: vendor docs, independent study, recruiter testimony, vendor survey, inference, myth.

1. **Don't promise to "beat the ATS."** Documented auto-reject (Greenhouse, Ashby, Workday, Lever) acts on application-form answers, not resume formatting. Those answers cover things like work authorization, location, licenses, and years of experience. Tell users to answer them accurately. (§2; vendor docs, strong; recruiter testimony agrees.)
2. **State every basic qualification explicitly.** HiredScore's A/B versus C/D split turns on basic qualifications. Greenhouse matches employer-weighted skills, titles, years, and industry. When tailoring, map each requirement to a resume line and report any the candidate can't truthfully claim. (§4; vendor docs, strong.)
3. **Never add hidden text, white keywords, or prompt injections.** Flag any found in check mode. (§6; journalism + vendor data + recruiter testimony, strong.)
4. **Ship a plain single-column DOCX for portals and a text-based PDF for humans.** Follow the posting if it names a format. Every ATS checked accepts both. But Textkernel says most parse failures come from converting files to text, often from corrupt PDFs, and RChilli says PDFs carry more risk of errors. (§5; parser-vendor docs, medium-strong.)
5. **No scanned or image-only PDFs. Keep the file at 2.5 MB or less.** (§5; vendor docs, strong.)
6. **Use a single-column body.** Two columns aren't rejected, but their text interleaves when extracted. (§5; parser-vendor research, medium.)
7. **Put contact details in the body.** Never put them only in a Word header or footer, or in a text box. (§5; RChilli, Daxtra, Sovren; medium-strong.)
8. **No layout tables,** especially date/title/company grids. (§5; vendors disagree on severity; medium.)
9. **No information carried only by images, icons, skill bars, charts, or logos.** (§5; Workday, Greenhouse, RChilli; strong.)
10. **Standard section headings, each on its own line.** No combined headings ("Education/Skills") and no creative ones. (§5, §7; RChilli + open-source parsers, medium.)
11. **Same order for every job:** title, employer, location, and one date range on one line ("Mon YYYY – Mon YYYY" or "Present"). No seasons, durations alone, or bare years. (§5; RChilli, medium. Greenhouse also extracts dates.)
12. **Full name first, then email, phone, and city/region.** URLs written as visible text. (§5; Daxtra, RChilli, medium. URL rule: inference.)
13. **Common fonts; no letter-spacing ("S U M M A R Y") or icon fonts.** PDF fonts must map to Unicode (LaTeX: `\pdfgentounicode=1`). (§5; Daxtra + Greenhouse + inference, medium.)
14. **Use the job description's terms for skills the candidate really has.** Write the acronym and its expansion once, e.g. "Search Engine Optimization (SEO)". Boolean search is literal, and semantic matching narrows the gap but doesn't close it. (§6; recruiter guides + vendor docs, medium.)
15. **No keyword stuffing.** More matched terms don't raise Greenhouse's score, and a person reads whatever gets through. (§6; vendor docs + recruiter testimony, medium.)
16. **Never compute or advertise an "ATS score."** Real scores are calibrated by each employer and private. Report parse-test results and requirement coverage instead. (§4, §7. Third-party scores are a myth.)
17. **Keep content specific and checkable.** 90% of US employers believe they've rejected real candidates whose applications looked AI-generated. This applies to cover letters too. (§4; vendor survey, medium-weak.)
18. **Keep titles and dates consistent with the LinkedIn profile.** LinkedIn's Hiring Assistant ranks profiles. (§4; vendor docs, weak-medium.)
19. **Suggest applying early.** Greenhouse reviews in order of arrival, and recruiters cite the first 2–3 days. (§2; vendor blog + recruiter testimony, weak-medium.)
20. **Run the §7 parse test on every file.** Report pass/warn/fail for each check, never one score. (Inference.)

## Myths

| Claim | Origin | Evidence |
|---|---|---|
| "75% of resumes are rejected by ATS before a human sees them." | Preptel, which sold the ResumeterPro optimizer, around 2012. Fortune (2014) wrote that it "probably came from" a Preptel study. | Preptel never published data or a method. Its 2012 interview cites only its own users' interview rates. Auto-reject is a rule recruiters configure (§2). In Enhancv's **[seller]** interviews, only 2 of 25 recruiters used content-based auto-reject. |
| "ATS can't read PDFs." | Old advice, including Preptel's tips. | Workday, Lever, HiredScore, Taleo, Greenhouse, Textkernel, and RChilli all accept text-based PDFs. The true part: PDFs cause more conversion errors than DOCX, and scanned PDFs need OCR. |
| "Two-column or designed resumes get auto-rejected." | Resume-builder blogs **[seller]**. | No vendor documents rejection based on format. The real risks are degraded field extraction and an "ungraded" or "needs manual review" status (§4, §5). |
| "You need an 80%+ ATS match score." | Third-party scanners **[seller]**. | Real scores use the employer's own criteria and are never shown to applicants. Scanners use invented weights; Resume Matcher's are 40% keywords, 20% skills, 15% title, 15% sections, and 10% dates. |
| "Hide keywords in white text." | Social media. | Parsers strip formatting, so recruiters see the hidden text. Many then reject the candidate (§6). |
| "Hidden Workers proved ATS reject millions." | HBS and Accenture, 2021. | It surveyed executives' opinions and measured no rejection rate. The filters it describes are ones employers configure (§3). |
| "AI decides who gets hired." | Media. | Vendors document sorting and labeling, with a human deciding. The true part: a low grade in a pile of 250+ applications may never be read, and *Mobley v. Workday* alleges disparate impact. |
| "Keywords must match exactly." | The Boolean-search era. | Half true. Boolean search is literal. Greenhouse uses embeddings, Textkernel expands synonyms, and HiredScore checks each qualification with an LLM. |
| "Fonts matter to the ATS." | Blogs. | An ATS sees text, not typefaces. The exceptions are icon fonts, PDF fonts without a Unicode map, and letter-spacing. |

## Findings

### 1. Who dominates

Jobscan **[seller]**, reading career-page URLs, found an ATS at 97.4% of the Fortune 500: Workday "over 40%", SuccessFactors 12%. Across 13,130 companies: Greenhouse 19.0%, Workday 17.5%, Lever 15.6%, iCIMS 14.4% [Jobscan, "Fortune 500 Use Applicant Tracking Systems," https://www.jobscan.co/blog/fortune-500-use-applicant-tracking-systems/, 2026-08-20]. JobHire.AI **[seller]** followed Fortune top-100 apply flows instead: Workday 38%, Oracle 13%, iCIMS 12%, SuccessFactors 11%, in-house 10% [JobHire.AI, "Workday Powers 38% of Fortune 500 Top 100," https://jobhire.ai/blog/fortune-500-use-ats, 2026-07-03]. No independent share data found.

Consolidation:
- Workday owns HiredScore and bought Paradox, a chat-based screening and scheduling tool [Workday, "Workday Completes Acquisition of Paradox," https://newsroom.workday.com/2025-10-01-Workday-Completes-Acquisition-of-Paradox, 2025-10-01].
- SAP bought SmartRecruiters [SAP, "SAP Completes SmartRecruiters Acquisition," https://news.sap.com/2025/09/sap-completes-smartrecruiters-acquisition/, 2025-09] (summary).
- Bullhorn, the main agency ATS, parses with Textkernel (which it owns) or Daxtra (Bullhorn KB, summary).

### 2. What an ATS does with a resume

**Parse and store.** Workday's docs say: "Resume parsing results can vary based on resume format and order of words. For best results, use resumes that don't have images or image-based styles" [Workday, "Concept: Resume Parsing," https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/candidates/set-up-prospects-and-candidates/hdc1552497830785.html, n.d.]. When parsing fails in Greenhouse, "the resume has only been attached," and recruiters type in the details by hand. Data is lost, but the candidate is not rejected [Greenhouse, "Unsuccessful resume parse," https://support.greenhouse.io/hc/en-us/articles/200989175, n.d.].

**Knockouts are the documented auto-reject.**
- Greenhouse "uses custom application questions to screen and reject candidates based on their responses" [Greenhouse, "Application Rules Overview," https://support.greenhouse.io/hc/en-us/articles/203105595, n.d.].
- Ashby tests form answers with Equals, Contains, or "Similar to," at submission only [Ashby, "Auto-reject applications," https://docs.ashbyhq.com/auto-reject-applications, n.d.].
- Workday's decline rules read the application, the requisition, and questionnaires, e.g. "Decline candidates who are ineligible to work in the country." Resumes are not a listed input [Workday, "Steps: Automatically Advance or Decline Candidates," https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/candidates/prospect-and-candidate-management/uwd1485375819245.html, n.d.].
- Lever's auto-archive is "often used" for failed knockout questions [Lever, "Operating the Archive," https://help.lever.co/hc/en-us/articles/20087374094365, n.d.] (summary).

**Search and review.** Greenhouse's AI suggests search terms. Applications "are reviewed by real people, one by one, in the order received" [Greenhouse **[vendor]**, "What really happens after you apply for a job?," https://my.greenhouse.com/blogs/what-really-happens-after-you-apply-for-a-job, 2025-01-08].

**Recruiters.** Enhancv **[seller]** interviewed 25 US recruiters (small sample, method undisclosed):
- 92% said their system doesn't auto-reject on formatting, keywords, or match scores.
- Most ignored or disabled fit scores.
- One said: "ATS systems don't automatically disposition people - we have to go in and do it ourselves" [IT Brief UK, "Study reveals ATS rarely auto-rejects CVs," https://itbrief.co.uk/story/study-reveals-ats-rarely-auto-rejects-cvs-debunks-75-myth, 2025-11-19].
- They open the original file when parsing fails and favor the first 2–3 days of applicants [ClearanceJobs, "Recruiters Reveal ATS Doesn't Kill Your Resume," https://news.clearancejobs.com/2026/07/29/recruiters-reveal-ats-doesnt-kill-your-resume-its-overwhelming-volume/, 2026-07-29].

### 3. The "75%" claim and Hidden Workers

In 2012 Preptel's founder, Jon Ciampi, formerly a general manager at an ATS maker, cited only Preptel's own user data [CIO, "New Job Search Service Helps Job Seekers Penetrate ATS," https://www.cio.com/article/284417/careers-staffing-new-job-search-service-helps-job-seekers-penetrate-applicant-tracking-systems.html, 2012-02-29]. Fortune later attributed the 75% figure to Preptel with a "probably" and no data [Fortune, "How to keep your resume from getting lost in cyberspace," https://fortune.com/2014/08/22/how-to-keep-your-resume-from-getting-lost-in-cyberspace/, 2014-08-22]. No primary document containing the figure was found. Treat it as untraceable marketing.

*Hidden Workers* (HBS/Accenture, 2021) surveyed 8,720 workers and 2,275 executives:
- 63% of employers used a recruitment management system (RMS). Of those, 94% (middle-skills) and 92% (high-skills) used it for the first cut or for ranking.
- Filters are "negative," e.g. ranking down anyone with a six-month employment gap [HBS Working Knowledge, "How to Tap the Talent Automated HR Platforms Miss," https://www.library.hbs.edu/working-knowledge/how-to-tap-the-talent-automated-hr-platforms-miss, 2021-11-05].
- 88% of executives agreed that qualified high-skills candidates are "vetted out" for not matching exact criteria; 94% for middle-skills [ITPro, "Automated hiring systems are rejecting qualified candidates," https://www.itpro.com/business-strategy/recruitment/360794/automated-hiring-systems-filter-out-qualified-candidates, 2021-09] (summary; the PDF was not retrieved).

The report shows filters set by employers. It measured no rejection rate and doesn't blame formatting.

### 4. AI screening, volume, and law

**Greenhouse Talent Matching** (part of Real Talent, June 2025):
- Scores candidates against an employer-weighted "calibration" of skills, titles, years, and industry.
- Sorts them as Strong, Good, Partial, Limited, or "Needs manual review."
- "Does not auto-reject or auto-advance any candidate." Candidates who opt out aren't scored [Greenhouse, "Talent Matching FAQ," https://support.greenhouse.io/hc/en-us/articles/41131886674075, updated 2026-11-30].
- Uses fine-tuned LLMs for extraction and "embedding representation of skills and job titles," and excludes names and contact details [Greenhouse, "Talent Matching - Data Processing FAQ," https://support.greenhouse.io/hc/en-us/articles/41131616864283, n.d.].
- In January 2025 Greenhouse still said it "never uses AI to rate candidates."

**Workday HiredScore:**
- Grades candidates A (all basic qualifications plus most preferred), B (all basic), C (most basic), or D (fails most basic) [Workday, "Reference: Candidate Grades," https://doc.workday.com/hiredscore/en-us/workday-hiredscore/recruiter-productivity-/reference--candidate-grades.html, n.d.].
- Since August 2026, an LLM checks "each qualification... directly" against the parsed resume, and a Fit & Gap view cites resume sections [Workday, "HiredScore release notes: 5 August," https://doc.workday.com/hiredscore/en-us/workday-hiredscore/hiredscore-release-notes/2026/august/wednesday--5th-august.html, 2026-08-05].
- "HiredScore doesn't assign a grade when it can't parse the candidate's resume." It accepts DOC, DOCX, PDF, RTF, and TXT [Workday, "FAQ: HiredScore General," https://doc.workday.com/hiredscore/en-us/workday-hiredscore/recruiter-productivity-/faq--hiredscore-general.html, n.d.].

**Others (all summary):**
- Ashby labels each criterion "meets" or "does not meet," with citations, and marks unreadable resumes "skipped."
- iCIMS ranks by skills/experience match; recruiters "always have the final say" (marketing).
- LinkedIn Hiring Assistant (global, September 2025) turns qualifications into searches and ranks profiles from LinkedIn and the ATS [LinkedIn, "AI transparency," https://business.linkedin.com/talent-solutions/ai-transparency, n.d.].
- Eightfold faces a pending FCRA class action, filed January 2026, over hidden applicant profiles [Fisher Phillips, "Job Applicants Sue AI Screening Company for FCRA Violations," https://www.fisherphillips.com/en/news-insights/job-applicants-sue-ai-screening-company-for-fcra-violations.html, 2026-01].

**Studies (summary, lab settings):** embedding models favored white-associated names 85% of the time [University of Washington, "AI tools show biases in ranking job applicants' names," https://www.washington.edu/news/2024/10/31/ai-bias-resume-screening-race-gender/, 2024-10-31]. LLM evaluators favored resumes they wrote themselves, raising simulated shortlisting by 23–60% [Xu et al., "AI Self-preferencing in Algorithmic Hiring," https://arxiv.org/abs/2509.00462, AIES 2025]. LLM screeners are not neutral readers.

**Volume and employer response:**
- Greenhouse: 222 applications per opening in Q1 2024, about 3× end-2021 [Greenhouse, "AI has doubled recruiters' workloads," https://www.greenhouse.com/blog/ai-has-doubled-recruiters-workloads, 2024-11-26].
- LinkedIn: about 11,000 applications per minute, +45% in a year, per the NYT [eWeek, "Job Seekers Flood LinkedIn With 11,000 Applications a Minute," https://www.eweek.com/news/ai-job-applications-linkedin/, 2025-06] (summary).
- Greenhouse's 2026 survey **[vendor]** (n=1,347):
  - 3 in 100 applications reach an interview.
  - 90% of US employers believe they've rejected real candidates whose applications looked fake or AI-generated.
  - 86% changed their process; 57% of those added a human interview.
  - 52% use AI interviews.
  - 28% of those who saw tricks saw hidden resume text.

  [Greenhouse, "Nine in Ten Employers Believe They've Turned Away Real Candidates," https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications, 2026-11-19]
- Employers also limit applications per candidate and verify identity (Greenhouse Real Talent includes CLEAR).

**Law (all summary):**
- **NYC Local Law 144** (since July 2023) requires an annual bias audit, a public summary, and candidate notice. The State Comptroller found enforcement "ineffective" (two complaints in two years) [NY State Comptroller, "Enforcement of Local Law 144," https://www.osc.ny.gov/state-agencies/audits/2025/12/02/enforcement-local-law-144-automated-employment-decision-tools, 2025-12-02].
- ***Mobley v. Workday*** (N.D. Cal. 3:23-cv-00770): the age-discrimination collective was conditionally certified in May 2025. In June 2026 the California-law and disability claims survived and the race claims were dismissed [Bloomberg Law, "Workday Loses Bid to Toss AI Discrimination Suit in California," https://news.bloomberglaw.com/daily-labor-report/workday-loses-bid-to-toss-ai-discrimination-suit-in-california, 2026-06]. Discovery fights followed. I found no merits ruling through November 2026.
- **EU AI Act** Annex III classes AI used "to analyse and filter job applications, and to evaluate candidates" as high-risk. The Digital Omnibus delayed those duties to 2027-12-02 [Gibson Dunn, "EU AI Act Omnibus Agreement," https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/, 2026].
- **Colorado** SB 26-189 replaced SB 24-205. From 2027-01-01, automated decisions in employment require notice, an adverse-decision explanation, and human review [Seyfarth, "Colorado Enacts Artificial Intelligence Replacement Law," https://www.seyfarth.com/news-insights/colorado-enacts-artificial-intelligence-replacement-law.html, 2026-05].
- **Illinois** HB 3773 (from 2026-01-01) bans discriminatory AI use and zip-code proxies, and requires notice [Crowell, "Illinois Requires Notice and Prohibits Discriminatory Impact in Use of AI," https://www.crowell.com/en/insights/client-alerts/artificial-intelligence-in-employment-update-illinois-requires-notice-and-prohibits-discriminatory-impact-in-use-of-ai, 2024].
- Net effect: more AI-use notices. An opt-out, where offered, routes the candidate to human review instead of rejecting them.

### 5. Parsing pitfalls

| Pitfall | Evidence | Strength |
|---|---|---|
| Scanned or image PDF | Textkernel: "Without OCR, such documents cannot be parsed." About 5% of documents need OCR, which is a paid add-on capped at 10 pages [Textkernel, "Resume Parser: Getting started," https://developer.textkernel.com/tx-platform/v9/resume-parser/overview/getting-started/, n.d.]. Greenhouse lists resumes "uploaded as an image" as a cause of failure. | Strong |
| PDF vs DOCX | Textkernel: "If you want to minimize conversion problems, don't use PDF documents... The vast majority of problems in parsing are not from processing the plain text, but from conversion to plain text." RChilli: "more chances of error in PDF" [RChilli, "Tips for Creating Awesome Electronic Resumes," https://docs.rchilli.com/resumeparser/Tips%20for%20Creating%20Awesome%20Electronic%20Resumes.pdf, 2020]. Every ATS checked still accepts PDF. | Strong (vendor) |
| Multi-column | 10–15% of CVs use columns, and naive rendering "would mix bits and pieces of each column together." After Textkernel's fix, it detects column gaps correctly 82% of the time [Textkernel, "Improving extraction from column resumes," https://textkernel.com/learn-support/blog/improving-extraction-from-column-resumes, n.d.]. | Medium |
| Tables | Sovren's Robert Ruff called Word's table template "the least readable template out there" [Computerworld, "Don't let robot gatekeepers block your résumé," https://www.computerworld.com/article/1614993/don-t-let-robot-gatekeepers-block-your-resume.html, 2021-08-27]. Daxtra: "even the top parsers' accuracy rates diminish" [Daxtra, "Resume secrets you need to know," https://info.daxtra.com/blog/resume-secrets, 2019-09-19]. RChilli's blog says tables are fine in DOCX but not PDF [RChilli, "Tips for Creating Perfect Resumes," https://www.rchilli.com/blog/tips-for-creating-perfect-resumes, n.d.]. | Medium, mixed |
| Headers and footers | RChilli 2020: "the parser will extract every data except the contact details." The same PDF also says header and footer text "is considered for personal information only." Daxtra says avoid them. | Medium |
| Text boxes | RChilli: "Textboxes are a big no." | Medium |
| Images, icons, bars, charts | Workday (§2). Greenhouse: "graphics, photos, or word art." RChilli: charts are "not AI or resume parser friendly." | Strong |
| Fonts and characters | Daxtra: use universal fonts, and "Don't put spaces between letters." Greenhouse fails resumes on "characters that aren't recognized" [Greenhouse, "Why didn't the candidate's resume import correctly?," https://support.greenhouse.io/hc/en-us/articles/200721684, n.d.]. Jake's LaTeX template sets `\pdfgentounicode=1` "to ensure that generate pdf is machine readable/ATS parsable" [https://github.com/jakegut/resume]. Ligatures: inference only. | Medium |
| Headings | RChilli: missing, combined, or unusual headings break section boundaries. In DOCX, a heading needs a tab, colon, or newline after it. | Medium |
| Dates | RChilli: a range split over two lines, or a bare year, "will not be considered." Keep one format, and avoid "Fall 2019" and "3 yrs." | Medium |
| Name | Daxtra: "write your whole name (first and last) out." | Medium |
| File size | Greenhouse "can't parse resumes larger than 2.5MB." Lever's limit is 10 MB (summary). | Strong |
| Designed templates | Textkernel warns about designer resumes that use "images instead of text... vertical text." Daxtra suggests keeping a plain Word copy. | Medium |

I found no independent benchmark of how production ATSs parse different layouts. All the format evidence comes from vendors.

### 6. Keywords, stuffing, and hidden text

**Recruiter search is literal.** Boolean search guides teach exact phrases and OR-groups that pair an acronym with its expansion, e.g. `"database administrator" OR "DB Admin" OR DBA` [Dice, "Build Better Boolean Search Strings," https://www.dice.com/recruiting/build-better-boolean-search-strings, n.d.] (summary).

**Semantic matching narrows the gap but doesn't close it.**
- Greenhouse maps "related terms" to calibrated skills, and "a longer list of matched terms doesn't necessarily mean a higher score."
- Textkernel groups 300,000+ synonyms under about 12,000 skills and expands queries "behind the scenes" [Textkernel, "Search & Match: Querying," https://developer.textkernel.com/tx-platform/v9/search-match/overview/querying/, n.d.] (summary).
- How much expansion happens depends on each employer's configuration, so stating both forms once is cheap insurance.

**Hidden text gets caught.**
- Greenhouse found hidden prompts in about 1% of resumes in the first half of 2025; ManpowerGroup found hidden text in about 10% [NYT via The Star, "Recruiters use AI to scan resumes. Applicants are trying to trick it," https://www.thestar.com.my/tech/tech-news/2025/10/09/recruiters-use-ai-to-scan-resumes-applicants-are-trying-to-trick-it, 2025-10-07].
- Some recruiters reject such candidates weekly.
- Parsing "removes all formatting," so white text becomes visible. As recruiter Mike Peditto put it: "Just because you tricked an AI to say I should interview you doesn't mean I have to" [Built In, "Your AI Resume Hacks Probably Won't Fool Hiring Algorithms," https://builtin.com/articles/hidden-ai-prompts-in-resume, 2025-10-15].

## A parse test the agent can run

The goal is to approximate a basic text extractor and report pass/warn/fail for each check. Thresholds marked † come from Resume Matcher's `apps/backend/app/services/ats_parse/checks.py` (read 2026-12-03). The rest are our heuristics.

Tools available here: `pdftotext` (raw and `-layout`), `pdffonts`, `pdfimages -list`, and PyMuPDF (`fitz`), which gives span font, size, color, and bbox, plus `page.get_links()`. For DOCX, unzip `word/document.xml` and the `header*`/`footer*` XML with the standard library.

**Extraction**
1. **Text layer:** fail if the document has fewer than 50 visible characters †, or if a page has images but fewer than 200 characters †.
2. **Garbled glyphs:** count `(cid:\d+)`, U+FFFD, and private-use U+E000–U+F8FF (icon fonts). Fail above 5% of characters, warn above 0.5% †.
3. **Fonts:** warn when `pdffonts` reports `uni no` or a Type 3 font. Warn on ligatures U+FB00–FB06, because "certiﬁed" doesn't literally match "certified" unless the parser applies NFKC.
4. **Reading order:** warn if raw `pdftotext` and PyMuPDF's sorted text disagree on heading order.

**Layout**

5. **Columns (PDF):** sweep a gutter across 25–75% of the page width in 2% steps †. Where a vertical band has no box crossing the gutter, flag a column if there are ≥3 boxes on each side † and each side covers ≥5% of the page height †. Ignore narrow boxes (<30% of the width) that end flush within 2 pt †; those are right-aligned dates. For DOCX, flag `w:cols w:num` > 1.
6. **DOCX objects:** warn on `w:tbl` and on `w:drawing`/`w:pict`. Fail if `w:txbxContent` holds ≥50 characters †, or if the email appears only in header/footer XML †.
7. **Repeated margins (PDF):** warn on lines in the top or bottom 8% that repeat on 2+ pages †.
8. **Hidden text:** fail on spans that are near-white (all RGB channels ≥0xF0), under 4 pt, or outside the page box. In DOCX, fail on `w:vanish` or `w:color w:val="FFFFFF"`.

**Content**

9. **Contact details:** email matches `[\w.+-]{1,64}@[\w-]+(?:\.[\w-]+)+` †; a phone has 7+ digits that aren't all date parts †; warn if the email starts after the first 25% of the text †. The first line is the name: 2–4 tokens of letters, spaces, periods, hyphens, or apostrophes, with no `@` or digits (OpenResume's name feature). Every link URI must also appear as visible text.
10. **Headings:** candidates are lines of ≤6 words and ≤60 characters †. After NFKC and casefold, match them against synonym lists: summary/profile, experience/work experience/employment history, education, skills, projects, certifications. Fail if Experience is missing, or if 2+ of Experience, Education, and Skills are missing †. Warn on bold or ALL-CAPS lines that match no list. Flag letter-spacing with `(?<!\S)\w(?: \w){4,}(?!\S)`.
11. **Dates:** each job needs one range on one line: `(Jan|...|Dec)[a-z]*\.? (19|20)\d{2}` or `\d{1,2}/(19|20)\d{2}`, then `–`, `-`, or `to`, then the same pattern or `Present|Current`. Warn on mixed formats, seasons, `'\d{2}`, or a duration with no dates. Parse with `dateutil` and check start ≤ end and no future dates.
12. **Round trip:** the agent wrote the source, so it can compare. A field counts as found when ≥0.9 of its words appear in the extracted text †. High word recall with low adjacent-pair recall means the columns interleaved. Use Kendall's tau between source order and found order for sections and entries.
13. **Job-description coverage:** an LLM lists the job description's terms. A deterministic pass then checks each one with word boundaries after NFKC, accepting a listed acronym or its expansion. Report what's missing. Warn when a term appears more than 4 times outside the skills list (heuristic).
14. **File:** `.docx` or `.pdf`, ≤2.5 MB. Warn above 2 pages unless it's an academic CV †.

Parser heuristics that inform these checks:
- OpenResume merges pdf.js fragments closer than the average character width. It treats a single bold ALL-CAPS item on a line, or a keyword match, as a section title. It starts a subsection when the line gap exceeds 1.4× the typical gap, and it is "designed to parse single column resume in English" [OpenResume, "Resume Parser," https://www.open-resume.com/resume-parser, n.d.].
- pyresparser uses spaCy, fixed section lists, and month/year regexes [https://github.com/OmkarPathak/pyresparser].

## Sources

- **Workday and HiredScore docs; Greenhouse support; Ashby docs:** [vendor] primary documentation. This is the strongest evidence of actual behavior. Workday's responsible-AI page (https://www.workday.com/en-us/legal/responsible-ai-and-bias-mitigation.html) gives only an audit summary.
- **Greenhouse blog and newsroom:** [vendor]. Self-reported surveys, and Greenhouse sells AI interviewing.
- **Lever, iCIMS, LinkedIn, Bullhorn, Ashby blog (summary):** [vendor], mostly marketing. Lever's site errored when fetched. The Oracle Taleo doc (https://docs.oracle.com/en/cloud/saas/taleo-enterprise/otrcg/c-attachment.html) lists formats only.
- **Jobscan, JobHire.AI:** [seller]. Shares are approximate because they're detected from URLs.
- **Textkernel, RChilli (2020), Daxtra (2019):** parser vendors. Textkernel's developer docs are candid. RChilli's PDF is dated and contradicts itself on headers. Daxtra's is old marketing.
- **Computerworld (2021):** trade press quoting Sovren, Textkernel, and Daxtra.
- **OpenResume, pyresparser, Resume Matcher, jakegut/resume:** code on GitHub. Approximates simple parsers, not commercial ones.
- **CIO (2012), Fortune (2014):** the earliest traceable sources of the 75% claim.
- **HBS Working Knowledge, Harvard Gazette** (https://news.harvard.edu/gazette/story/2021/09/new-study-says-hidden-workers-are-being-excluded/), **ITPro:** the report PDF itself was not retrieved.
- **IT Brief UK, ClearanceJobs:** an Enhancv [seller] study of 25 recruiters.
- **NYT (via The Star), Built In:** journalism with named recruiters.
- **eWeek (summary):** reports the NYT's LinkedIn figure. LinkedIn later said about 9,500 per minute (Recruiting News Network, October 2025).
- **University of Washington, Xu et al.:** lab studies.
- **NY Comptroller, Bloomberg Law, Gibson Dunn, Seyfarth, Crowell, Fisher Phillips:** a government audit and law-firm alerts. Check dockets for later rulings.
- **Workday and SAP press releases:** [vendor] primary sources for the deals.
