# Check

Reviews a resume the user brings. Ends with a report; rewriting is a separate step the user chooses.

## 1. Run the script

```
python3 <skill>/scripts/resume_tool.py check <file> [--pages N] [--locale en-GB]
python3 <skill>/scripts/resume_tool.py text <file>
```

`text` prints what a parser stores; read it, because that is the version an applicant tracking system keeps. Set `--pages` from the table in `references/standards.md` when the career stage is known. When the user gives a posting, build its requirement map first (steps 1–2 of `tailor.md`) and add `--requirements`.

## 2. Judge what the script can't

Read `references/standards.md` and `references/writing.md`, then walk the resume:

- **Top third**: name, contact details, and the evidence for the target role's must-haves.
- **Every bullet**: an action and what changed; specific (it names the system, audience, or scale); defensible. For each number, ask whether the user could explain how it was measured.
- **Relevance**: what the target role needs, in the order it needs it.
- **Length** against the stage table.
- **Consistency**: tense, date style, punctuation, bold and italics.
- **Read-as-AI signs beyond word lists**: every bullet built on one template, sentences lifted from the posting, claims that would fit anyone in the field.
- **Leftovers to cut**: objective, photo, personal data, references line, high school after college.

## 3. Report

Lead with FAILs, then WARNs. For each, give the exact quoted text, one sentence on why it matters, and the fix. Then name the three changes that would matter most. End with the script's summary line.

Done when every FAIL and WARN from the script is in the report with a fix or a reason to keep it, and every bullet has been through step 2.

## 4. Offer the next step

To rewrite, import the resume into an inventory and follow `create.md`, or `tailor.md` when there is a posting.
