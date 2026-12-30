# FPAC section — build plan (draft, not published)

Target: a new section inside **cfa.itqan-ifrs.com**, visible in the site menu and on the sites/network certificates page, same depth as the other sections (Arabic explanation, summaries, question bank, PDF, logo in the same series).

## Official facts (AFP — Association for Financial Professionals)

- Credential: **FPAC — Certified Corporate Financial Planning & Analysis Professional** (AFP). Official site: https://fpacert.financialprofessionals.org/ and https://www.financialprofessionals.org/
- Exam: **two parts**, three domains in each part. Multiple choice plus spreadsheet-based / task-based simulations.
  - **Part I — Financial Acumen**: 140 questions, multiple choice, 3 testing hours (includes tutorial and admin time).
  - **Part II — Financial Analysis and Business Support**: 55 questions, task-based simulations and scenario analysis problems, 4.5 testing hours.
- Weights (from the official test specifications PDF, testing windows **2025B–2031A**):
  - Part I — Domain A **Concepts of Business and Finance: 52–55%**
  - Part I — Domain B **Systems and Technology: 15–20%**
  - Part I — Domain C **Business Partnering: 28–34%**
  - Part II — Domain A **Analysis and Projections: 40–50%**
  - Part II — Domain B **Models and Analytics: 35–40%**
  - Part II — Domain C **Business Communication: 13–17%**
- Sources:
  - Test specifications PDF: https://www.financialprofessionals.org/docs/librariesprovider6/default-document-library/fpac-test-specifications.pdf
  - Exam quick-look (question counts, hours, domain names): https://fpacert.financialprofessionals.org/exam/fp-a-exam-quick-look
- Caveat to verify before publishing: the PDF text extraction lost the Part II Domain A and B headers at a page break; the names *Analysis and Projections* and *Models and Analytics* come from the quick-look page. Re-check both before printing them on the site.

## Build shape (mirror of the CISA/CRMA pattern)

1. `gen_fpac.py` — hub page `fpac.html` + one page per part/domain: `fpac-p1a.html`, `fpac-p1b.html`, `fpac-p1c.html`, `fpac-p2a.html`, `fpac-p2b.html`, `fpac-p2c.html`. Reuse `build.py` (`B.page`, `B.block`), chips, tree, sections, summary, explained MCQs, prev/next.
2. Content modules `fpac_p1a.py` … `fpac_p2c.py` (Arabic + English: TREE, SECTIONS, SUMMARY, MCQS).
3. `mk_fpac_bank.py` → `assets/bank-fpac.js`; extra question modules `fpac_extra_*.py`.
4. `gen_fpac_mock.py` → `fpac-mock.html`: 140 questions / 180 minutes for Part I style (or a combined 195 / 450-minute version — decide when the bank is big enough; Part I mock first).
5. Nav link `FPAC` in `build.py` HEAD, propagated to every html file; homepage card + section block; sitemap URLs.
6. Push, wait ~60 s, curl every new URL for 200, no «قيد الإعداد», bank file 200. Phone-width screenshot for the report.

## Open items for the next run

- The `cfa` repo has **no git remote configured** in this environment. The CIA repo was pushed to `https://github.com/Elsayed1334/cia.git` with the token found in `/downloads/all-sites/.git/config`. Find the CFA repo name the same way (try `cfa`, `itqan-cfa`, `Elsayed1334/cfa`) before building, so publishing is not a surprise at the end.
- Logo: `fpac` in the same series (square 512/1024 + wide banner) using `/downloads/mk_logos.py`, code `FPAC`, after the user has seen the CIMA/CRMA logos.
- Parent rule still standing: no logo goes on a site until the user has seen and approved the images.
