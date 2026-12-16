# Changelog

All notable changes to this repository are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

This repository carries **two independent version streams**:

- **`instrument_version`** — SCANAQ item text, item count, response scales, section order
- **`scoring_model_version`** — the scoring and profile specification

A change to either can invalidate previously collected data, so they are tracked separately.
Every scored output should record both.

### Version bump rules

| Level | Meaning |
|---|---|
| **MAJOR** | Could change the profile assigned to an *unchanged* response set — thresholds, keying, subscale composition, code identity |
| **MINOR** | Adds outputs without changing existing ones |
| **PATCH** | Wording, typos, formatting; no computational effect |

---

## [Unreleased]

### Changed

- Documentation now points to the published correction notice for the IGI Global chapter
  [Aligned Minds, Efficient Machines](https://www.igi-global.com/chapter/aligned-minds-efficient-machines/395140) (DOI 10.4018/979-8-3373-5702-7.ch005), dated
  December 3, 2026: `README.md`, `Forms/ARCHIVE.md` and `Corrections/corrigendum-appendix-B.md`.
  No change to the instrument or the scoring model.

## [2.1.1] — 2026-10-13

Instrument version: **2.1.0** (unchanged) · Scoring model: **2.0.0** (unchanged)

### Removed

- **The Appendix A PDF** (`Forms/Synthetic Cognitive Augmentation Network Alignment Questionnaire
  (SCANAQ).pdf`, instrument 1.0.0). Its Section A tracks the BRIEF-A, whose publisher does not permit
  reproduction of its items, and every release since 1.1.0 had been redistributing it. The archived
  copy stays in the 1.1.0 Zenodo version and in git history. See `Forms/ARCHIVE.md`.
- **`scripts/purge-pdf-metadata-from-history.sh`.** The history rewrite it prepared will not be run:
  the Zenodo 1.1.0 copies cannot be edited, so the metadata would stay reachable, and the
  correspondence with both publishers already carries the author's legal name. Decision recorded in
  `Forms/ARCHIVE.md`.

### Changed

- The metadata guards in `.github/workflows/validate.yml` and `release.yml` now expect one archived
  PDF, not two.

## [2.1.0] — 2026-09-16

Instrument version: **2.0.0 → 2.1.0** (MINOR) · Scoring model: **2.0.0** (unchanged)

Released 2026-09-20 as GitHub release `2.1.0` from commit f5eada7 and deposited on Zenodo as
version DOI [10.5281/zenodo.22865240](https://doi.org/10.5281/zenodo.22865240) (concept DOI
10.5281/zenodo.14053202).

### Changed

- **Section A (Executive Functioning) reworded again**, into plainer language. The 2.0.0 items had
  been written to stay clear of the BRIEF-A's text and read like it. The eight 2.1.0 items measure the
  same eight constructs (initiating, working memory, emotional control, self-monitoring, shifting,
  planning, organizing tasks, organizing materials) on the same 1 Never / 2 Sometimes / 3 Often
  scale, and are the wording the author has asked IGI Global to substitute into Appendix A of the
  published chapter (DOI 10.4018/979-8-3373-5702-7.ch005), whose printed Section A tracks the BRIEF-A
  closely. Item text changed, so responses collected under 2.0.0 and 2.1.0 are not interchangeable
  for Section A; scoring is identical under both.
- The Section A content pointers in both scoring documents restate the new wording.
- `PROVENANCE.md` gained a *Reuse terms, verified 2026-09-16* section: every source scale's terms
  checked against its owner's own statement. Six free with citation, GDMS grey, BRIEF-A not free.

### Unchanged

- Scoring model 2.0.0, `scripts/score_scanaq.py` logic, Sections B to H, item count, response scales.

## [2.0.0] — 2026-09-07

Instrument version: **1.0.0 → 2.0.0** (MAJOR) · Scoring model: **1.0.0 → 2.0.0** (MAJOR)

Released 2026-09-07 as GitHub release `2.0.0` from commit 2155c39 and deposited on Zenodo as
version DOI [10.5281/zenodo.22598618](https://doi.org/10.5281/zenodo.22598618) (concept DOI
10.5281/zenodo.14053202). The tree that shipped carries both halves of this entry: the
instrument rework merged in PR #5, and the scoring-model corrections drafted on 2026-07-25 that
had been waiting on a release. The release notes on GitHub were extracted from the scoring-model
half alone and do not mention the instrument rework; this changelog is the record.

### Instrument rework

#### Changed

- **Sections A (Executive Functioning) and D (Risk Propensity) reworded** to remove reproduced
  source-instrument text. Their items were independently rewritten to measure the same constructs —
  the BRIEF family (PAR Inc.) and the GRiPS respectively — so no third-party item text is reproduced
  in the live instrument. Item count, response scales, section order, and the scoring model are
  unchanged, so `scripts/score_scanaq.py` and every band still apply; only the item wording changed.
  This is a MAJOR instrument change: it invalidates comparability with instrument 1.0.0 responses.
  The reworded items do **not** carry the source instruments' validation, and rewording is a
  good-faith non-infringing remedy, not a substitute for legal review (BRIEF/PAR especially). The
  archived Appendix A PDF is untouched — it remains the published 1.0.0 record.
- `PROVENANCE.md` and `NOTICE.md` updated: Sections A and D are now original wording (construct basis
  cited), no longer reproductions; the remaining sections stay reproduced-or-adapted and unverified.

#### Added

- `.zenodo.json` — controls the metadata of the Zenodo record minted on the next GitHub release
  (author "Levy Tate", title, description, license, concept-DOI link), so the deposit is not left to
  Zenodo's auto-detection.

### Scoring-model corrections (drafted 2026-07-25)

### Effect on previously scored data

**Any response set scored under model 1.0.0 must be rescored from raw item responses.** Profile
codes cannot be mechanically converted, and no conversion function is provided — offering one would
imply a valid conversion exists.

| Section | Convertible? |
|---|---|
| Executive Functioning, Impulsivity | **No** — v1 bands ran opposite to the items' direction |
| Emotion Regulation, Empathy | **No** — v1 derived two-dimensional labels from single sums, and summed reverse-keyed items raw |
| Perceived Stress | **No** — bands unchanged, but Q32 was summed raw, so totals were wrong by up to 4 points |
| Decision-Making | **Partial** — relabels cleanly only where v1 had a unique winner; v1 had no tie rule |
| Risk Propensity, Self-Efficacy | **Yes** — direct relabel, bands unchanged |

If you hold profile codes without the underlying raw responses, they cannot be migrated. Going
forward, `raw_responses` is a mandatory field on every scored record.

### Fixed

- **Executive Functioning polarity was inverted.** All eight items are deficit-worded on a
  1 = Never / 3 = Often scale, so 8 is the *least*-impaired score. Model 1.0.0 labelled 8–13
  "Difficulty initiating and planning tasks" and 14–24 "Strong working memory".
- **Impulsivity polarity was inverted.** 6 — the least impulsive score attainable — was labelled
  "High Motor Impulsivity… Acts impulsively".
- **Emotion Regulation conflated two opposed constructs.** Reappraisal (Q9–10) and suppression
  (Q11–12) were summed into one total, making the section's own labels unreachable: maximum
  reappraisal with minimum suppression (14 + 2 = 16) and its exact opposite (2 + 14 = 16) both
  scored 16 and both received "Low Reappraisal, High Suppression". Now scored as two subscales,
  yielding a genuine 2 × 2 in which two previously unrepresentable profiles are reachable.
- **Q32 and Q35 were summed raw despite being reverse-keyed** in their source instruments. Model
  1.0.0's global note ("scores are summed within each section") confirms this was systematic.
  Both are now transformed as `6 − raw` before summing.
- **Two-dimensional labels derived from one-dimensional sums.** "High Inhibition, Low Planning" and
  "High Attentional, Low Motor" cannot be recovered from a total at any threshold. Now computed from
  subscales, or removed.
- **Empathy section claimed a construct it does not measure.** No item measures personal distress;
  the claim has been removed from the questionnaire.
- **Decision-Making Style had no tie-break rule.** Of the 3,125 possible response patterns for
  Q22–26, only 56.6% have a unique highest item — the remaining 43.4% were undefined. Ties now
  produce co-dominant style sets, and an all-equal response produces `DM-UNDIFF`.
- **No missing-data rule existed** although the questionnaire explicitly permits skipping items.
  Subscales with an unanswered item are now reported as `not_scored`; there is no proration or
  imputation.
- **Band boundaries were asserted rather than derived.** Executive Functioning, Emotion Regulation,
  and Impulsivity thresholds were all asymmetric and unexplained. Boundaries are now placed at named
  scale anchors under a stated rule, so a future threshold either satisfies the rule or is a bug.
- **`4A`/`4B` inverted the A/B convention** used by every other code family.
- **"Executive Function" / "Executive Functioning"** naming inconsistency between the scoring file
  and the questionnaire.

### Changed

- Profile codes replaced with a self-describing namespace (`EF-MOD`, `ER-RH-SL`, `IMP-MOT`,
  `DM-RAT+DM-AVO`, …). Reusing `1A`–`8B` with corrected meanings would have failed *silently* —
  a stored code would give no way to tell which model assigned it.
- The scoring file's three redundant representations collapsed into one canonical per-section view.
  A single threshold change previously required four to six edits, and the representations had
  already diverged.
- Suggestion text from the archived Appendix B — richer than the markdown's — carried forward
  rather than discarded.
- **All five datasets regenerated** against their role specifications, and every split rebalanced
  to ≈80/20 — 19.5–20% validation, from a previous ~40–50%. The corpus now passes `--strict` with
  zero warnings — no near-duplicates and no type-token ratio below threshold, in any file.

  | Region | Records | What changed |
  |---|---|---|
  | DLPFC | 112 | Type-token ratio 0.106 → 0.285 training, 0.094 → 0.466 validation; most common opening trigram fell from 27% of responses to ~1% |
  | ACC | 149 | Content exercising conflict monitoring, error detection, or performance regulation rose from 17% to 82% training and 11% to 76% validation; prioritization-only content fell from 53% to 2% |
  | vmPFC | 105 | Risk evaluation 18% → 48% training and 24% → 62% validation; emotional regulation fell in exchange (64% → 40%, 72% → 33%), narrowing the spread across its three functions from ~47 points to ~26 |
  | mPFC | 133 | Rebuilt around mentalizing: 52% → 83% of responses reason about another person's beliefs, intent, or values |
  | OFC | 128 | Rebuilt around option comparison: 30% → 66% of responses evaluate trade-offs, expected value, or predicted outcomes |

  **mPFC and OFC had collapsed into each other** — the original failure. Their profiles are now
  clearly distinct: mPFC 83% mentalizing against 14% trade-off content, OFC 66% trade-off against
  35% mentalizing.

  **The corpus shrank from 790 records to 627**, concentrated in mPFC (191 → 133) and OFC
  (199 → 128), where much of the original content was near-duplicate phrasing or belonged to the
  other region. Validation sets are 21–29 records — the right ratio, but thin in absolute terms.

- Every agent's system prompt realigned to the role specification in
  `Forms/PFC Agent Training Data Generation Prompt.md`. None of the ten files had matched it, and
  four of five agents claimed "emotional regulation" — a function the specification assigns to
  vmPFC alone.
- **vmPFC: five mental-health-referral records added** (training 84 → 88, validation 21 → 22; corpus
  627 → 632). On prompts signalling sustained or escalating distress — persistent low mood, worsening
  panic, escalating use of alcohol to cope — the agent now models pointing toward professional
  support, a coverage gap a content audit found in the regenerated set. Calibrated to avoid
  prescribing therapy for ordinary stress, which would be its own failure mode.

### Added

- `PROVENANCE.md` — SCANAQ items appear to derive from seven established instruments (BRIEF-family,
  ERQ, BIS-11, GDMS, GSE, PSS, IRI), none previously cited. **These attributions are unverified**
  and must be confirmed against the source publications.
- `NOTICE.md` — scopes the MIT grant to original content, disclaiming third-party item text.
- `CITATION.cff`, `Forms/ARCHIVE.md`, this changelog.
- Version header on the CAUSE survey, which is versioned independently of the SCANAQ.
- `scripts/score_scanaq.py` — executable reference implementation of scoring model 2.0.0, with the
  specification's worked example as a self-test.
- `scripts/validate_datasets.py` — re-runnable checks for every dataset invariant.
- `scripts/purge-pdf-metadata-from-history.sh` — prepared, not executed. Removes the appendix PDF
  blobs carrying the author's legal name from git history. Dry-runs by default and stops short of
  pushing, since rewriting published history forces every clone holder to re-clone.
- `.github/workflows/validate.yml` — runs both scripts plus a raw-byte check that the appendix PDFs
  have not regained identifying metadata, on every push and pull request.
- `Forms/Appendix-B-Scoring-v2.0.md` — a publication-ready corrected Appendix B, and
  `Corrections/corrigendum-appendix-B.md` — a draft corrigendum request for the published chapter,
  whose Appendix B documents the incorrect scoring model 1.0.0.

### Security

- Identifying metadata removed from both appendix PDFs. They carried the author's legal name in the
  `/Info` dictionary and the XMP `dc:creator` field, defeating the publication pseudonym used for
  blind peer review, along with a SharePoint content-type GUID. Page content is unchanged.
  **Not yet addressed:** the original blobs remain readable in commit `536b5f9`, and the Zenodo
  archive still holds the un-stripped files.
  *Resolved 2026-09-27 by decision, not by rewrite:* history will not be rewritten, since the
  Zenodo copies cannot be edited. See 2.1.1 and `Forms/ARCHIVE.md`.

---

## [1.0.0] — 2025-07-31

Instrument version **1.0.0** · Scoring model **1.0.0** (assigned retroactively)

The state published as Appendix A and Appendix B and archived under the Zenodo DOI. Contains the
scoring defects listed above. Preserved as the published record — see `Forms/ARCHIVE.md`.
