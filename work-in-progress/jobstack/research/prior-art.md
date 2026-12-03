# Prior art: resume and cover-letter skills and tools

Compiled 2026-12-03. Scope: agent skills (SKILL.md) for resumes, CVs and cover letters; open-source resume builders, parsers and matchers; commercial resume-checker rubrics. Star counts are from the GitHub API on that date. Repos were shallow-cloned and read; nothing from them was run.

## Takeaways for our skills

1. **Keep a fact inventory the user owns, separate from any resume.** Each tailored resume or letter is a view of that inventory. The strongest designs do this: job-doc-builder's `catalog.json`, career-ops's `cv.md` plus `article-digest.md`, the evidence bank in resume-evidence-workflow, and Resume Matcher's master resume.
2. **Store facts in neutral language, with provenance and a status.** Write `confirmed`, `approximate` or `unverified`, plus where the fact came from. Don't store polished bullets as facts, because later tailoring then copies the old phrasing (resume-evidence-workflow). Write numbers the way they will be printed.
3. **Make fabrication checkable, not just forbidden.** Have every content block cite fact IDs, and have a script fail any block whose numbers are missing from the cited facts. job-doc-builder and Resume Matcher's `fact_violations` both do this. A prose rule alone doesn't hold: Composio's skill says "never fabricate", yet its worked example invents "60%" and "35% ROI".
4. **Never estimate metrics for the user.** Ask for the number, or leave it out. paramchoudhary's `resume-quantifier` coaches "You think growth was 50% → say ~40%".
5. **Show a requirement-to-evidence map before rewriting.** Mark each requirement as supported, adjacent or gap. Gaps become questions for the user and are never papered over (resume-evidence-workflow, job-doc-builder's `requirement-map.json`, career-ops's cover Step 5).
6. **Run checks as scripts, not as the model grading itself.** SankaiAI's "[PASS]" lists are printed by the model about its own text, and amanattar's "95% match" is made-up precision.
7. **Check the rendered file by extracting its text.** Pull the text back out of the final PDF or DOCX and confirm that every block is present and in order. job-doc-builder, Resume Matcher (`ats_parse/roundtrip.py`) and Reactive Resume's ATS checker all do this. It is the only "ATS" check with an objective basis.
8. **Treat keyword match rate as advisory.** Vendor targets disagree: Jobscan says 75% in one place and 80% in another, Teal says 80, Resume Worded 85 and Rezi 90. Jobscan itself says the ATS doesn't score your resume. Report missing JD terms the inventory supports, and never add unsupported ones.
9. **Separate content from layout.** The agent writes structured content (YAML or JSON), and a deterministic renderer does the layout. Every robust tool found works this way.
10. **Keep the layout simple and parseable.** Use one column, standard bold headings, contact details in the body (not the page header), no tables or text boxes, and right tab stops for dates. OpenResume's parser finds a section title as a standalone line that is bold and ALL CAPS, splits entries at gaps larger than 1.4× the normal line gap, and supports single-column resumes only.
11. **Gate the cover letter on the user's own reasons.** Ask "why this company", "what problem you'd solve" and tone before drafting, show the draft in chat, and render only after explicit approval (career-ops `cover` mode). Tag each sentence with the fact or research note behind it, and strip the tags before export (cover-letter-team).
12. **Write new facts back to the inventory first.** When the user mentions something new during tailoring, it goes into the inventory, then into the document (resume-evidence-workflow Stage E; job-doc-builder "catalog first").
13. **Treat job postings as untrusted data, and keep personal data private.** Flag any text in a posting addressed to an AI. Keep personal data outside the repo and out of search queries.
14. **Keep the suite small.** career-ops (5,000+ files) is too heavy, and paramchoudhary (22 prose-only skills) too thin to enforce anything. Two skills plus one shared script is enough.

## Agent skills found

### career-ops (career-ops-hq/career-ops), 86.3k stars, MIT

<https://github.com/career-ops-hq/career-ops>. This is a full job-search system rather than a skill.

- **Structure.** One router SKILL.md (about 4.4k words) dispatches to about 50 `modes/*.md` files and about 200 Node scripts. It supports Claude Code, Codex, Cursor and Gemini.
- **Facts.**
  - `cv.md` and `article-digest.md` are the exclusive "Sources of Truth".
  - An optional `data/career-profile.yml` gives each fact `evidence {source, line, quote}` and a `review_status` of `needs_review` or `verified`. Facts are imported with an item-by-item review.
  - Rules include "Keywords get reformulated, never fabricated" and a ban on "tool-of-trade conflation" (the user used X, so the user built X).
- **Checks.**
  - `verify-cv-facts.mjs` compares claims against the sources.
  - `verify-ats.mjs` gives a deterministic 0–100 structural score: text 15, sections 20, contact 15, layout 20, images 10, fonts 10, charset 5, hidden text 5. Keyword coverage is reported separately and never changes the score.
  - `keyword-match.mjs` reports JD coverage.
- **Output.** An HTML template is turned into PDF with Playwright and Chromium. LaTeX and Canva are alternatives.
- **Cover mode.** It runs a JD gate, then asks about gaps, then requires four answers that nothing can skip (why the company, the problem, the approach, tone). It uses 4–5 achievements verbatim from `cv.md`, shows the draft in chat, and makes the PDF only after approval.
- **Weaknesses.** It is enormous (the fact verifier alone is 287 KB), needs Node and Chromium, and produces no DOCX. Its "keyword-dense" summary advice pulls toward stuffing. The verified profile doesn't feed PDF generation yet ("future work").

### paramchoudhary/resumeskills, 3.4k stars

<https://github.com/Paramchoudhary/ResumeSkills>. This is the most-installed resume skill set on skills.sh; third-party trackers show about 1–2k installs for `resume-tailor`.

- **Structure.** 22 independent, prose-only SKILL.md files of 1.2–2.1k words each (tailor, ATS optimizer, quantifier, cover letter, JD analyzer, and others). There are no scripts and no fact store.
- **Scoring.** The model computes `matched/required × 100` and is told to aim for 80% or more.
- **Weaknesses.** It repeats unsourced statistics ("75% of resumes are rejected by ATS"). The quantifier coaches estimating metrics for "100% of bullets". The 22 overlapping skills compete to trigger, and there is no output pipeline.

### ComposioHQ tailored-resume-generator

<https://github.com/ComposioHQ/awesome-claude-skills/tree/master/tailored-resume-generator>. It sits in an 80.9k-star list, and skills.sh shows about 8k installs (a July 2026 snapshot).

- **Structure.** A single 1.7k-word SKILL.md. The workflow is: gather, analyze the JD (P1/P2/P3 priorities), map, structure, ATS tips, format.
- **Output.** Markdown or plain text only.
- **Main flaw.** The example contradicts the rule. The input says "Built Python scripts for data automation". The output adds "reducing manual data processing time by 60%", "improving campaign ROI by 35%" and HIPAA exposure, none of which the user gave. Examples steer the model more strongly than rules do.

### Resume Matcher agent skill (srbhr/Resume-Matcher), repo 29.5k stars, Apache-2.0

<https://github.com/srbhr/Resume-Matcher> (`.claude/skills/resume-matcher`). The agent does the writing and drives a local CLI (`uv run … resume-matcher <tool>`) that stores, validates, scores and renders.

- **Steps and rules.** The master resume is copied "faithfully … do not improve or invent anything yet", then tailored per job with `tailor_and_verify`. Keep every number, add no "significantly"-type words, never add a skill or metric, never raise seniority.
- **Checks (deterministic, no LLM).**
  - `fact_violations(before, after)` flags added or dropped numbers and new tool words.
  - The ATS score weights keywords 40, skills 20, title 15, sections 15 and date consistency 10. A component with no data is dropped and its weight redistributed.
  - The round-trip check extracts the rendered PDF with pdfminer and measures which fields survive, and in what order.
  - Writing checks catch em dashes, weak openers, first person and AI phrases.
- **Weaknesses.** Needs the whole app running (FastAPI, Next.js, Playwright). The fact check only compares against an existing master bullet, so new facts have no provenance.

### RenderCV agent skill (rendercv/rendercv-skill), repo 18k stars, MIT

<https://github.com/rendercv/rendercv>. Rendering only.

- **How it's built.** The SKILL.md is generated from RenderCV's Pydantic models and evaluated with a promptfoo test suite.
- **Pipeline.** YAML (`cv.sections` with typed entries such as `ExperienceEntry`, `EducationEntry`, `BulletEntry`, `OneLineEntry`) goes through Jinja to Typst to PDF. It also writes Markdown, HTML and PNG.
- **Install.** `pip install "rendercv[full]"` bundles the Typst Python binding, so no system Typst or TeX is needed.
- **Strengths.** Validation errors point to the bad YAML field. Agents write this YAML reliably.
- **Weaknesses.** No DOCX. No tailoring, fact store or checks. Some themes use icon fonts in the header.

### lakeczar/job-doc-builder, 0 stars (Oct 2026)

<https://github.com/lakeczar/job-doc-builder>. The best-designed skill found, despite having no stars and no visible real-world use.

- **Structure.** A 656-word SKILL.md, four reference files and five Python scripts. It uses python-docx, pypdf and PyMuPDF, with LibreOffice for PDF.
- **Three rules.**
  - Nothing is invented: every claim cites the catalog, and the agent never rounds up a number, upgrades a title or implies a skill.
  - The user's own Word template keeps its style.
  - The user approves everything.
- **Workspace (outside the repo).**
  - `profile.json`.
  - `catalog.json`: entries containing facts, each with an id, text, `confidence` (confirmed, approximate or unverified) and a `source`.
  - `rules.md`, which holds a never-claim list.
  - `voice/`, `base/` and `applications/<job>/` folders.
- **Content.** Content files are lists of blocks, each with a `role` and `evidence` IDs. `requirement-map.json` marks each JD requirement as supported, adjacent or gap.
- **`check.py`.**
  - Fails any block that cites nothing, cites an unknown id, or contains a number not found in its evidence.
  - Compares page geometry and fonts against the template.
  - Extracts the PDF text and confirms every block is present and in order.
  - Writes page PNGs for the agent to look at.
- **Weaknesses.**
  - Needs a style-mapped Word template, so setup is long.
  - The number check is literal: "four" spelled out slips past it.

### Elowwwen/resume-evidence-workflow, 250 stars (Chinese)

<https://github.com/Elowwwen/resume-evidence-workflow>. One SKILL.md plus 15 reference files.

- **Stages.** An interview with stop rules fills a Markdown evidence bank. A requirement-to-evidence matrix (direct, adjacent, weak, absent) comes before any rewrite. An editable HTML master is copied per job, and new facts are written back.
- **Key idea.** The evidence bank is neutral prose, with a "responsibility boundaries and uncertain information" section. Deleting or merging user content requires approval.
- **Weaknesses.** No scripts. HTML printed to PDF. About 74 KB of instructions.

### SankaiAI/ats-optimized-resume-agent-skill, 120 stars

<https://github.com/SankaiAI/ats-optimized-resume-agent-skill>. One 2.6k-word skill.

- **Structure.** Seven stages separated by gates: intake, JD analysis, strategy, tailoring plus a "humanization" pass, ATS check, render, validate.
- **Renderer.** JSON is turned into DOCX with python-docx, using a schema dataclass. `validate_output.py` checks required fields, URLs and banned phrases ("responsible for", "results-driven", "fast-paced environment").
- **Weaknesses.** The humanization and ATS gates are checklists the model fills in about its own output. Each title/date line is an invisible two-column table, a parse risk that a right tab stop avoids. There is no persistent inventory.

### Others, briefly

- **amanattar/resume-tailoring-skill (135 stars).** Builds a "library" from several Markdown resumes and runs a branching interview to find undocumented experience. Match percentages are computed by the model (Direct ×0.4 + Transferable ×0.3 + …). The SKILL.md links four reference files that are not in the repo, and it hands DOCX off to Anthropic's `docx` skill.
- **djfksjd/cover-letter-team (Korean).** Cover letters only. Each sentence carries `<!--c:LABEL:ID-->`, pointing to a user-confirmed experience card (EXP), a verified research fact (RSH) or a company-fit card (FIT). Labels are DIRECT, PARAPHRASE, DERIVED, INTERPRETIVE or UNSUPPORTED. `claim_check.py` validates the tags and `final_scrub.py` strips them before DOCX export.
- **dparker15/job-application-skills-claude.** Five skills (ATS analyzer, career knowledge graph, resume optimizer, cover-letter optimizer, final check). JSON is rendered to PDF with Python and to DOCX with docx-js, using bundled open-licensed (OFL) fonts.
- **claude-office-skills/skills (603 stars).** Advice-only skills with invented example metrics.
- **Anthropic.** No official resume or cover-letter skill exists; the related ones are employer-side (`hiring-screener`, `job-post-builder`). The `docx` skill (docx-js plus LibreOffice) is the closest official building block.

## Open-source tools

### Resume Matcher, 29.5k stars, Apache-2.0

- **Data model.** `ResumeData` holds `personalInfo`, `summary`, `workExperience`, `education`, `personalProjects`, `additional`, `sectionMeta` and `customSections`. Resumes are either masters or tailored copies.
- **Matching.** Earlier versions used embedding similarity. The current version uses the deterministic composite above.
- **Most reusable idea.** The round-trip extraction score.

### OpenResume, 9k stars, AGPL-3.0 (dormant since Oct 2024)

A browser-based builder plus a parser. Its "Resume Parser Algorithm Deep Dive" (June 2023) describes the steps:

1. Read pdf.js text items (position, bold) and merge them into lines.
2. A section title is a line with one item that is bold and uppercase. Fallback: keywords (experience, education, project, skill, then summary, award and others).
3. Hand-weighted feature scores pick each field; for the name, "letters, spaces, periods only" is +3 and bold +2. Entries split at vertical gaps over 1.4× the typical line gap.

It is single-column and English-only by design. Useful as a free parser to test output against. Because it is AGPL, read it but don't copy its code.

### Reactive Resume, 46k stars, MIT

- **Schema.** Its own JSON Schema (draft 2020-12, served at `/schema.json`) with `basics`, `summary` (HTML), `sections` (experience, education, projects, skills, certifications, publications, volunteer and others), `customSections`, and `metadata` (template, layout, typography). It can import JSON Resume.
- **Features.** In-browser PDF export, an MCP server, and a deterministic ATS checker that runs on PDF.js extraction, with optional JD coverage and an optional AI tier.
- **Caveat.** Mixing layout data with content suits an editor, not a fact store.

### RenderCV, 18k stars, MIT

YAML to Typst PDF, with Pydantic validation. Of the tools found, it is the easiest PDF path for an agent to drive. No DOCX.

### JSON Resume schema, 2.4k stars, MIT

- **Shape.** `basics`, `work` (name, position, startDate, endDate, summary, `highlights[]`), `volunteer`, `education`, `awards`, `certificates`, `publications`, `skills`, `languages`, `interests`, `references`, `projects`, `meta`.
- **Use.** The de facto interchange format, with many HTML themes. It has no provenance, confidence or per-job selection. Use it for import and export, not as the inventory.

### resume-lm (333 stars) and LaTeX templates

- **resume-lm** (AGPL-3.0) is built on Next.js and Supabase. It has "base resume" and "tailored version" objects, React-PDF output and a model-computed ATS score. Only the base/tailored split is worth borrowing.
- **LaTeX templates** (Awesome-CV 29k, sb2nov 7k, Jake's resume) parse well in their single-column variants. But agents break LaTeX escaping (`&`, `%`, `_`), TeX installs run to gigabytes, and there is no DOCX.

## Commercial checker rubrics

These are vendor heuristics, not evidence. None publishes validation against interview outcomes, and Jobscan and Rezi both say a real ATS doesn't give your resume a score. The "75% of resumes are rejected by ATS" figure is commonly traced to an unsourced 2012 sales pitch. Better evidence is HBS/Accenture's *Hidden Workers* (2021): the harm comes from filters employers configure (degree requirements, employment gaps), which resume wording can't fix.

| Tool | Scored categories | Published thresholds |
|---|---|---|
| Jobscan | **Searchability**: contact info, section headings, job-title match, unreadable content. **Hard skills, soft skills.** **Recruiter tips**: measurable results, clichés ("negative keywords"), word count. **Formatting**: fonts, size, color, margins, images (uploaded files only). Match rate is weighted hard skills > education (only if the JD asks for an advanced degree) > job title > soft skills > other keywords. Word count and measurable results don't count toward it. | "At least 75%" (tutorial and checker). An older blog post says "80% … sweet spot" and warns that higher scores risk keyword stuffing. One page for 0–10 years of experience. No number given for measurable results. |
| Teal | Structure, measurable results, keyword usage. The match score rises as JD keywords are added. | 80% match is called "strong". Quantify your top 3 achievements. (Teal's page returned 403, so this comes from search summaries.) |
| Rezi | Rezi Score of 1–100 across Content, Format, Optimization, Best Practices and Application Ready. 23 audits, including bullet length, active verbs, quantification, filler words, consistency, spelling and keywords. | 90+ before applying. Fix "CRITICAL" items first. |
| Enhancv | 27 checks in 7 groups. **ATS essentials**: file format and size, design, email, header links, file name, date and link consistency. **Sections**: essential, contact, order. **Content**: parse rate, quantified impact, repetition, spelling, bullet length. **Job tailoring**: hard and soft skills, action verbs, tailored title. **Recruiter red flags. Bias**: age and dates, gaps. **Seniority.** | Above 80 is "mostly good". PDF or DOCX up to 2 MB. Its self-reported claim that two-column layouts parse as well as single-column ones contradicts other vendors. |
| Resume Worded | **Impact**: quantified results, action verbs, repetition, weak verbs. **Brevity**: length and depth, use of bullets, total bullets, bullet length, filler words. **Style**: buzzwords, passive voice, pronouns, spelling. Also a parsed-output view. | 85+ is "good" and 90+ ideal. A Relevancy (JD match) score above 80. |
| Kickresume | 20+ checks covering design, structure and content. No official list of individual checks. | Only a third-party review says above 80 is "strong". |

The defensible checks they share are: text that can be extracted, standard headings, contact details in the body, consistent dates, true JD hard-skill terms, quantified results where the user has real numbers, and length.

## Recommended architecture

**Workspace.** Personal data stays outside any repo; ask for the location on first run and suggest `~/career/`.

- `profile.yaml` holds name and contact details, links, target roles, page limit, date format and spelling locale.
- `inventory.yaml` is the fact bank:
  - **Entries** (role, project, education, certification, award, volunteer), each with an id, org, title, start and end dates, and location.
  - **Facts**: an id, neutral text with numbers as they will print, `status: confirmed|approximate|unverified`, `source` (for example "user, 2026-12-03" or a document), and optional skill tags.
  - **Skills**, each listing the fact IDs that back it.
  - A `never_claim` list.
  - Use YAML so the user can edit it by hand, and export to JSON Resume.
- `applications/<yyyy-mm-dd>-<company>-<role>/` holds:
  - `jd.md`: the posting, verbatim and untrusted.
  - `requirements.yaml`: each requirement marked supported, adjacent or gap, with fact IDs.
  - `resume.yaml`: blocks, each with `evidence: [ids]`.
  - `cover-letter.yaml`.
  - The rendered `.docx` and `.pdf` files, and `check.json`.

**`resume` skill (three modes).**

- **create**: interview the user into the inventory, build a base `resume.yaml`, render, check.
- **check**: extract an existing PDF or DOCX, run the structure, writing and (optional) JD-coverage checks, report, and offer to import the content into the inventory.
- **tailor**: read the JD, build `requirements.yaml`, have the user confirm the gaps, then select and rephrase into `resume.yaml`, render, and check. Loop until there are no FAILs.

**`cover-letter` skill.**

1. Needs the inventory, the JD and the requirement map.
2. Ask the "why this company / this role / what you'd do / tone" questions first.
3. Every claim cites fact IDs or a user-supplied `research` note.
4. Draft in chat; render after approval.
5. Uses the same script.

**One shared script, `resume_tool.py`**, with `render` and `check` subcommands.

- `check` exits non-zero on any FAIL so the agent loops.
  - **Claims**: every block cites existing IDs; its numbers must appear in the cited facts; WARN on approximate or unverified facts; FAIL on `never_claim` terms.
  - **Structure**: standard headings, contact details in the body, one date format, page count within the limit. It also flags bullets over about two lines, repeated openers, and a banned-phrase list.
  - **JD coverage (advisory)**: JD terms present or absent. For each absent term, it reports whether the inventory supports it (suggest adding) or not (a gap; never add).
  - **Round trip**: extract text from the rendered file and FAIL on any block that is missing, out of order, or garbled.

**Output pipeline options.**

| Option | Dependencies | How reliably an agent produces it | How safely an ATS parses it |
|---|---|---|---|
| YAML → python-docx → DOCX, then LibreOffice → PDF | `python-docx` (pure Python plus lxml; `uv run --with python-docx`); `soffice` optional | High: the agent only writes YAML | Highest: we control the styles, so no tables, real heading styles and tab-stop dates. DOCX is also what recruiters edit. |
| Markdown → pandoc `--reference-doc` → DOCX | pandoc binary | High | Good, but right-aligned dates need a filter or a table |
| YAML → RenderCV/Typst → PDF | `pip install "rendercv[full]"` | High (schema-validated) | Good with a single-column theme, but no DOCX |
| LaTeX | TeX Live (gigabytes) | Low (escaping errors) | Good, but no DOCX |
| HTML → Chromium PDF | Playwright and Chromium | Medium | CSS makes multi-column layouts easy, which is risky |

**Recommendation.**

- **Source of truth.** Canonical content lives in YAML.
- **Primary renderer.** A small python-docx script. Single column, a system sans font, Heading styles for sections, right tab stops for dates, nothing in the page header or footer, no tables or text boxes.
- **PDF.** Made with `soffice --headless --convert-to pdf` when it is installed.
- **Verification.** Extract text with PyMuPDF or `pdftotext` for PDF, and python-docx for DOCX.
- **Later options.** A RenderCV adapter for people who want a typeset PDF; the YAML maps cleanly onto RenderCV's entry types. Filling the user's own Word template (job-doc-builder's approach) is a v2 feature.
- **This machine.** LibreOffice, `pdftotext` and PyMuPDF are installed. python-docx, pandoc, Typst and TeX are not.
- **Evals.** Write them the way RenderCV does: fixture inventories plus resumes with planted fabrications that the check must catch.

## Sources

- career-ops: <https://github.com/career-ops-hq/career-ops> (`.agents/skills/career-ops/SKILL.md`, `modes/{pdf,cover,ats,master-profile,_shared,_writing}.md`, `verify-ats.mjs`, `verify-cv-facts.mjs`)
- paramchoudhary/resumeskills: <https://github.com/Paramchoudhary/ResumeSkills>; installs: <https://skills.sh/paramchoudhary/resumeskills/resume-tailor>, <https://skillselion.com/skills/paramchoudhary/resumeskills/resume-tailor>
- Composio: <https://github.com/ComposioHQ/awesome-claude-skills/tree/master/tailored-resume-generator>
- Resume Matcher: <https://github.com/srbhr/Resume-Matcher> (`.claude/skills/resume-matcher/SKILL.md`, `apps/backend/app/services/{ats.py,writing_quality.py,ats_parse/roundtrip.py}`)
- RenderCV: <https://github.com/rendercv/rendercv>, <https://docs.rendercv.com/user_guide/how_to/use_the_ai_agent_skill/>
- job-doc-builder: <https://github.com/lakeczar/job-doc-builder>
- resume-evidence-workflow: <https://github.com/Elowwwen/resume-evidence-workflow>
- SankaiAI: <https://github.com/SankaiAI/ats-optimized-resume-agent-skill>
- amanattar: <https://github.com/amanattar/resume-tailoring-skill>
- cover-letter-team: <https://github.com/djfksjd/cover-letter-team>
- dparker15: <https://github.com/dparker15/job-application-skills-claude>
- claude-office-skills: <https://github.com/claude-office-skills/skills>
- Anthropic: <https://github.com/anthropics/skills>, <https://github.com/anthropics/knowledge-work-plugins>
- OpenResume: <https://github.com/xitanggg/open-resume>, <https://www.open-resume.com/resume-parser>
- Reactive Resume: <https://github.com/reactive-resume/reactive-resume> (`docs/guides/json-resume-schema.mdx`, `apps/web/src/features/ats-checker/`)
- JSON Resume: <https://github.com/jsonresume/resume-schema>
- resume-lm: <https://github.com/olyaiy/resume-lm>
- Resume_Maker_Latex: <https://github.com/Chandukasireddy/Resume_Maker_Latex>
- Jobscan: <https://www.jobscan.co/blog/use-jobscan-to-get-past-an-applicant-tracking-system/>, <https://www.jobscan.co/blog/what-jobscan-match-rate-should-i-aim-for/>, <https://www.jobscan.co/resume-checker>
- Teal: <https://www.tealhq.com/tool/resume-checker>, <https://www.tealhq.com/tool/resume-job-description-match>
- Rezi: <https://www.rezi.ai/rezi-docs/the-rezi-score-explained>, <https://intercom.help/rezihelp/en/articles/8383527-using-the-rezi-score>
- Enhancv: <https://enhancv.com/resources/resume-checker/>; independent test: <https://resumeoptimizerpro.com/blog/enhancv-resume-checker-test>
- Resume Worded: <https://resumeworded.com/score-guide>, <https://resumeworded.com/resume-critique>
- Kickresume: <https://www.kickresume.com/en/resume-checker/>, <https://pitchmeai.com/blog/kickresume-ats-checker-review>
- 75% myth: <https://blog.theinterviewguys.com/?p=1967>, <https://enhancv.com/blog/does-ats-reject-resumes/>
- Hidden Workers (HBS/Accenture, 2021): <https://www.library.hbs.edu/working-knowledge/how-to-tap-the-talent-automated-hr-platforms-miss>, <https://news.harvard.edu/gazette/story/2021/09/new-study-says-hidden-workers-are-being-excluded/>
