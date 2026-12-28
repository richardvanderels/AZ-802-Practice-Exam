# AZ-802 Practice Exam

500 practice questions for Microsoft exam **AZ-802: Administering Windows Server**,
spread over all 115 objectives in the official
[study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802),
weighted by domain, at three difficulty levels. Original questions, not exam dumps.
Unofficial: not affiliated with or endorsed by Microsoft.

Open `docs/index.html` in a browser, or host it on GitHub Pages:

1. Push this folder to a GitHub repository.
2. Repository **Settings** -> **Pages** -> Source: *Deploy from a branch*,
   branch `main`, folder `/docs`.
3. Open `https://<your-user>.github.io/<repo>/`.

Progress is stored in your browser (localStorage), per device.

Modes: practice (feedback per question), exam (feedback at the end), and exam
simulation: 50 questions weighted by domain, 100 minutes, no hints, mark for
review and a review screen. Multi-part questions earn partial credit.

## Known gaps

These questions are original and were checked against Microsoft Learn, but not
every fact was verified. Review them before you rely on them:

- **Monitoring agent (7.1.3):** the questions now say the Microsoft Monitoring Agent
  was retired on 2024-08-31 and that Azure Monitor Agent replaces it. Some Learn
  pages for Windows Admin Center still describe MMA, and how current WAC Setup
  installs the agent is unconfirmed. The default cluster alert conditions were
  removed because they came from an older page.
- **Unverified names:** `SSH Direct` (hvc.exe) for Linux guests (3.1.2) was not
  found on Learn, so Linux guests are covered with PowerShell over SSH instead.
  The iSCSI Target Server feature name (5.3.9) was not confirmed. The `RDMA` claim
  for LBFO teams (5.3.6) rests on Azure Local documentation.
- **Distractors from general knowledge:** some wrong choices were not looked up on
  Learn, for example `Initialize-Disk`, `Clear-Disk -RemoveData`,
  `Optimize-Volume -Defrag`, `Get-NetTCPConnection`, the DISM log location (7.2),
  Cryptographic Operators, Nano Server and Essentials (6.2), LSA protection and
  AppLocker scope (6.1), passive file screens and SMB Direct on UDP 4791 (5.2, 4.2).
- **Archived sources:** some RODC questions (1.1.4-04, -05, -06, -08) are still cited
  to archived Windows Server 2008 pages, because no current Learn page was found for
  prepopulation, stolen-RODC handling, or per-RODC krbtgt.
- **Review depth:** the groups were written and checked by separate passes. No
  independent second reviewer read the whole bank, and the conversion and
  verification passes in `CONVERT.md` and `VERIFY.md` were not run.
- **Format:** the explanation length target (150-350 characters) is not met in every
  question. The validator accepts shorter explanations.
- **Similar questions:** `similar.py` flags a few topical overlaps, such as
  7.1.1 and 7.2.5. These are not duplicates, but they share some wording.

## A base for other exams

This project is a starting point for other Microsoft certifications. The app, the
validator, the briefs and the skills are exam-neutral. Everything exam-specific sits
in `objectives.py` (`EXAM`, `EXAM_TITLE`, `STUDY_GUIDE`, `DOMAINS`, `GROUPS`,
`OVERRIDE`, `TOTAL`). Change those, rewrite the audience paragraph in `BRIEF.md`, empty
`data/`, and let Claude Code write the questions per objective group.

`/cert-quiz exam=AZ-802 count=5` writes a few extra questions in chat with the item
creator skill in `.claude/skills/ms-cert-item-creator`.

## Editing questions

Questions live in `data/<group>.json`, case studies in `data/cases_*.json`.
Format examples for each type: `examples/`. Writing briefs: `BRIEF.md`,
`DISTRACTORS.md`, `CONVERT.md`, `VERIFY.md`. After a change:

```
python validate.py   # coverage, counts, style checks
python similar.py    # look-alike questions across objectives
python build.py      # regenerates docs/index.html
```
