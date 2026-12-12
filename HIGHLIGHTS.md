# Highlights — QC, Structural Calculation & Technical Justification

Muhammad Yusuf (Suy) · Civil/Structural Engineer · QC Inspector
BEng Universitas Trisakti · MEng (Structural/Geotechnical) Universiti Teknologi Malaysia · SKK BNSP Ahli Muda Teknik Bangunan Gedung

> Client names, project codes, drawing/NCR numbers and test values that identify a project are removed or generalised.
> Items marked `[TBC]` are placeholders to confirm before publishing.

---

## 1. QC workflow — how I gate work

**Role boundary (applied on every scope):** QC verifies completeness, compliance and traceability of submissions and sets the evidence gates. The subcontractor owns acceptance values in its method statement; the EOR / MK (PMC) owns engineering dispositions. QC never decides a disposition or commits schedule on the contractor's behalf.

```
MSRA / Method Statement ──► ITP (hold/witness points, numeric criteria + clause)
        │                         │
        ▼                         ▼
Material Approval Request   Field Inspection / Testing Plan
(SPPT-SNI + independent lab)      │
                                  ▼
                     Inspection ─► Pass ─► Pour/Erection Permit
                                  │
                                  ▼ Fail
                     SOR (Site Observation Report)
                                  │ not closed
                                  ▼
                     NCR ─► Contractor proposal ─► EOR/MK disposition ─► Close-out evidence
```

**Document rules I enforce**

| Rule | Why |
|---|---|
| Acceptance criteria are numeric with a clause reference; "as per drawing/spec" is rejected | Untestable criterion = findable audit deficiency |
| Journal/textbook references go in ITP *Remarks*, never in *Acceptance Criteria* | Criteria must trace to contract spec, SNI, AISC, AWS |
| Missing criterion in the MS is flagged `(RFI)`, not invented by QC | Keeps ownership with the author of the method |
| Escalation is SOR first, then NCR; wording cites FIDIC 2017 clauses | Proportionate, contract-traceable escalation |
| Material approvals need SPPT-SNI + independent lab results; third-party mill certs break chain of custody | ISO 9001 alone does not prove product conformity |
| Workbooks survive B/W photocopy (no colour-only meaning); A4 portrait checklists, A3 landscape ITP matrices | Site usability |

### Current inspection scope (Dec 2026)

Four subcontractors on a 150 kV GIS substation, each with its own hold/witness points:

| Subcontractor scope | What I inspect | Acceptance basis |
|---|---|---|
| Underground cable contractors (2) — cable sealing end (CSE) steel structure | Anchor bolt position (radial resultant), plumbness, bolting, galvanizing touch-up; pad footing pre-pour | AISC 303-16 §7.5.1, §7.13.1.1 (L/500); AISC 360-16 Table J3.1; ASTM A123/A780; SNI 2847:2019 |
| Underground cable contractors (2) — joint pits & box culvert manholes | Precast arrival (MRIR), male–female joint alignment, non-shrink grouting, manhole position/level; joint pits sit ~6 m deep, below groundwater | Approved drawings; ASTM C1107 |
| CSA contractor | Rigid pavement pre-pour + flexural strength; plaster finishing; cable trench and oil pit pre-pour; precast cable trench MRIR; compressive test monitoring | SNI 2847:2019 §26.12.3.1; SNI 4431:2011; SNI 1974:2011 |
| Steel erector | Elevation, plumbness, bolt torque test, sandwich panel installation; coating repair on rusted members (primer/topcoat loss) issued as SORs | AISC 303-16 §7.13; AISC 360-16 Table J3.1 / RCSC 2020; ISO 8501-1; SSPC-PA 2 |

**Engineering alongside QC:** HDD rig stopper (thrust block) and its foundation, and a steel support structure for cable drums, both modelled in STAAD.Pro with Excel design sheets (SNI 8460:2017, SNI 2847:2019, SNI 1729:2020 / AISC 360-16).

**ITPs and plans authored (EN + ID versions)** — scopes on a 150 kV GIS substation for a data-centre owner, Karawang `[TBC: confirm OK to name the sector/location]`:

- Anchor bolt installation ITP
- Pile cap & pedestal ITP; tie beam, slab & GIS foundation ITP
- Cable trench, cable chamber & precast drainage ITP
- Underground cable (HDD/open cut, joint pit, CSE steel) ITP
- Permanent access road ITP + field testing plan (subgrade: 4 sand cone + 2 field CBR; Base A: 10 field CBR around the loop)
- RC works field inspection plan (material tests → delivery → rebar → formwork → pour permit); steel erection field inspection plan
- Bilingual SOR / NCR forms; post-concreting column checklist (dimension, verticality, rebar position, honeycombing, bulging, exposed rebar, mortar splatter)

---

## 2. QC findings with technical basis

### 2.1 Anchor rod spacing non-conformance

| Item | Value |
|---|---|
| Design c/c spacing within rod group | 450 mm |
| Measured | 470 mm |
| Deviation Δ | +20 mm |
| Limit — AISC 303-16 §7.5.1(a), c/c within an anchor-rod group | ±3 mm |
| Exceedance | 20 / 3 = **6.7×** → reject, NCR |

Key points of the justification:
- **Normative basis is AISC 303-16 (Code of Standard Practice), not SNI 1729:2020.** SNI 1729:2020 / AISC 360-16 is a design specification and carries no erection tolerances.
- **Positional deviation is checked as the radial resultant, not per axis:**
  e = √(ΔX² + ΔY²). Checking ΔX and ΔY separately against the same limit accepts points up to √2 × limit off-target, a systematic false-acceptance zone. Same rule applied to bored pile positions and setting-out points.
- Remediation feasibility flagged: with the assumed rod size and standard oversized base-plate holes, clearance per side is smaller than the required shift, so field slotting alone may not work. Disposition options (plate washer vs. pedestal rework) referred to EOR/MK.

### 2.2 Anchor rod material non-conformance

- Supplied rod: SGD 290-D (JIS G3123) vs. specified property class 4.6 (ISO 898-1) → material NC.
- Tensile results: all 6 specimens below the 22 % minimum elongation for class 4.6 (ISO 898-1); 4 of 6 also below the 14 % ductile-steel threshold referenced in SNI 2847:2019 for anchors.

### 2.3 ITP vs. method statement conflict

Gap analysis of the anchor bolt ITP against the contractor's MSRA found the MSRA mandating full circumferential welding of anchor rods while the ITP prohibits it → raised for resolution before work, not after.

### 2.4 Concrete — sampling and acceptance

- Sampling scheme: 1 set of 9 cylinders per batching-plant parent batch (3 @ 7 d, 3 @ 14 d, 3 @ 28 d); a pour larger than one parent batch takes one set per parent batch. Slump 12 ± 2 cm.
- Rejected a scheme that split 3 cylinders across 3 ages (1 per age): a strength test is the average of ≥ 2 cylinders (150 × 300 mm) per SNI 2847:2019 §26.12.1.1(a).
- Acceptance per SNI 2847:2019 §26.12.3.1 (f'c ≤ 35 MPa):

  (a) every rolling average of 3 consecutive tests ≥ f'c
  (b) no single test < f'c − 3.5 MPa

- Cover verified against SNI 2847:2019 Table 20.6.1.3.1: 75 mm cast against soil; 50 mm exposed D19+; 40 mm exposed D16−; 40 mm unexposed beams/columns; 20 mm unexposed slabs/walls.

### 2.5 Bored pile head cold joint — hard stop

New concrete over a cured pile head without cutting back to sound concrete breaks monolithic tremie casting and creates an impedance change that corrupts PDA/PIT signals → NCR as a hard stop before pile cap placement.
Integrity reference: theoretical volume V = π/4 · D² · L = π/4 · 0.6² · 20 = **5.655 m³** for Ø600 × 20 m; actual < theoretical indicates possible necking.

### 2.6 Welding NDT selection

Liquid penetrant testing cannot qualify CJP groove welds in tension zones (surface-only); volumetric UT or RT per AWS D1.1/D1.1M:2020 is required. `[TBC: confirm clause numbers 8.13 / 8.12 against your D1.1 edition before publishing]`

---

## 3. Structural calculations

| Calculation note | Scope | Basis |
|---|---|---|
| RC slab bridge (site access) | Slab design, vehicle loading | SNI 1725:2016, SNI 2847:2019 |
| Precast box culvert / cable joint pit | Earth + water pressure, flotation, reinforcement (D10/D16) | SNI 2847:2019, SNI 8460:2017, borehole data (most critical BH) |
| Temporary shoring — cable joint pit (2 notes) | Sheet pile / waler / strut check | SNI 1729:2020 (AISC 360-16), SNI 8460:2017 |
| HDD control pit shoring (2 notes) | Excavation support | SNI 8460:2017, SNI 1729:2020 |
| HDD machine deck platform, machine stand, steel deck plate (3 notes) | Temporary steel works | SNI 1729:2020 / AISC 360-16 |
| Cable sealing end (CSE) tower foundation | STAAD model matched to shop drawing; single pad footing per structure | SNI 2847:2019, SNI 8460:2017 |
| Chiller pipe concrete pedestal (data centre, freelance) | STAAD pedestal model + post-installed anchor design; accepted with notes by the reviewing consultant | ACI 318-19, Hilti PROFIS |
| Pipe support assembly (data centre) | Member + connection checks, seismic | AISC 360-16, ASCE 7-16 |
| Suspended ceiling seismic checks | Bracing/anchorage demand | ASCE 7-16 |
| Public school buildings, Jakarta (2) | STAAD.Pro models, automated via OpenSTAAD | SNI 1726/1727/2847 `[TBC]` |

**Review/response practice:** consultant Code-C comments are answered point by point in a comment-response sheet; where a comment is unfounded, a rebuttal with clause basis is issued instead of a revision.

---

## 4. Technical justifications (justek)

### 4.1 Waterproof concrete — water penetration below datasheet value
- Issue: project concrete did not reach the admixture datasheet value of 22 mm (DIN 1048 water penetration).
- Lab result: max penetration 20 / 49 / 41 mm on 3 specimens.
- Justification: all ≤ 50 mm, the governing acceptance limit for water-impermeable concrete; result correlated with joint-pit depth (~6 m, below groundwater at all 4 boreholes) and soil data. Concluded acceptable; issued as Rev.4 for Lead QC endorsement.

### 4.2 Existing pedestal — as-installed condition
- Non-compliant as-installed items are not hidden in the calc: the submission is calculation proof only, with testing as the treatment.
- Proposed route: rectification detail drawn from the calc note; as-installed condition justified by **proof load test per ACI 318-19 Chapter 27** (strength evaluation of existing structures).
- Reviewer request for anchor My/Mz (torsion) answered with the re-run as-built anchor report.

---

## 5. Tools built

- **SteelCalc.id** — live steel design web app (SNI 1729:2020 / AISC 360-16): beam flexure, column compression, beam-column interaction (§H1.1), beam shear, bolt shear, bolt bearing (§J3.10), fillet weld, base plate; 3D parametric viewer in progress.
- **Excel/openpyxl workbooks** — 13-sheet SNI 1729 steel design workbook; ITP, checklist and photo-log registers with a fixed input convention (blue = input, green = linked, yellow = assumption/RFI, orange = HOLD).
- **OpenSTAAD / SAP2000 COM automation** for model generation and result extraction.

## 6. Research

MEng thesis: TBM penetration rate prediction with SVR, Random Forest, XGBoost, CatBoost and polynomial regression, validated with ABAQUS FEA; co-authored paper in *Warta Geologi* `[TBC: add citation/DOI]`.
