# File formats

All four files are TOML, read with Python's `tomllib`. Two TOML rules trip writers up: top-level keys come before the first `[table]`, and an inline table `{ ... }` stays on one line. `examples/jordan-rivera/` uses every field below.

## inventory.toml

```toml
[profile]
name = "Jordan Rivera"
email = "jordan.rivera@example.com"
phone = "(617) 555-0142"
location = "Boston, MA"
links = ["linkedin.com/in/jordan-rivera-example"]
work_authorization = "US citizen"          # for knockout questions
target_roles = ["Backend Engineer"]

[rules]
never_claim = ["Kubernetes"]               # check fails if one appears on the page
notes = "On the pager rotation but never incident commander."

[[entries]]
id = "harbor"                              # a resume entry cites it as ref = "harbor"
kind = "job"                               # job | education | project | volunteer | leadership | certification | award
org = "Harbor Freight Analytics"
title = "Software Engineer II"
title_aliases = ["Software Engineer"]      # other titles the user approved printing
location = "Boston, MA"
start = "2023-03"                          # YYYY-MM or YYYY
end = "present"

[[entries.facts]]                          # belongs to the [[entries]] above it
id = "harbor-quotes-latency"
text = "Cut p95 latency of the freight-quote API from 1.8 s to 350 ms by caching carrier rate tables in Redis"
status = "confirmed"                       # confirmed | approximate | unverified
source = "user, 2026-12-03"

[[skills]]
name = "PostgreSQL"
aliases = ["Postgres"]
evidence = ["harbor-quotes-latency"]       # facts that show it in use; empty means unbacked
```

- Fact ids are unique across the file.
- Fact text is neutral, not a polished bullet, with numbers written the way they will print ("1.8 s", "about 40%").
- `unverified` facts can't be cited until the user confirms them. `approximate` facts print with "about", "over", "nearly", or "~".

## resume.toml

```toml
[meta]
kind = "resume"
page_limit = 1                             # 0 means no limit
paper = "letter"                           # letter | a4
locale = "en-US"
font = "Arial"
font_size = 10.5
margins_in = 0.75
dates = "inline"                           # inline (default) | right; check the round trip if right
inventory = "../../inventory.toml"         # relative to this file

[contact]
name = "Jordan Rivera"
items = ["Boston, MA", "(617) 555-0142", "jordan.rivera@example.com", "linkedin.com/in/jordan-rivera-example"]

[[sections]]
heading = "Summary"
text = "Backend engineer who builds Go and Python services for freight logistics and healthcare."
facts = ["harbor-quotes-latency", "lumen-scheduling-api"]

[[sections]]
heading = "Experience"

[[sections.entries]]
ref = "harbor"                             # org, title, and dates are checked against this inventory entry
org = "Harbor Freight Analytics"
location = "Boston, MA"
title = "Software Engineer II"
dates = "Mar 2023 – Present"
bullets = [
  { text = "Cut p95 latency of the freight-quote API from 1.8 s to 350 ms by caching carrier rate tables in Redis", facts = ["harbor-quotes-latency"] },
]

[[sections]]
heading = "Skills"
lines = ["Languages: Go, Python, SQL", "Systems: PostgreSQL, Redis"]
```

- An entry with both `org` and `title` renders as **org, location** over *title* | dates. An entry with only one of them renders on a single line.
- A section can hold `text`, `entries`, and `lines`. A `lines` item is a string or `{ text = "...", facts = [...] }`.
- Every item on a line under a Skills heading must be an inventory skill or alias. Lines labelled "Interests" are exempt.

## requirements.toml

```toml
company = "Northwind Logistics"
role = "Backend Engineer, Pricing Platform"
posting = "posting.md"
knockouts = ["US work authorization (yes: US citizen)"]

[[requirements]]
text = "Strong PostgreSQL skills, including query tuning"
kind = "must"                              # must | nice
terms = ["PostgreSQL", "Postgres"]         # the posting's words; any one counts as stated
status = "supported"                       # supported | adjacent | gap
facts = ["harbor-quotes-latency"]
note = ""
```

Short terms with capitals ("Go", "SQL") match case-sensitively, so "go" in a sentence doesn't count.

## letter.toml

```toml
[meta]
kind = "letter"
company = "Northwind Logistics"            # check warns if the letter never names it
role = "Backend Engineer"                  # likewise
inventory = "../../inventory.toml"
# paper, locale, font, font_size, margins_in as in resume.toml

[contact]                                  # same as the resume's, so the pair matches
name = "Jordan Rivera"
items = ["Boston, MA", "(617) 555-0142", "jordan.rivera@example.com"]

[letter]
date = "December 3, 2026"
recipient = ["Ana Ortiz", "Northwind Logistics"]    # optional
salutation = "Dear Ms. Ortiz,"
closing = "Sincerely,"
paragraphs = [
  { text = "...", facts = ["harbor-quotes-latency", "why-northwind"] },
]

[[sources]]                                # facts that don't belong in the inventory
id = "why-northwind"
kind = "user"                              # the user's own reasons, in their words
text = "User, 2026-12-03: I've spent about three years on freight quoting and want to keep doing it."

[[sources]]
id = "northwind-quote-engine"
kind = "research"                          # a fact about the employer and where it came from
text = "Posting: the team is rebuilding the instant-quote engine to return prices in under a second"
url = "posting.md"
```

Paragraphs cite inventory fact ids and source ids alike; source ids must not repeat an inventory id.
