# Getting these onto GitHub

Each numbered folder is its own project. The fastest legitimate way to get
these live before your interview:

## Option A — one repo per project (recommended, looks more professional)
For each folder (e.g. `02-invoice-generator`):
```bash
cd 02-invoice-generator
git init
git add .
git commit -m "Initial commit: invoice generator"
git branch -M main
git remote add origin https://github.com/<your-username>/invoice-generator.git
git push -u origin main
```
Repeat for each of the 6 folders, creating a matching empty repo on GitHub
first (github.com → New repository) for each one.

## Option B — single "portfolio" repo with subfolders
Faster if you're really pressed for time:
```bash
cd portfolio
git init
git add .
git commit -m "Portfolio: 6 full-stack projects"
git branch -M main
git remote add origin https://github.com/<your-username>/portfolio.git
git push -u origin main
```
Then set `portfolio-site/index.html` as your GitHub profile README content,
or link to it from your GitHub bio.

## Before the interview
- Read through each README and skim the code — you should be able to
  explain what each project does and why you made the choices you did.
- Run each one locally at least once so you're not caught off guard if
  they ask you to demo it live.
- Genuine but small projects you can talk through confidently beat
  impressive-looking projects you can't explain.
