# Algorithm Practice Roadmap

[Vietnamese](README.md) | **English**

The **Check Parity** exercise reads stdin and writes to stdout. The three
LeetCode problems in week 1 use LeetCode function signatures. Each problem
defines its input and output and has its own `pytest` suite. Submit
`solution.py` and `explanation.tex` in the same pull request.

| File | Contents |
| --- | --- |
| `problems/parity/problem.md` | Problem statement, constraints, and input/output format |
| `tests/parity/` | Tests that compare stdout with the expected output in `cases.json` |
| `tests/0001-two-sum/`, `tests/0217-contains-duplicate/`, `tests/0242-valid-anagram/` | Public examples, edge cases, and tests generated with a fixed seed |
| `problems/parity/solution.py` | Sample Python solution |
| `problems/parity/explanation.tex` | Approach, examples, and complexity in LaTeX |
| `roadmap.json` | Exercise list imported from Excel |

## Run Locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), Git 2.38+,
and Pandoc 3+. On Ubuntu 24.04, install Pandoc with `sudo apt install pandoc`.
`uv` uses Python 3.12 from `.python-version` and installs dependencies from
`uv.lock`. Run these commands from the repository root.

```bash
uv sync --locked
uv run --locked pytest -q
uv run --locked python -m practice.check --site-dir _site
uv run --locked python -m http.server 8000 --directory _site
```

To run one suite, use `uv run --locked pytest tests/0001-two-sum -q`.
`pytest` marks problems without a `solution.py` as `SKIPPED`. To check both
Python and LaTeX for a submission, run
`uv run --locked python -m practice.check 0001-two-sum`.

Open the [English preview](http://localhost:8000/en/) and use **VI / EN** to
switch languages. **Overview** shows completed and remaining problems, weekly
activity over the last eight weeks, and the PR log. **Problems** lets you
search and filter by status. The browser loads MathJax to display equations.

GitHub Actions records when a PR was opened in the run summary. After the PR
merges and the site deploys, Pages shows both the opening and merge times in
Vietnam time (UTC+7). The chart counts each problem in the week its recorded
PR merged. The total includes the demo and 114 LeetCode problems. Optional
review activities sit outside that total.

## Set Up GitHub

1. Create an empty GitHub repository and configure the `origin` remote.
   To try contributor attribution, first commit the project with the problem
   statements and tests on `main`.

   ```bash
   git add .github .gitignore .python-version pyproject.toml uv.lock README.md README.en.md \
     practice roadmap.json site tests problems/*/problem*.md
   git commit -m "Set up algorithm practice and Pages"
   git push -u origin main
   ```

2. In **Settings > Pages > Build and deployment > Source**, select
   **GitHub Actions**. If the first run already started, rerun
   **Submission CI and Pages** from the **Actions** tab.
3. In **Settings > General > Pull Requests**, enable **Allow squash merging**.
   After CI first runs, open **Settings > Rules > Rulesets** and configure
   `main` to require a PR, a passing **Check submissions** check, and an
   up-to-date branch before merging.
4. Create a branch for the demo submission and commit its solution and explanations.

   ```bash
   git switch -c demo/parity
   git add problems/parity/solution.py problems/parity/explanation*.tex
   git commit -m "Solve parity and explain the solution"
   ```

5. Fetch the latest base branch and run preflight. The following commands
   push and open a PR only if the proposed merge with `origin/main` passes
   every test and the explanation renders. The final command requires an
   authenticated GitHub CLI. To open the PR in the browser, run the first
   three commands and then use the GitHub interface.

   ```bash
   git fetch origin &&
   uv run --locked python -m practice.preflight origin/main &&
   git push -u origin HEAD &&
   gh pr create --base main --fill
   ```

6. Open **Checks** on the PR to see the author and test results. Once the check
   passes, choose **Squash and merge**. The workflow on `main` checks the result
   again and publishes the site. The parity exercise shows **Completed** with
   its PR author, link, opening time, and merge time.

The GitHub interface allows people to open PRs before CI runs. Preflight gates
PR creation in the command sequence above. The GitHub ruleset gates merging.
If `main` changes after preflight, GitHub checks the updated merge.

## Add Problems

Create `problems/<slug>/problem.md` and `tests/<slug>/test_<problem_name>.py`
first. For LeetCode problems, use the `solution` fixture to call the method on
`Solution` with the expected signature. Include public examples, valid edge
cases, and seeded random tests where appropriate. For stdin/stdout problems
such as parity, compare output byte for byte, including spaces and the final
line break. When the problem allows several correct answers, test the
conditions that make an answer valid.

Submit `solution.py` using the problem's interface and include
`explanation.tex`. Use LaTeX text, sections, and equations that Pandoc supports.
The workflow credits the author of the first merged PR to change both files.
Later edits retain that attribution.

For problems in the Excel roadmap, use a directory name with a LeetCode ID
padded to at least four digits followed by the LeetCode slug, such as
`0001-two-sum`. This links the submission to the existing roadmap entry.
Add `problem.en.md` and `explanation.en.tex` for English translations. The
English site labels the original Vietnamese content when a translation is
unavailable.
