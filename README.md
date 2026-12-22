# General Ledger from Scratch

## **[eBook](https://amitxshukla.github.io/GeneralLedger/)** | **[Download the PDF](https://github.com/user-attachments/files/36729853/General-Ledger-from-Scratch.pdf)**
<br/>

> **About this edition (version 2.0)**
>
> This book is a revised edition of my earlier General Ledger book, which was written in Julia in 2023. The original book and code are at https://github.com/AmitXShukla/GeneralLedger/tree/v1-julia.
>
> Version 2.0 is rewritten in Python. It keeps the core ideas of the first edition and adds new topics that reflect how far AI has come since then, such as transformers, large language models and graph analytics.
<br/>
Part of the **ERP from Scratch** series ([General ledger](https://amitxshukla.github.io/GeneralLedger/), [Procure to pay](https://amitxshukla.github.io/P2P/), [E-commerce](https://amitxshukla.github.io/ecommerce/), [AI agents](https://amitxshukla.github.io/erpagents/)): build a working general ledger in Python,
then use statistics and machine learning on ledger data. 42 chapters in five parts.

The book is written in simple English for developers who know basic Python
and have no accounting background. Every chapter is also a YouTube episode.

## What is in this repository

| Folder / file | What it holds |
|---------------|---------------|
| `book/` | The chapters, as Quarto files (`.qmd`): text, math, diagrams and Python code |
| `book/_quarto.yml` | Book settings: title, chapter list, website theme |
| `book/STYLE.md` | Writing style guide for the chapters |
| `src/erp_gl/` | The Python package we build in the book (accounts, journals, ledger, sub-ledgers, SQLite and Postgres storage, statements, currencies, sample data) |
| `tests/` | Automatic checks for `erp_gl` (run with `pytest`) |
| `pyproject.toml` | Package name and dependencies |
| `requirements.txt` | Tools for running the chapters (Jupyter, pytest) |
| `.github/workflows/publish-book.yml` | Builds the book website and publishes it to the `gh-pages` branch |

All company data in the book (Riverbend Coffee Roasters) is sample data,
generated with numpy and Faker. It is not a real company.

## Run it on your computer

You need Python 3.10 or newer and [Quarto](https://quarto.org/docs/get-started/) 1.6 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .
pip install -r requirements.txt

pytest -q                          # check the package
quarto preview book                # open the book in your browser, live reload
quarto render book --to html       # or build the website into book/_book/
```

Chapters 12 and later use a database. By default they use a SQLite file,
so nothing else is needed. To run them on Postgres, start a server (for
example `docker run --name gl-postgres -e POSTGRES_USER=gl -e POSTGRES_PASSWORD=gl -e POSTGRES_DB=riverbend -p 5432:5432 -d postgres:16`)
and set `GL_DATABASE_URL=postgresql+psycopg://gl:gl@localhost:5432/riverbend`
before you render. The GitHub workflow does this for you with a Postgres service.

## Publish the website with GitHub Pages

The workflow in `.github/workflows/publish-book.yml` runs on every push to
`main`. It installs the package, runs the tests, starts a Postgres server, renders the book and pushes
the website to the `gh-pages` branch.

One-time setup in the GitHub repository:

1. **Settings > Actions > General > Workflow permissions**: choose
   "Read and write permissions" and save.
2. Push to `main` (or run the workflow by hand from the **Actions** tab).
   The first run creates the `gh-pages` branch.
3. **Settings > Pages > Build and deployment**: Source "Deploy from a branch",
   branch `gh-pages`, folder `/ (root)`. Save.

The site then appears at https://amitxshukla.github.io/GeneralLedger/.

## Contents

**Part 1: Accounting and ERP basics**

1. What an ERP is, and why the ledger sits at its core
2. Reading a company's finances
3. Setting up Python
4. Double-entry bookkeeping in plain Python
5. The chart of accounts and ledger dimensions
6. GL processes: journals, templates, uploads and allocations
7. The GL data model
8. Journal entries and the rule that debits equal credits
9. Storing the ledger in SQLite
10. Periods, trial balance and closing

**Part 2: Building the ledger**

11. Sub-ledgers and source documents
12. Moving the ledger from SQLite to Postgres with SQLAlchemy
13. Loading data: CSV, Excel, web pages and ERP extracts
14. ELT vs ETL
15. Generating a synthetic company's data
16. Financial statements
17. Multiple currencies and business units

**Part 3: Analytics and visualization**

18. Self-service analytics
19. Interactive dashboards (sliders and filters that work on the website)
20. Operational dashboards

**Part 4: Math foundations for ML4GL**

21. What machine learning is
22. Finance data
23. Probability: sample space, axioms and consequences
24. Joint, marginal and conditional probability, and Bayes' theorem
25. Counting: permutations and combinations
26. Probability distribution functions: PMF, PDF and CDF
27. Descriptive statistics
28. Moments, skewness, kurtosis, entropy and quantiles
29. Discrete and continuous distributions
30. The central limit theorem
31. Hypothesis tests and p-values on ledger data
32. Real-time ledger analytics with streaming statistics
33. Derivatives, gradients, Jacobians, Hessians and automatic differentiation
34. Taylor series and Fourier transforms
35. Optimization: loss functions, gradient descent and linear regression

**Part 5: ML for GL**

36. Time series: forecasting balances, statements and spend
37. Anomaly detection in journal entries
38. Neural networks
39. Training and predicting with deep learning on GL data
40. NLP for GL
41. Transformers and LLMs for finance text
42. Graph analytics in Neo4j

**Appendix:** the same ledger in Julia
