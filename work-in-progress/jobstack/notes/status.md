# Status

As of 2026-12-03.

## Done

- Moved both skills to `skills/jobstack/` on 2026-12-03 and listed them in `SOURCES.md`.
- `resume` skill: `SKILL.md`, the three mode files (`create.md`, `check.md`, `tailor.md`), and four references (`standards.md`, `writing.md`, `evidence.md`, `formats.md`).
- `cover-letter` skill, sharing the resume skill's references and script.
- `scripts/resume_tool.py` (render, check, text) with 35 tests in `scripts/test_resume_tool.py`. The PDF test runs only where LibreOffice and poppler are installed.
- A worked example, `examples/jordan-rivera/`: a synthetic person's inventory and one application with posting, requirement map, tailored resume, and letter. It passes every check, and the tests use it as fixtures.
- Five research files in `research/`.

## Decisions

- **TOML for the files.** `tomllib` is in the standard library, TOML is easy to edit by hand, and the agent writes it reliably. YAML would need PyYAML.
- **DOCX written by hand, then LibreOffice for PDF.** python-docx isn't installed here, and a few hundred lines of WordprocessingML keep the script dependency-free. Real Word bullets, heading styles, and hyperlinks; no tables or text boxes.
- **Dates inline by default** (`Title  |  Mar 2023 – Present`). Right-aligned dates on a tab stop scrambled under poppler's reading order whenever the entry sat above short lines (Education above Skills): the location and date moved to the end of the page. `meta.dates = "right"` remains for users who want the conventional look, and the round trip catches it when it breaks.
- **The AI-tell word list lives in the script, not the writing guide.** The drafting agent reads positive guidance (`writing.md`); the list comes up only when `check` flags something. One tell word is a WARN, three distinct ones are a FAIL.
- **No score.** `check` reports per-check results and coverage counts.

## Still to do

- Try the skills on a real resume end to end: import, interview, tailor, letter. The interview steps in `create.md` are untested with a person.
- Decide whether the check mode should offer a cold read in a subagent by default, or only after create and tailor as now.
- Optional typeset output (RenderCV/Typst) and filling a user's own Word template were left out of v1.
- UK spelling checks for `en-GB` and other locale-specific checks.
