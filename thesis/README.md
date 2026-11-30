# MPhil Cybersecurity Thesis (KNUST): working files

**Candidate's thesis:** *Dual-Stream Prompt Injection Detection for LLM Gateways: Fusing Telemetry Anomaly Detection with Semantic Intent Classification under Realistic Prevalence* (John Agyin, supervisor Prof. F. Twum).
**Base paper:** Alshammari & Alsaleh (2026), *Electronics* 15, 2242.

| File | Contents | Status |
|---|---|---|
| `Base_Paper_Review_for_Prof_Twum.md` | Base paper review in Prof. F. Twum's 12-item format, ending at item 12 as his template does | **Current; to send to supervisor** |
| `KNUST_Guide_Compliance_and_Additions.md` | Check against the KNUST SGS thesis guide (June 2016) and MPhil marking scheme; draft title page, declaration, 349-word abstract, propositions, theoretical/conceptual framework, research philosophy, sampling section | **Current** |
| `KNUST_Thesis_Template.docx` | Word template: Times New Roman 12, 1.5 spacing, justified, A4, 2.5 cm margins with 4 cm binding margin, centred page numbers, chapters start on a new page | Use for the final thesis |
| `Examiner_Style_Review_of_Dual_Stream_Thesis.md` | Pre-submission review of the 58-page thesis: verified numbers, 4 critical, 8 major and 12 minor issues, viva questions, priority order | **Current; start here** |
| `00_Base_Paper_Critical_Review_and_Gaps.md` | Independent critique of the base paper | Reference; largely consistent with thesis §2.5 |
| `Chapter_2_Literature_Review.md` | Earlier literature-review draft | **Superseded as a chapter**; use as source material to expand thesis Chapter 2 (multi-turn attacks, alert fatigue, MITRE ATLAS, Ghana context) |
| `Chapter_1_Introduction.md`, `Preliminaries.md`, `Chapters_3_4_5_Skeleton.md` | Drafts written before the thesis was shared | **Superseded** by the candidate's own thesis |
| `References.md` | APA reference list for the earlier drafts | Reference only; verify before reuse |

Rebuild Word files: `bash build.sh`

Check any Markdown chapter against the writing-style rules (sentence length, banned words, -ly words, semicolons, em dashes, paragraph length): `python3 tools/stylecheck.py <file.md>`
