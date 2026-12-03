# Resume evidence: what changes callbacks, interviews, and hires

Compiled 2026-12-03. Scope: evidence on which resume and application features change callback, interview, and hire rates; recruiter reading behavior; funnel base rates; AI-written applications and AI screening. Built for the `resume` and `cover-letter` skills. Fetched pages were treated as data. Figures I could not check against a primary source are marked "unverified".

**Grades.** A = randomized field or correspondence experiment. B = vignette or lab experiment, quasi-experimental platform study, peer-reviewed observational study, or LLM audit. C = large descriptive data published by an ATS or job-search platform. D = vendor-run experiment or survey with a disclosed n. E = no traceable method.

## Takeaways for the skill

1. **Never let a resume claim something the user can't back up.** In one survey, 63% of job seekers who used AI on a resume said it added something untrue, and 75% of HR managers say they have caught a lie. *Survey (D): Huntr Q3 2026, CareerBuilder 2018.*
2. **Remove every spelling and grammar error.** Writing help raised hires by 8% in a randomized trial. Two typos cost 7.3 percentage points of interview probability in a recruiter experiment. *Experiment (A, B): Wiles et al. 2025, Sterkens et al. 2023.*
3. **Polishing for clarity is safe and helps weak writers most.** Employers didn't rate the extra hires any worse. *Experiment (A): Wiles et al. 2025.*
4. **Tailor to the posting with true content: job title and must-have requirements.** Platform data shows 1.6–1.85x higher interview rates, unadjusted, and the gap narrows a lot within the same person. Vendor claims of 6–10x are not credible. *Platform data (C) and vendor claim (E): Huntr, Jobscan.*
5. **Lead with relevant experience.** Internships raised interview rates 14%, and recruiters' gaze centers on titles, employers, dates, and education. *Experiment (A) and eye-tracking (B, D): Nunley 2016, Pina 2023, Ladders 2012.*
6. **Quantify outcomes where the numbers are real.** 34% of hiring managers call a lack of quantified results a deal-breaker. No experiment isolates this. *Survey (D) and platform data (C): CareerBuilder 2018, Huntr Q2 2026.*
7. **One page early in a career, up to two when experienced, no padding.** Page count barely moves interview rates, and the "2.3x for two pages" figure is a vendor simulation. *Platform data (C) and vendor experiment (D): Huntr, ResumeGo.*
8. **Gaps cost something, but the penalty is bounded.** It builds over the first 8–9 months of current unemployment, then levels off. An explanation alone didn't help in a field audit. Fill gaps with true activity. *Experiment (A): Kroft 2013, Eriksson & Rooth 2014, Kristal 2023.*
9. **The channel beats the document.** About 40% of referred applicants are interviewed, against about 3–5% of cold applicants. Prompt the user for referrals and company career sites. *Observational (B) and platform data (C): Brown et al. 2016, Ashby, Lever.*
10. **Back every skill with a bullet that shows it in use.** Listing AI qualifications didn't raise callbacks. *Experiment (A): Firpo et al. 2025.*
11. **No photo for US, UK, or Canada.** Photo effects depend on looks and gender, which the applicant can't control. *Experiment (A), non-US: Ruffle & Shtudiner 2015, López Bóo 2013; the no-photo norm itself is untested convention.*
12. **Use a simple layout that parses.** "75% rejected by ATS" is a myth. The real filters are knockout questions and exact criteria such as degree, title, and gaps. *Survey (D) and myth (E): HBS/Accenture 2021, Enhancv 2025.*
13. **AI may draft, but the user must add verifiable specifics.** AI letters lost their signal value, and employers shifted weight to work history. Time spent editing AI drafts tracked with success. 49% of managers flag heavily AI-generated materials. *Quasi-experiment (B), field experiment (A), and survey (D): Galdin & Silbert 2025, Cui et al. 2025, Abbas Nejad 2026, Resume Genius 2026.*
14. **Never use hidden text or prompt injection.** No evidence shows it works, and 65% of US hiring managers say they've caught deceptive AI use. *Survey (D): Greenhouse 2025.*
15. **Add a LinkedIn link only if the profile is complete.** A bare-bones profile did slightly worse than no link. *Vendor experiment (D): ResumeGo 2019.*
16. **Never promise a "top X%" resume.** No dataset supports such percentiles (§6). Report which evidence-backed checks pass instead.
17. **Set expectations from base rates.** Expect about 300 applications per hire, about 3.6–4.7% of applications reaching an interview, and about 7–10% of interviewed candidates getting an offer. *Platform data (C): Ashby 2026.*

## Evidence table

| Claim | Source | Method & n | Effect | Grade |
|---|---|---|---|---|
| Writing help raises hires | Wiles, Munyikwa & Horton 2025 | RCT on an online labor market, 480,948 new jobseekers, 2021; spelling and grammar tool, not an LLM | Hire probability +8% (+0.25 pp on a ~3% base); wage +8.4% (p=.059); employer ratings unchanged | A |
| Typos cut interview odds | Sterkens et al. 2023 | Vignette, 445 Flemish recruiters, 1,335 evaluations | 2 errors −7.3 pp; 5 errors −18.5 pp | B |
| Internship experience helps | Nunley et al. 2016 | Correspondence, ~9,400 resumes, US business jobs, 2013 | Interview rate 18.4% vs 16.1% (+14%) | A |
| "Higher-quality" resumes help | Bertrand & Mullainathan 2004 | Correspondence, ~5,000 resumes, 1,300+ ads | +30% callbacks for White names; much smaller for Black names | A |
| Unemployment duration hurts | Kroft, Lange & Notowidigdo 2013 | Correspondence, ~12,000 resumes, 3,000 postings | Callbacks ~7% → ~4% from 1 to 8 months; flat after | A |
| Gap explanation doesn't help | Kristal et al. 2023 | UK field audit (9,022) + 2 online experiments | Explained gap ≈ unexplained gap; "years per role" format ~+15% vs gap resumes | A |
| Referrals advance far more often | Brown, Setren & Topa 2016; Ashby 2025 | One large US firm's personnel data; ATS data, 38M applications | 6% of applicants but 29% of hires (+7.3 pp interview); 40% of referred applicants interviewed vs ~3% inbound | B, C |
| Tailored resumes associated with more interviews | Huntr Q2 2026 | Self-tracked, 1,994,555 applications | 5.71% vs 3.09% (1.85x unadjusted) | C |
| AI cover-letter tool | Cui, Dias & Ye 2025–26 | Difference-in-differences, Freelancer.com | Tailoring and callbacks up; tailoring–callback link −51% | B |
| LLMs erase the value of tailoring | Galdin & Silbert 2025 | Event study + structural model, 2.7M applications, 61K jobs | Employer WTP for +1 SD tailoring: $25.44 → $6–11; simulated top-quintile hires −19% | B |
| LLM letters don't add interviews | Abbas Nejad et al. 2026 | Two field experiments (JOLE); n not verified | Letter quality up, interview invitations not | A |
| Listing AI skills | Firpo, Niemann & Danilov 2025 | Correspondence, UK, 1,185 resumes | No significant callback effect overall | A |
| Photo and attractiveness | Ruffle & Shtudiner 2015; López Bóo et al. 2013 | Correspondence, Israel (5,312 CVs); Argentina (2,540) | Attractive men ~2x plain men's callbacks, women without a photo did best; attractive 10.3% vs 7.6% | A |
| Length | Huntr 2025; Q3 2026 | Self-tracked, ~128K resumes; 109,518 applications | 2 pages 3.24% vs 1 page 3.06%; 5.3–6.9% at every length | C |
| Length | ResumeGo 2018 | Simulated hiring, 482 participants, 7,712 picks | Two-pagers picked 2.3x | D |
| Complete LinkedIn profile | ResumeGo 2019 | Vendor field experiment, 24,570 resumes | 13.5% complete vs 7.9% none vs 7.2% bare-bones | D |
| Tailored cover letter | ResumeGo 2020 | Vendor field experiment, 7,287 applications | +53% callbacks vs no letter | D |
| Recruiter scan time | Ladders 2012 / 2018 | Eye-tracking, 30 recruiters (2012); n undisclosed (2018) | ~6 s / 7.4 s initial screen | D |
| LLM screeners prefer LLM text | Xu, Li & Jiang 2025 | LLM correspondence audit, 2,245 human resumes, 24 occupations | 67–82% self-preference; 23–60% more shortlisting | B |
| LLM name bias | Wilson & Caliskan 2024 | 3 embedding models, 550 resumes, 500 jobs, 3M+ comparisons | White names preferred 85.1%; female names 11.1% | B |
| Humans detect AI resumes poorly | TopResume 2025 | Vendor survey and test, 600 US hiring managers | 33.5% spotted the AI resume; 19.6% would reject one | D |
| Funnel base rates | Ashby 2026 | ATS data, 109M applications, 247K jobs | 291 applications/hire; 3.6–4.7% interviewed; 7.3–10.4% of interviewed get offers | C |

## Findings

### 1. How recruiters read resumes

The "6 seconds" figure comes from a 2012 Ladders report. Thirty recruiters were eye-tracked over 10 weeks, and the study measured the initial fit/no-fit glance. About 80% of that glance went to name, titles, employers, dates, and education [TheLadders, "Keeping an eye on recruiter behavior", https://www.bu.edu/com/files/2018/10/TheLadders-EyeTracking-StudyC2.pdf, 2012]. The report has a conflict of interest: Ladders sold resume rewriting, and the report praised professionally rewritten resumes and Ladders' own profiles over LinkedIn's. The 2018 update reported 7.4 seconds from a two-stage design and published no sample size [HR Dive, https://www.hrdive.com/news/eye-tracking-study-shows-recruiters-look-at-resumes-for-7-seconds/541582/, 2018-11-08]. A critique notes that recruiter numbers, job types, and resume lengths are undisclosed [Gygax, ERE, https://www.ere.net/articles/is-the-6-second-resume-scan-a-myth, 2020-10-20]. I found no independent replication of the seconds figure. The closest peer-reviewed work, an eye-tracking study, found that gaze time on Experience and Education predicted which resumes advanced [Pina et al., Machine Learning and Knowledge Extraction 5(3), https://www.mdpi.com/2504-4990/5/3/38, 2023]. In self-reports, 39% of hiring managers say they spend under a minute per resume [CareerBuilder via WTOP, https://wtop.com/business-finance/2018/08/dumbest-resume-mistakes-and-resume-no-nos, 2018].

### 2. Funnel base rates

Ashby's applicant tracking system (ATS) data covers 109M applications, mostly at US tech companies with 1–1,500 employees. Applications per hire went from ~121 in Q1 2021 to a peak of 319 in Q4 2024, then 291. Application-to-interview rates fell from 7–8% in 2021 to 4.7% (business) and 3.6% (technical) in Q1 2026. In that quarter, 10.4% and 7.3% of interviewed candidates reached an offer [Ashby, Recruiter Productivity, https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report, 2026-04-28]. Inbound applications per job roughly tripled from 2021 to 2023 [Ashby, Applications per Job, https://www.ashbyhq.com/talent-trends-report/reports/2023-trends-report-applications-per-job, 2024-02]. Greenhouse customers averaged 222 applications per opening in Q1 2024 [Greenhouse, https://www.greenhouse.com/blog/ai-has-doubled-recruiters-workloads, 2024-11-26]. Lever (2015–16) hired 1 in 16 referrals against 1 in 152 applicants [SHRM, https://www.shrm.org/topics-tools/news/talent-acquisition/lever-study-shows-1-100-candidates-hired, 2016-10-27]. The figure of ~11,000 LinkedIn applications per minute (+45% year on year) comes from a June 2025 NYT report and is unverified at the source. Cold-application callback rates in correspondence studies run about 5–16%.

### 3. Resume features with measured effects

**Writing quality and errors.** These features have the strongest causal evidence. Offering an error-flagging writing tool (not an LLM) on an online labor market raised hires 8% [Wiles, Munyikwa & Horton, NBER w30886 / Management Science 71(12), https://www.nber.org/papers/w30886, 2025]. The paper doesn't name the platform, which is presumably Upwork. Recruiters read errors as a sign of low conscientiousness and ability, and penalized them more for writing-heavy jobs [Sterkens et al., PLOS ONE, https://pmc.ncbi.nlm.nih.gov/articles/PMC10075394/, 2023].

**Experience signals.** A randomly assigned internship raised interview rates 14%, with no premium for a business major [Nunley et al., Labour Economics 38, https://doi.org/10.1016/j.labeco.2015.11.002, 2016]. "Higher-quality" resumes raised White applicants' callbacks 30%. Those resumes had more experience, fewer gaps, honors, certifications, and languages [Bertrand & Mullainathan, AER, https://www.nber.org/papers/w9873, 2004].

**Tailoring.** No randomized test of resume tailoring exists. Huntr, which sells a tailoring tool, reports 1.6x higher conversion [Huntr, 2025 Annual Report, https://huntr.co/research/2025-annual-job-search-trends-report, 2026] and 1.85x unadjusted, with the gap narrowing "sharply" within the same person [Huntr, Q2 2026, https://huntr.co/research/job-search-trends-q2-2026, 2026]. Jobscan reports 10.6x higher interview rates when the resume title matches the job title. That is association data from its own tool [Jobscan, State of the Job Search 2025, https://www.jobscan.co/state-of-the-job-search, 2025]. Before LLMs, employers on Freelancer.com paid a premium for tailored proposals (Galdin & Silbert, §4).

**Quantification.** I found no experiment. Summaries containing a dollar figure correlated with 7.24% vs 4.13% interview rates (Huntr Q2 2026, unadjusted).

**Length.** Page count barely moves platform interview rates, and its direction flips by quarter and career stage (Huntr Q2 and Q3 2026). The ResumeGo finding is a simulated preference study by a vendor, and two-page resumes may simply have carried more content [ResumeGo via CNBC, https://www.cnbc.com/2018/12/19/resumego-hiring-managers-prefer-candidates-with-two-page-resumes.html, 2018-12-19].

**Skills.** Listing AI qualifications didn't change callbacks overall, though effects were positive in engineering and marketing [Firpo, Niemann & Danilov, https://rationality-and-competition.de/wp-content/uploads/formidable/53/The-Elusive-Returns-to-AI-Skills-w-authors-1.pdf, 2025].

**Photos.** Results run in opposite directions by gender and country [Ruffle & Shtudiner, Management Science 61(8), https://doi.org/10.1287/mnsc.2014.1927, 2015; López Bóo et al., Economics Letters 118, https://repec.iza.org/dp6356.pdf, 2013].

**Formatting and ATS.** 23 of 25 interviewed recruiters said their ATS doesn't auto-reject for formatting. 2 of 25 auto-reject on content rules, and knockout questions are common [Enhancv, https://enhancv.com/blog/does-ats-reject-resumes/, 2025-11-03]. Over 90% of surveyed employers use recruiting systems to filter or rank candidates, often on degree or gap criteria, and 88% agree this screens out qualified candidates [Fuller et al., HBS/Accenture "Hidden Workers", https://pubwww.hbs.edu/managing-the-future-of-work/Documents/research/Hidden%20Workers%20Executive%20Summary.pdf, 2021-09].

**Gaps.** Callbacks at 8 months were about 45% lower than at 1 month [Kroft et al., QJE 128(3), https://www.nber.org/papers/w18387, 2013]. Current spells of 9 months or more are penalized, while past spells followed by work are not [Eriksson & Rooth, AER 104(3), https://www.iza.org/publications/dp/6235, 2014]. Explaining a gap in the cover letter didn't help, but listing years of experience per role did [Kristal et al., Nature Human Behaviour 7, https://pmc.ncbi.nlm.nih.gov/articles/PMC7614241, 2023]. That format can clash with ATS date fields and with honesty norms, so the skill shouldn't recommend hiding dates. Stay-at-home parents fare worse than laid-off applicants [Weisshaar, ASR 83(1), https://doi.org/10.1177/0003122417752355, 2018]. In a survey, 63% of managers said a gap "warrants an explanation", and only 12% treated it as a significant negative (Resume Genius 2026).

**Referrals.** Referred candidates made up 6% of applicants, 21% of interviewees, and 29% of hires [Brown, Setren & Topa, JOLE / NY Fed SR568, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr568.html, 2016]. In Ashby's data, referrals are about 1% of applications [Ashby, Referrals, https://www.ashbyhq.com/talent-trends-report/reports/referrals, 2025-05-16]. Field experiments show referrals carry real information about performance [Pallais & Sands, JPE, https://www.nber.org/papers/w21357, 2016].

**Outside the applicant's control.** Distinctively Black names cut employer contact by 2.1 pp across 83,000 applications to 108 large firms, with the effect concentrated in a few firms [Kline, Rose & Walters, QJE 137(4), https://www.nber.org/papers/w29053, 2022]. White names drew 9.65% callbacks vs 6.45% for Black names (Bertrand & Mullainathan). The skill should not suggest "whitening" a resume. It can note that applicants don't control this.

### 4. AI and resumes

- **Writing assistance.** Pre-LLM writing help raised hires with no drop in employer satisfaction. The authors argue clearer writing helps employers judge ability rather than hiding it (Wiles et al.).
- **LLMs weaken the signal.** On Freelancer.com coding jobs, applications per post rose from 29 to 63, and proposals got longer and more tailored. Employers' willingness to pay for tailoring fell from $25.44 per SD to $6.39–11.49. Hiring became flat across the signal distribution. In the no-signal counterfactual, top-quintile workers are hired 19% less often and bottom-quintile workers 14% more [Galdin & Silbert, "Making Talk Cheap", https://arxiv.org/abs/2511.08785, 2025-11-11]. This is a working paper, and the tool wasn't randomly assigned.
- **AI cover-letter tool.** Access raised tailoring and callbacks, but the tailoring–callback correlation fell 51%. Employers shifted weight toward prior work experience, and more time spent editing AI drafts tracked with success [Cui, Dias & Ye, "Signaling in the Age of AI", https://arxiv.org/abs/2509.25054, v3 2026-11-10].
- **Field experiments on LLM letters.** LLMs improved letter quality, but mostly in standardized sections, so interview invitations did not rise. Recruiters who learned an LLM was used valued strong human letters more [Abbas Nejad et al., JOLE, https://research.tilburguniversity.edu/en/publications/labor-market-signals-the-role-of-large-language-models-2/, 2026].
- **LLM screening bias.** LLM screeners prefer resumes written by the same model [Xu, Li & Jiang, AIES 2025, https://arxiv.org/abs/2509.00462, v4 2026-06-06]. LLMs also prefer LLM-written product, paper, and film descriptions; resumes weren't tested [Laurito et al., PNAS 122(31), https://pmc.ncbi.nlm.nih.gov/articles/PMC12337326/, 2025-07-29]. Embedding-based retrieval never preferred Black male names over White male names [Wilson & Caliskan, AIES 2024, https://www.washington.edu/news/2024-10-31/ai-bias-resume-screening-race-gender, 2024-10-31]. Bloomberg reported name-based disparities in GPT-3.5 and GPT-4 rankings, but interviewing.io disputes their statistical significance [Bloomberg, https://github.com/BloombergGraphics/2024-openai-gpt-hiring-racial-discrimination, 2024-03; interviewing.io, https://interviewing.io/blog/refuting-bloombergs-analysis-chatgpt-isnt-racist]. All 22 LLMs tested favored female-named candidates, and most picked the first-listed candidate [Rozado, https://arxiv.org/abs/2505.17049, 2025].
- **Perception surveys (all vendor-run).** TopResume (600 US hiring managers, May 2025): 19.6% would reject an AI-written resume or letter, 52% accept AI for proofreading or drafting, and 33.5% spotted the AI resume in a four-resume test [TopResume, https://topresume.com/career-advice/ai-in-hiring-survey, 2025]. Resume Genius (1,500 US hiring managers, June 2026): 49% call heavily AI-generated materials a red flag [Resume Genius, https://resumegenius.com/blog/job-hunting/hiring-trends-report-2026, 2026]. Canva/Sago (5,000 hiring managers and 5,000 job seekers, 8 countries, 2024): 45% of job seekers had used AI on a CV. That figure comes from secondary coverage, and Canva sells resume tools. Greenhouse (4,136 respondents, 4 countries): 41% of US job seekers admit to prompt injection [Greenhouse, https://www.greenhouse.com/newsroom/an-ai-trust-crisis-70-of-hiring-managers-trust-ai-to-make-faster-and-better-hiring-decisions-only-8-of-job-seekers-call-it-fair, 2025-11].

### 5. Why hiring managers reject or advance resumes

Credible surveys with a disclosed n:
- **CareerBuilder/Harris Poll** (1,138 hiring and HR managers, June–July 2018). Instant deal-breakers were typos or bad grammar (77%), an unprofessional email address (35%), and no quantified results (34%). The list also includes dense text, generic resumes, more than two pages, and no cover letter. I could not verify the percentages for those last items.
- **Resume Genius** (1,500 managers, 2026). Top red flags were job-hopping (65%), AI-heavy materials (49%), an unexplained gap (43%), and vague or generic duties (42%).
- **NACE Job Outlook 2025** (237 employers, Aug–Sep 2024). Nearly 90% look for evidence of problem-solving on student resumes and nearly 80% for teamwork. About 40–46% screen by GPA [NACE, https://naceweb.org/talent-acquisition/candidate-selection/what-employers-seek-on-a-resume, 2024-12-09].

Stated reasons are not the same as revealed behavior. Surveys say typos are fatal for 77% of managers, while the experiments show a measurable but partial penalty.

### 6. A "percentile" framing

No credible dataset ranks resumes by outcome percentile or says what the "top X%" share. Outcomes depend on the applicant, the job, the channel, and the market, and no public data links resume text to hires at scale with controls. The closest valid proxy is the set of features with causal estimates (§3) plus the funnel base rates (§2). Huntr's comparison of resumes that got interviews against those that didn't is the nearest descriptive cut. Interviewed resumes more often had a LinkedIn link (71.7% vs 64.3%) and a summary (92.7% vs 89.3%), and had about one more year of experience. Those figures are self-reported, confounded, and from a vendor. A skill can honestly report a checklist score ("passes N of M evidence-backed checks") but not a percentile.

## Claims that don't hold up

- **"Recruiters spend 6 seconds on a resume."** This measured an initial glance by 30 recruiters in a vendor study, never replicated independently. A better reading: put the key facts at the top.
- **"75% of resumes are rejected by ATS."** This traces to a 2012 sales pitch from Preptel, a resume-optimization firm that closed in 2013 and published no method. I could not retrieve the original pitch. Real automated filtering runs on knockout questions and exact-criteria rules, not formatting.
- **"250 applicants per job; 4–6 interviewed; 2% get an interview."** The 250 figure appears unsourced in a 2013 ERE article [Sullivan, https://ere.net/why-you-cant-get-a-job-recruiting-explained-by-the-numbers/, 2013-05-20] and in a Glassdoor blog post from about 2015. "2%" is just 4–6 divided by 250. Current ATS data shows roughly 200–300 applications per opening or per hire, and 3.6–4.7% of applications interviewed. Referrals reach about 40%.
- **"Two-page resumes get 2.3x more interviews."** This was a simulated preference test by a resume-writing firm. Platform data shows little difference.
- **"Tailoring gets you 6–10x more interviews."** This is vendor association data (Jobscan, a Teal figure attributed secondhand). The best platform data shows about 1.6–1.85x unadjusted, shrinking within the same person.
- **"Numbers on a resume raise interview odds 40%."** The source is unnamed. A related vendor figure ("41% higher callbacks") is the vendor's own observational data.
- **"Hiring managers can always spot AI writing."** In TopResume's four-resume test, only 33.5% picked the AI resume. The page gives no denominator or chance baseline. Self-reported confidence runs far ahead of tested accuracy.
- **"Explain your gap and the penalty disappears."** In the only field audit found, an explanation in the cover letter didn't help. A vendor claim of "60% more interviews" for explained gaps has unclear methods.

## Sources

URLs are inline in Findings.

- **A:** Wiles et al. 2025 is the largest RCT, but covers one platform, new entrants, and only the first month. The correspondence studies (Bertrand & Mullainathan, Kroft, Eriksson & Rooth, Nunley, Kristal, Weisshaar, Kline) mostly cover entry-level jobs and measure callbacks, not hires. The photo studies come from countries where photos are customary. Firpo et al. is a working paper. For Abbas Nejad et al. (JOLE, in press), I verified the abstract only.
- **B:** Sterkens measures stated intentions on graduate resumes in Belgium. Galdin & Silbert and Cui et al. are working papers on Freelancer.com coding work, with non-random tool access. Brown et al. covers one firm. Pina et al. is a small lab study. The LLM audits (Xu, Wilson & Caliskan, Rozado, Laurito) may not match production screeners. Bloomberg is journalism with open data, and its statistical significance is disputed.
- **C:** Ashby has a large dataset with a US tech and startup skew, and Ashby sells an ATS. Greenhouse doesn't disclose its n. The Lever data is from 2016. Huntr's data is self-reported by self-selected users, Huntr sells tailoring, and it labels its own findings as associations. Jobscan's data comes from its own tool users, and it sells a match-rate tool.
- **D:** ResumeGo (a resume-writing seller) only partly discloses its methods. TheLadders has a conflict of interest and a small or undisclosed sample. The surveys are CareerBuilder/Harris, Resume Genius, TopResume, Canva/Sago, Greenhouse, Enhancv (n=25), HBS/Accenture (employer perceptions), and NACE (n=237, employers who recruit new graduates).
- **E:** Preptel's "75%", the "250 per job / 2%" chain, Teal's "6x", and the "+40% with numbers" claim.
