# Corrigendum request — Appendix B scoring model

> **Outcome (December 2026).** This correction went to IGI Global as part of the combined letter
> and was accepted. The chapter page now shows a correction notice dated December 3, 2026:
> [Aligned Minds, Efficient Machines](https://www.igi-global.com/chapter/aligned-minds-efficient-machines/395140). This file is kept as the record of the request.

> **Superseded.** The chapter this corrects also needs its STAC V1 account corrected (tracked in
> [iLevyTate/stac](https://github.com/iLevyTate/stac)). Both corrections target the same chapter
> DOI, so they go as one letter: `docs/corrigendum-combined.md` in that repository, which carries
> this file's Part II and reference-list items verbatim and is signed under the chapter byline.
> That letter cannot be sent until this repository's 2.0.0 release is deposited on Zenodo, since
> the concept DOI below currently resolves to 1.1.0 and the uncorrected scoring. This file is kept
> as the source it was merged from.

> **Draft for the author to send.** Fill the bracketed fields, attach `Appendix-B-Scoring-v2.0.md`
> (or a PDF rendering of it), and send to the volume editors / publisher's production contact.
> Nothing here is submitted automatically.

---

**To:** [Volume editor(s) / Publisher production contact]
**From:** L. Tate
**Date:** [date]
**Re:** Corrigendum — Appendix B of "Aligned Minds, Efficient Machines: Integrating Neuromorphic
Computing for Personalized AI" [volume / chapter number / DOI]

Dear [Editor],

I am writing to request a corrigendum for the chapter cited above. After publication I identified
errors in **Appendix B (the SCANAQ scoring breakdown)**. They affect how questionnaire responses are
turned into profiles; they do **not** affect the body of the chapter, its claims, its figures, or
**Appendix A** (the questionnaire instrument itself — item text, item counts, and response scales are
unchanged and correct).

I have prepared a corrected Appendix B, attached. I would be grateful if it could be issued as a
corrigendum and, where the publication format allows, substituted for the original appendix in the
online version.

## What is wrong, and why it matters

Appendix B specifies how each section is scored and labelled. In four of the eight sections the
specification is incorrect, such that a reader following it would assign profiles that are backwards
or undefined:

1. **Section A (Executive Functioning) — inverted interpretation.** All eight items are worded as
   difficulties on a 1 = Never / 3 = Often scale, so the lowest total (8) reflects the *fewest*
   difficulties. The published table labels the low range (8–13) as "Difficulty initiating and
   planning tasks" and the high range (14–24) as "Strong working memory" — the reverse of the items'
   direction.

2. **Section C (Impulsivity) — inverted interpretation.** The same error: the minimum score range
   (6–12) is labelled "High Motor Impulsivity… Acts impulsively," although 6 is the least impulsive
   score attainable.

3. **Section B (Emotion Regulation) — two constructs summed into one.** Cognitive reappraisal
   (Q9–Q10) and expressive suppression (Q11–Q12) are distinct strategies, but the published table
   sums them into a single total and reads a two-dimensional label from it. As a result two of the
   four profiles are unreachable, and opposite response patterns receive the same label — for
   example, maximum reappraisal with minimum suppression (14 + 2 = 16) and its exact opposite
   (2 + 14 = 16) both total 16 and both map to "Low Reappraisal, High Suppression." The corrected
   version scores the two strategies separately.

4. **Section E (Decision-Making Style) — undefined for tied responses.** The rule selects "the single
   highest-scoring item" among Q22–Q26, but specifies nothing for ties. Of the 3,125 possible
   response patterns, 43.4% contain a tie for the maximum and are therefore undefined. The corrected
   version adds a co-dominant-style rule and an all-equal case.

Two further sections produce **incorrect totals** (though the band labels were unaffected in the
published version):

5. **Sections G (Perceived Stress) and H (Empathy) — reverse-keyed items summed raw.** Q32 (a
   positively-worded item in the stress section) and Q35 (a reverse-worded item in the empathy
   section) run opposite to their sections' direction and must be transformed (`6 − raw`) before
   summing. The published Global Note ("scores are summed within each section") shows they were
   summed raw, shifting those section totals by up to 4 points.

The corrected Appendix B also separates the Fantasy item (Q36) from the empathy total — it measures
imaginative transportation into fiction rather than empathy — and adds an explicit missing-data rule.
A complete list is in the *Summary of corrections* at the end of the attached file.

## Effect on results already produced

Any profile generated with the published Appendix B should be **recomputed from the raw item
responses** using the corrected scoring. The old profile codes cannot be mechanically converted,
because in the affected sections the underlying subscale values were never computed. Where only a
profile code was retained (without the raw responses), it cannot be migrated.

## Authoritative version and reference-list corrections

The corrected scoring model is maintained openly in the SCAN-Resources repository, archived on Zenodo
under concept DOI [10.5281/zenodo.14053202](https://doi.org/10.5281/zenodo.14053202), with a full
changelog of the corrections. The attached appendix is a publication-ready extract of it.

While preparing this request I also noticed three reference-list issues that could be corrected in the
same pass:

- The entry for the SCAN-Resources deposit (Tate, 2024c) gives a **truncated DOI** —
  `10.5281/zenodo.140532`, which does not resolve. The correct DOI is **10.5281/zenodo.14053202**.
- **Ostrau et al. (2022)** is cited in the text six times, including in the Abstract, but has **no
  entry in the reference list**, so readers cannot locate it.
- **Tate (2025a)** and **Tate (2025b)** are listed as two distinct works (STAC V1 and V2) but carry
  the **identical DOI** `10.5281/zenodo.15867066`; one of the two appears to need its own.

Please let me know what you need from me to proceed, and whether there is a preferred format for the
replacement appendix.

Thank you for your help.

Kind regards,
L. Tate

---

**Attachment:** `Appendix-B-Scoring-v2.0.md` — corrected Appendix B (render to PDF if the publisher
requires it; the file carries no author metadata).
