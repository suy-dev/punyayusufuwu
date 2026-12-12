# Muhammad Yusuf — Structural Engineering & QC Portfolio

Civil/structural engineer and QC inspector. I design and check RC, steel and temporary works, and I run document-gated QC on site: ITPs with numeric, clause-referenced criteria, SOR → NCR escalation, and technical justifications that tie every deviation to a governing standard.

**[suy-dev.github.io/punyayusufuwu](https://suy-dev.github.io/punyayusufuwu/)** · [SteelCalc.id](https://steelcalc.id) · `[TBC: LinkedIn]` · `[TBC: CV PDF link]`

---

## At a glance

| | |
|---|---|
| Education | MEng Civil (Structural/Geotechnical), Universiti Teknologi Malaysia · BEng Civil, Universitas Trisakti |
| Certification | SKK BNSP Ahli Muda Teknik Bangunan Gedung |
| Roles | QC Inspector (EPC, 150 kV GIS substation) · structural/site engineer · third-party QC/QA (public facilities, DKI Jakarta) · site engineer (West Kalimantan) `[TBC: titles and dates]` |
| Design codes | SNI 2847:2019 · SNI 1729:2020 / AISC 360-16 · SNI 1727:2020 · SNI 1725:2016 · SNI 8460:2017 · ASCE 7-16 · ACI 318-19 · Eurocode 2/3 |
| QC codes | AISC 303-16 · AWS D1.1:2020 · ISO 898-1 · ASTM D4945/D5882 · FIDIC 2017 |
| Software | STAAD.Pro · ETABS · SAP2000 · ABAQUS · AutoCAD · Primavera P6 · Python (pandas, scikit-learn, openpyxl) |

## Selected work

**QC workflow** — Authored bilingual ITPs and field testing plans for pile caps/pedestals, tie beams and GIS foundations, anchor bolts, cable trenches, HDD/joint pits and access roads. Criteria are numeric with clause references; gaps in method statements are flagged `(RFI)`, not invented.

**Current inspection scope** — four subcontractors on a 150 kV GIS substation: cable sealing end steel structures, joint pits and box culvert manholes (two underground cable contractors); rigid pavement, cable trench and oil pit pre-pour, precast MRIR and compressive test monitoring (CSA contractor); elevation, plumbness, bolt torque and coating repair SORs (steel erector). Alongside: HDD rig stopper and foundation, and a cable drum support structure, in STAAD.Pro + Excel.

**QC findings** — Anchor rod spacing +20 mm vs. ±3 mm (AISC 303-16 §7.5.1(a), 6.7× over); positional deviation checked as e = √(ΔX² + ΔY²), not per axis. Anchor rod elongation below the 22 % class 4.6 minimum (ISO 898-1) on all 6 specimens. Pile-head cold joint stopped as a hard hold before pile cap concreting.

**Structural calculations** — RC slab bridge, precast box culvert, temporary shoring for joint and HDD pits, HDD machine platforms, CSE tower foundation, data-centre pipe supports and chiller pipe pedestal (accepted with notes), ceiling seismic bracing.

**Technical justification** — Waterproof concrete accepted against the 50 mm DIN 1048 penetration limit (max 49 mm on 3 specimens) when the datasheet 22 mm value was not met; as-installed pedestal justified by proof load test per ACI 318-19 Ch. 27.

**Browser tools** — [QC Butuh Ini](https://suy-dev.github.io/gayaqcnyasuy/) (field QC acceptance checks) · [Survey Point Viewer](https://suy-dev.github.io/topoosuy/) (TIN, road slope, layer thickness) · [GeoCalc](https://suy-dev.github.io/tanahsuy/) (bearing capacity, slope stability, settlement) · [SolidCalc FEM 3D](https://suy-dev.github.io/FEAsuy/) (3D solid FEM, Abaqus .inp export).

**Web design** — templates for architecture studios ([Vertex](https://suy-dev.github.io/vertex/), [Habitus](https://suy-dev.github.io/cala/), [Forma Brutale](https://suy-dev.github.io/Brutalist/)) and learning platforms ([Luminary](https://suy-dev.github.io/luminary/), [SkillUp](https://suy-dev.github.io/skillup/), [Grove](https://suy-dev.github.io/grove/), [Meridian](https://suy-dev.github.io/Meridian/), [LearnForge](https://suy-dev.github.io/learnforge/)).

Full write-up with numbers and clauses: **[HIGHLIGHTS.md](./HIGHLIGHTS.md)**

## Index

<!-- INDEX:START -->
| # | Section | What's inside | Standards | Status | Updated |
|---|---|---|---|---|---|
| 01 | [QC Workflow & Inspection Documents](./01-qc-workflow/) | ITPs, field inspection/testing plans, SOR/NCR forms and checklists for CSA, structural steel, UGC and road works | SNI 2847:2019, AISC 303-16, AWS D1.1:2020, ISO 898-1, FIDIC 2017 | active | 2026-12-11 |
| 02 | [Structural Calculation Notes](./02-structural-calculations/) | RC, steel, temporary works and foundation calculation notes with STAAD.Pro/ETABS models | SNI 2847:2019, SNI 1729:2020 / AISC 360-16, SNI 1725:2016, SNI 1727:2020, SNI 8460:2017, ASCE 7-16, ACI 318-19 | active | 2026-12-11 |
| 03 | [Technical Justifications](./03-technical-justifications/) | Justeks and NCR responses where test results or as-built conditions deviate from spec, each tied to a governing criterion | DIN 1048, ACI 318-19 Ch. 27, AISC 303-16, SNI 2847:2019 | active | 2026-12-11 |
| 04 | [Engineering Tools](./04-engineering-tools/) | Four live browser tools (QC reference, survey viewer, GeoCalc, SolidCalc FEM 3D), SteelCalc.id, design workbooks and STAAD/SAP2000 automation | SNI 2847:2019, SNI 1729:2020 / AISC 360-16, AISC 303-16, SNI 8460:2017 | active | 2026-12-11 |
| 05 | [Research](./05-research/) | TBM penetration rate prediction with ML (SVR, RF, XGBoost, CatBoost) validated by ABAQUS FEA | n/a | published | 2026-12-11 |
<!-- INDEX:END -->

## Repository layout

```
.
├── index.html                     ← landing page (served at suy-dev.github.io/punyayusufuwu)
├── README.md                      ← this index (table is generated)
├── HIGHLIGHTS.md                  ← detailed QC / calc / justification write-up
├── 01-qc-workflow/                ← ITPs, inspection & testing plans, SOR/NCR forms
├── 02-structural-calculations/    ← calculation notes + model files
├── 03-technical-justifications/   ← justeks and NCR responses
├── 04-engineering-tools/          ← SteelCalc.id, workbooks, OpenSTAAD/SAP2000 scripts
├── 05-research/                   ← TBM ML + FEA thesis and paper
├── repo-readmes/                  ← README for each tool repository
└── tools/build_index.py           ← regenerates the Index table
```

## Keeping this index current

1. Add or edit a section folder `NN-name/README.md` with front matter (`title`, `summary`, `standards`, `status`, `updated`).
2. Run `python tools/build_index.py` — it rewrites the table between the INDEX markers.
3. `python tools/build_index.py --check` fails if the table is stale (usable in a GitHub Action).

File naming: `YYYY-MM_scope_type_rev.ext`, e.g. `2026-11_box-culvert_calc_r1.pdf`.

## Confidentiality

Documents here are redacted: client names, project codes, drawing and NCR numbers are removed. Original issued documents remain with their owners.
