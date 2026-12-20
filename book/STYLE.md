# Writing style for General Ledger from Scratch

This file is for anyone who writes or edits a chapter. Readers never see it.

## Who we write for
- Developers who know basic Python (variables, functions, lists, dicts, loops).
- No accounting background.
- Many readers speak English as a second language.
- Every chapter will later become a YouTube episode, so each chapter tells one clear story.

## Language
- Short sentences. One idea per sentence. Aim for 15 words or fewer.
- Common words. "use" not "utilize", "start" not "commence", "show" not "demonstrate".
- Explain every accounting or technical word the first time it appears, in plain words, and put the word in **bold** once.
- No idioms or slang ("piece of cake", "under the hood", "ballpark"). No sarcasm.
- Use "we" for things we build together ("we create a ledger") and "you" for the reader's actions ("you can run this").
- Active voice. "Python checks the entry", not "The entry is checked".
- No em-dashes. Use a full stop or a comma.
- Prefer a small table or a list to a long paragraph when comparing things.

## Voice
- Write like a practitioner who knows large ERP systems (Oracle, PeopleSoft, SAP) and small ones (QuickBooks, Tally). Share real-world notes in neutral words ("Many finance teams...", "In a large ERP..."). Do not invent personal stories or first-person experience claims.
- Keep the old book's ideas: "read, write and understand" data; GL is the core of every ERP; techno-fundamental analysis; the devil is in the details (sub-ledger entries).

## The sample company
- All examples use **Riverbend Coffee Roasters**, a made-up company: a coffee roastery in Seattle with cafes in Seattle (SEA), Portland (PDX), Denver (DEN) and Austin (AUS), plus wholesale customers and an online store.
- Departments: D100 Roastery, D200 Cafes, D300 Wholesale, D400 Online Store, D900 Head Office.
- Chart of accounts and data come from the `erp_gl` package in `src/erp_gl`. Use it; do not invent a different chart.
- Every time a chapter generates or loads sample data, include a callout that says it is sample data:

  ::: {.callout-note title="This is sample data"}
  Riverbend Coffee Roasters is not a real company. We generate these numbers with Python (numpy and Faker) so they look like a real small business: ... Real ERP data looks the same in shape, so everything you learn here works on real data too.
  :::

  Say *how* it mimics the real world (weekends busier, payroll twice a month, etc.).

## Code
- Code should look like it was written for a real business problem, not copied from a tutorial. Use real ERP names: `journal_header`, `vendor_id`, `posting_date`, `entry_id`, invoice numbers like `INV-1042`.
- Keep each code cell short (under ~25 lines). Explain it before or after in plain words.
- Every cell must run top to bottom with `quarto render`. Use a fixed random seed.
- Use pandas for tables and matplotlib for charts. Label axes, add a title, format money with thousands separators.
- Charts: give every figure a `#| label: fig-...` and `#| fig-cap:` so it gets a number.
- Do not print huge tables. Use `.head()` or pick rows.

## Math
- Use LaTeX for every formula: inline `$...$` and display `$$ ... $$`.
- After every formula, explain each symbol in a short list, then show the same formula in Python.

## Diagrams
- Use Mermaid (```{mermaid}) for flows, entity diagrams and sequences. At least one diagram per chapter where it helps.

## Chapter shape
1. Title (`# Title {#sec-chNN}`), then a short "In this chapter" list of 3-5 things the reader will learn.
2. A real-world story or problem to start (what happens at a company).
3. The concept in plain words, with a diagram.
4. Math (if any) with LaTeX.
5. Code with sample data, charts.
6. A "Common mistakes" or "In the real world" callout where useful.
7. "Summary" (bullets) and "Try it yourself" (2-4 small exercises).
8. Optional "Words to remember" table (word | meaning).

Length: about 2,000 to 3,500 words of prose per chapter, plus code.
