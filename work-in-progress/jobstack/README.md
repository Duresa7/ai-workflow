# jobstack

Skills for job applications: a resume that is true, defensible in an interview, and parses cleanly, plus a cover letter only this person could send to this employer. Two skills share one script. They live in [`skills/jobstack/`](../../skills/jobstack/); this folder keeps the research and notes behind them.

| Skill | Job |
|---|---|
| [`resume`](../../skills/jobstack/resume/SKILL.md) | Three modes: create (interview the user into a fact inventory, then a base resume), check (review a resume the user brings), tailor (map a posting's requirements to the inventory, then a tailored resume). Holds the shared `references/`, `scripts/`, and `examples/`. |
| [`cover-letter`](../../skills/jobstack/cover-letter/SKILL.md) | A letter built from the inventory, the requirement map, and the user's own reasons, checked with the same script. |

The design rests on the research in [`research/`](research/): no fabricated numbers (every bullet cites a fact the user confirmed), no "ATS score" or percentile (nothing supports one), and checks run as code rather than the model grading its own work.

## The script

`skills/jobstack/resume/scripts/resume_tool.py` uses only the Python 3.11+ standard library. LibreOffice makes PDFs, poppler reads them, and PyMuPDF adds layout checks when importable.

```bash
cd skills/jobstack/resume   # from the repository root
A=examples/jordan-rivera/applications/2026-12-03-northwind-backend-engineer
python3 scripts/resume_tool.py render $A/resume.toml --out /tmp/Jordan-Rivera-Resume.docx --pdf
python3 scripts/resume_tool.py check /tmp/Jordan-Rivera-Resume.pdf --source $A/resume.toml --requirements $A/requirements.toml
python3 scripts/resume_tool.py text some-resume.pdf
python3 -I scripts/test_resume_tool.py
```

`check` covers: text layer and garbled glyphs; columns, tables, text boxes, images, and header/footer contact details; hidden text; fonts without a Unicode map; page count; contact block; standard headings; date formats; AI-tell and cliché wording, em dashes, bullet shapes; claims against the inventory (numbers, titles, dates, skills, never-claim terms); the round trip from source to extracted text; and requirement coverage.

## Research

Compiled 2026-12-03 by five research passes, each with cited sources and graded evidence:

| File | Covers |
|---|---|
| [`standards.md`](research/standards.md) | Career-center and recruiter guidance: sections, bullets, length, formatting, contact block, locale. Starts from Harvard FAS's guide. |
| [`ats.md`](research/ats.md) | What applicant tracking systems and AI screeners actually do, the myths, parsing pitfalls, and the parse test the script implements. |
| [`evidence.md`](research/evidence.md) | Experiments and platform data on what changes callbacks and hires, and why no "top X%" claim holds. |
| [`cover-letters-and-ai-tells.md`](research/cover-letters-and-ai-tells.md) | Whether letters are read, their structure, the studies on AI-written letters, and the words and shapes that read as AI. |
| [`prior-art.md`](research/prior-art.md) | Existing resume skills and open-source tools, what they get wrong, and the architecture this project adopted. |

## Where it stands

See [notes/status.md](notes/status.md).
