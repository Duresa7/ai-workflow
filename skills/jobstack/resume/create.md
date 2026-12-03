# Create

Builds the inventory and a base resume. Ends with `base/resume.toml`, its rendered `.docx` and `.pdf`, and a `check` with no FAIL.

## 1. Settle the document

From the request and any files, settle the target role or field, the country, and the career stage, asking only for what is missing. Pick the document type and page limit from the table in `references/standards.md`. Record the target roles in the inventory's `[profile]`.

## 2. Build the inventory

Start from what exists: a current resume (`text` extracts it), a LinkedIn PDF export, or nothing.

- **Import.** Rewrite each claim in the user's documents as a neutral fact with `status = "unverified"` and the file as `source`. Show the imported claims and numbers as one list and ask the user to confirm, correct, or drop each. Confirmed facts become `confirmed`.
- **Interview.** One entry at a time, a few questions per turn:
  - What did you build, run, fix, or decide?
  - For whom, and at what scale (users, money, team size, volume)?
  - What changed afterward, and how do you know?
  - Which tools did you use?

  Write the answers as facts in the user's words. Ask for numbers; store estimates as `approximate`.
- **Skills.** Add each skill with the facts that show it in use.
- **Boundaries.** Ask what the user worked near but wouldn't claim: assisted rather than ran, used rather than built. Record those under `[rules] never_claim`.

Done when every entry headed for the page has at least two facts that each name an action, its object, and a scale or result; no fact headed for the page is `unverified`; and every skill to be listed has an evidence fact.

## 3. Plan the page

Read `references/standards.md`. Choose the sections and their order for the career stage, the entries most relevant to the target role, and a bullet budget that fits the page limit: 3–5 bullets for the most recent role, 1–3 for older ones.

## 4. Write the source

Read `references/writing.md`, then write `base/resume.toml` following `references/formats.md`. Each bullet cites the facts it draws on.

## 5. Render and check

```
python3 <skill>/scripts/resume_tool.py render base/resume.toml --pdf
python3 <skill>/scripts/resume_tool.py check base/<First-Last>-Resume.pdf --source base/resume.toml
```

Fix and re-run until no FAIL remains. Over the page limit, cut the weakest bullets first; keep body text at 10 pt or more and margins at 0.5 in or more.

## 6. Cold read

When you can start a subagent, give it the PDF, the inventory, and the target role, with step 2 of `check.md` as its brief and nothing about how the draft was written. Fix what it finds and repeat step 5. Without subagents, run that step yourself on the `text` output rather than the source.

## 7. Deliver

Give the file paths, the `check` summary line, and the open items: approximate facts on the page, WARNs kept and why, and facts the inventory still lacks. On submitting: follow the posting's file-type instructions; otherwise send the PDF, and the DOCX to portals that ask for Word.
