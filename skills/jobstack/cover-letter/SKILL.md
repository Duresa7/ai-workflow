---
name: cover-letter
description: Write a cover letter for a specific job from the user's fact inventory, the posting, and the user's own reasons for applying, then render and check it. Use when the user asks for a cover letter or application letter.
---

# Cover letter

A letter only this person could send, to only this employer. Every claim cites the user's inventory, every reason comes from the user, and at least one sentence fails the **swap test**: put another company's name in and it stops being true.

This skill shares its files with the `resume` skill beside it: the formats (`../resume/references/formats.md`), the register (`../resume/references/writing.md`), and the script (`../resume/scripts/resume_tool.py`). The worked example includes a letter: `../resume/examples/jordan-rivera/applications/2026-12-03-northwind-backend-engineer/letter.toml`.

## 1. Decide whether to write one

Write one when the posting requires it, when it's optional and the user cares about the role, or when the resume needs context: a career change, a move, a gap. When the posting says not to send one or the application has no place for it, skip it and tell the user why.

Check the posting for an AI-use policy. When the employer asks candidates to write their own drafts, tell the user and offer to edit a draft they write.

## 2. Gather

Work in the application folder from the `resume` skill's tailor mode: `posting.md`, `requirements.toml`, the tailored `resume.toml`, and the inventory. With no requirement map yet, build one with steps 1–3 of `../resume/tailor.md`.

## 3. Ask for the user's reasons

Motivation is what recruiters weigh most in a letter, and only the user can supply it. Ask:

- Why this company: something specific they know, use, or care about?
- Why this role, and why now?
- What would they want to work on first?
- What does the resume leave unexplained (a career change, a move, a gap)?
- Formal or conversational?

Record the answers as `[[sources]]` with `kind = "user"`, in the user's words. Facts about the employer come from the posting or a page you read, recorded with `kind = "research"` and the URL.

Done when there is at least one reason in the user's words and one specific fact about the employer.

## 4. Draft in chat

When the user has a draft, edit theirs: keep their sentences and change what fails the checks or the swap test. Otherwise draft 250–400 words:

- **Salutation**: a named person when known; otherwise "Dear <Company> <Team> Team," or "Dear Hiring Manager,".
- **Opening**, 2–3 sentences: the role, and why this employer, carrying the swap-test sentence. A plain first line is fine; the specifics do the work.
- **Body**, 1–2 paragraphs: each takes one must-have from the requirement map and tells its evidence as a short story: the problem, what the user did, what changed. Add what the resume can't show instead of restating bullets. Name an adjacent requirement honestly, with the closest real experience.
- **Close**, 2–3 sentences: fit in one line, the next step, thanks.

Write in the register of `writing.md`. Show the draft and ask for changes.

## 5. Render and check

On approval, write `letter.toml` with the same `[contact]` and font as the resume, then:

```
python3 ../resume/scripts/resume_tool.py render letter.toml --pdf
python3 ../resume/scripts/resume_tool.py check <First-Last>-Cover-Letter.pdf --source letter.toml
```

(Paths are relative to this skill's folder.) Fix every FAIL; fix each WARN or say why it stays.

## 6. Deliver

Give the file paths and the check summary. When the application goes by email, add a two-paragraph email body that names the role and says the resume and letter are attached.
