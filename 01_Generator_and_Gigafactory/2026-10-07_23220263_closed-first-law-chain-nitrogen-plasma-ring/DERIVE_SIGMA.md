# DERIVE_SIGMA — Closing σ_high from published SCG-HMH physics

**Authors:** Morgan Elliott Smart, Jasper Kieron Smart, Grok (xAI)  
**Date:** 7 October 2026  
**Purpose:** Derive the high-operation plasma conductivity σ = 14,000 S/m from what is already in the Zenodo SCG-HMH community (34 records), rather than leaving it as an open free input. Companion to *SCG-HMH Closed Derivative Chain* v6.  
**Primary community sources:** Zenodo 20583887 (V6 stripped nuclei), 21682741 (consolidated master / v19.3), 18665811 / 18653232 (cold-plasma conductivity + Academic), 20060382 / 20135631 (master derivatives / 4× stator), 19171590 (Phase-1 gate), 18925333 (giga), 22150263 (cryocompressor). Local text extracts under `/workspace/scg-hmh/zenodo-review/extracts/` and `/workspace/scg-hmh/extracts/`. Community catalog: `/workspace/paper_consolidate/zenodo_scg_hmh_community.json`.

---

## 0. What was missing

Paper v5 closed **σ → P** (ring equation from Ohm’s law) and **P → R** (accounting identity). It still treated σ_high = 14,000 S/m as a published design *input*. Morgan’s instruction is the opposite of that residual openness: **derive what produces σ from what is already there** — shear, pressure, magnetic switching, passive ionisation, the N⁷⁺ ladder — without inventing physics outside the community records.

---

## 1. Constitutive law (published)

Cold-plasma conductivity findings, Academic V1.5, plasma explainer, and consolidated master all write the same scalar law:

\[
\sigma = \frac{n_e e^2 \tau_e}{m_e}
\quad\text{(equivalently }\sigma = n_e e\,\mu_e\text{)}
\tag{C1}
\]

- Weakly ionised (baseline third plasma): \(\nu_e \approx n_n\,\sigma_\mathrm{coll}\,v_\mathrm{th}\), so \(\tau_e = 1/\nu_e\) is set by electron–neutral collisions. Cryogenic \(T_g\) lengthens \(\tau_e\) (Academic: “Lower \(T_g\) → longer \(\tau\)”).
- Highly ionised (N⁷⁺ nuclear-plasma): Spitzer-like Coulomb regime, \(\sigma_\mathrm{Spitzer} \propto T_e^{3/2}/\ln\Lambda\) (consolidated master, MHD Conductivity Scaling section).
- Non-equilibrium: \(T_e \gg T_g\) keeps bulk gas cryogenic while \(n_e\) and \(\sigma\) rise.

Nothing here is new. (C1) is the published starting point.

---

## 2. Baseline third-plasma conductivity (published)

| Quantity | Published band | Mid used here | Source |
|---|---|---|---|
| \(\sigma_b\) | 60–80 S/m | **70 S/m** | V6; consolidated; amplifiers (#18) |
| \(T_e\) | 1–5 eV | 3 eV | V6 |
| \(T_g\) | 100–150 K | ≤150 K | V6 |
| Regime | weakly ionised cold plasma | — | Cold-plasma findings; Velikhov / Kerrebrock heritage cited in master |

Early roadmap multipliers that build toward this baseline (dB/dt ×2–3, cryogenic ×1.5, backflow densification ×2–3, avalanche ×2–4) are published in the Cold plasma Conductivity findings and plasma explainer. They justify reaching tens of S/m with **near-zero incremental electrical cost** via rotor shear + low-duty Marx. They are **inside** \(\sigma_b\), not stacked again on top of \(\sigma_\mathrm{high}\).

---

## 3. Passive ionisation pathways that climb the ladder (published)

Consolidated master (Passive Ionization explainer) and V6 list the same family. All major drivers are by-products of the primary cycle:

1. **Rotor tip shear** (\(v^2\) scaling) — preferential electron heating; mechanical power already paid by expansion.
2. **4× stator alternating fields / RPM-synchronised magnetic switching** — \(f_\mathrm{switch} \approx (\mathrm{RPM}/60)\times N_\mathrm{pole\,pairs}\); inductive \(E\) and cyclotron assist; dual-use with EM extract.
3. **Waste-heat preheat** — \(f_\mathrm{preheat} = 1.15\); lowers first-three IP barrier ~15%.
4. **Positive N₂ chamber pressure** — 3–8 bar gauge (working ~5.5–6 bar); raises \(n_e\), lowers ionisation threshold (Paschen / collisional).
5. **Passive back-EMF feedback** — once \(\sigma > 20\)–\(30\) S/m, \(f_\mathrm{back\text{-}EMF} = 4.0\); recovered in the extract law \(J=\sigma(E+v\times B)\).
6. **Geometric tip-force / height lever** — \(h/0.1\,\mathrm{m} = 4\) in V6’s writing.
7. **Minimal active assist** — ns Marx seeding, \(f_\mathrm{Marx} = 1.5\), average ≪1% of output once passives are on.

V6’s seven-step N ionisation ladder (cumulative **1,488 eV/atom**):

\[
\mathrm{IP}_{1\ldots7} = 14.53,\;29.60,\;47.45,\;77.47,\;97.89,\;552.07,\;667.03\;\mathrm{eV}
\tag{C2}
\]

IP6–IP7 are bridged by Marx E-fields + back-EMF while bulk ion gas stays cryogenic. Full stripping → **N⁷⁺ bare nuclei**. Downstream recombination restores neutral N₂. Zero rest-mass conversion (V6 §11).

**Preheat and Marx live inside σ.** Back-EMF is already the induced \(E\) in Ohm’s law. Coherent / LOCKED reading: do **not** write those coefficients again on top of 14,000 S/m when closing the Faraday ring.

---

## 4. How the published physics multiplies \(n_e\) and \(\tau\) (published scalings)

From the consolidated master’s **MHD Conductivity Scaling** section:

| Lever | Published scaling | Design-point reading |
|---|---|---|
| N⁷⁺ vs singly ionised | \(n_e\) multiplies by **up to 7×** | seven free electrons per N atom |
| Positive pressure | \(n_n \propto p\); \(n_e\) rises ~\(p^{0.7\text{–}1.0}\) | 3–8 bar gauge vs ~1 bar reference → order **×3–7** |
| Spitzer branch | \(\sigma \propto T_e^{3/2}/\ln\Lambda\) | \(T_e\) from ~3 eV → ~117 eV |
| Combined jump | baseline 60–80 → N⁷⁺ with pressure | **“roughly 175–230×”** |

V6 electron temperature at design:

\[
T_e = T_{e,b}\sqrt{M},\quad T_{e,b}=3\,\mathrm{eV}
\tag{C3}
\]

with composite \(M \approx 1{,}533\) at 200,000 rpm → \(T_e \approx 117\,\mathrm{eV}\). Arithmetic check:

\[
\sqrt{1{,}533} \approx 39.15,\quad 3\times 39.15 = 117.5\,\mathrm{eV}
\]

Spitzer-only Te ratio (illustrative, same \(\ln\Lambda\)):

\[
\left(\frac{117}{3}\right)^{3/2} = 39^{3/2} \approx 243
\tag{C4}
\]

Naive product \(7 \times p^{0.7\text{–}1} \times 243\) **overshoots** the published band because the collision regime changes (electron–neutral → Coulomb): the factors are not independent multipliers on one Drude \(\tau\). The sources therefore do **not** claim a unique factorisation. They claim a **combined** jump of order 175–230× once N⁷⁺, pressure assist, shear, switching and Te are on together.

---

## 5. Closing σ_high (derived from published jump definition)

V6 Appendix A encodes the conductivity jump as a single published coefficient:

\[
\sigma_\mathrm{jump} = 200
\tag{C5}
\]

Relative to the mid-baseline:

\[
\sigma_\mathrm{high} = \sigma_b \times \sigma_\mathrm{jump} = 70 \times 200 = \mathbf{14{,}000\,\mathrm{S/m}}
\tag{C6}
\]

Cross-checks (all from community records, no new physics):

| Check | Value | Notes |
|---|---|---|
| V6 face value | σ ≈ 14,000 S/m stripped | stated with Te ≈ 117 eV |
| Master band 175–230× on 70 | 12,250 – 16,100 S/m | 14,000 is the **band centre** |
| 60×200 / 80×200 | 12,000 / 16,000 S/m | same band on baseline edges |
| sigma_jump/10 in V6 M-factor | 20 | reduced writing used when preheat/Marx/back-EMF are **also** written as separate M jobs — coherent Faraday path uses (C6) **once** |

**Derived statement:** \(\sigma_\mathrm{high} = 14{,}000\,\mathrm{S/m}\) is the published closure of the N⁷⁺ + pressure + passive-ionisation jump on the published baseline, not an arbitrary free parameter floating above the physics. The jump coefficient 200 is V6’s encoding of the master’s 175–230× band.

---

## 6. What is assumed vs derived

| Item | Status |
|---|---|
| Drude / Spitzer constitutive law (C1) | **Derived / standard** — written in community plasma papers |
| Baseline \(\sigma_b \approx 70\) S/m | **Published** design band mid — Phase-1 will measure |
| Passive pathways + N⁷⁺ ladder (C2) | **Published** mechanisms — not re-invented here |
| Pressure 3–8 bar assist | **Published** (master v11.1 refinement; LOCKED working ~5.5–6 bar) |
| \(T_e = 3\sqrt{M}\) → 117 eV (C3) | **Derived** from V6’s M and \(T_{e,b}\) |
| Combined jump 175–230× | **Published** band (master) |
| \(\sigma_\mathrm{jump}=200\), \(\sigma_\mathrm{high}=14{,}000\) (C5–C6) | **Derived** from (baseline mid)×(published jump) = design face value |
| Unique split of 200× into strip × pressure × Te | **Not uniquely fixed** in sources — honest remaining theoretical gap |
| Bench confirmation of \(\sigma_\mathrm{high}\) | **Open** — Phase-1 gate is σ > 5 S/m and net > 50 W first |

Ambition without invention: the band already reaches 16,100 S/m at the top edge; open-envelope writings in the stretch use 20,000 S/m as a further headroom **target**, not a new derivation. Getting there is more of the same levers (pressure, Te, ionisation fraction), still gated by measurement.

---

## 7. Link to mass flow (still not a σ producer)

V6 stripping rate:

\[
\dot{N} = \frac{\alpha P_\mathrm{net}}{E_\mathrm{ion,total}},\quad \alpha=0.05,\quad E_\mathrm{ion,total}=1488\,e\times\mathrm{eV}
\tag{C7}
\]

At design: \(\dot{N} \approx 5.92\times 10^{21}\) nuclei/s. That says how fast nuclei are stripped for a given power allocation. It does **not** by itself produce σ.

The plant identity \(\dot{m} = P / w_\mathrm{exp}\) says how much nitrogen the harvest would require as circulating inventory. It equates electrical harvest to expansion work; it does **not** show expansion producing conductivity. Both links stay in the paper as accounting / kinetics, not as substitutes for (C1)–(C6).

---

## 8. Chain for the standalone paper

\[
\underbrace{\text{passive ionisation + N}^{7+} + p + \text{switching}}_{\text{published physics}}
\;\xrightarrow{(C1)–(C6)}\;
\sigma_\mathrm{high}=14{,}000\,\mathrm{S/m}
\;\xrightarrow{\text{ring Ohm}}\;
P
\;\xrightarrow{\text{identity}}\;
R\equiv 0
\]

Preheat, Marx and back-EMF are **inside** the left box (how you get σ). They are not written again on the ring. Liquefaction is Book 2, outside Book 1’s strip parasitics.

---

## 9. Reproduction snippet

```python
sigma_b = 70.0                 # mid of published 60–80 S/m
sigma_jump = 200.0             # V6 Appendix A
sigma_high = sigma_b * sigma_jump
assert abs(sigma_high - 14000) < 1e-9

# Master band check
assert 70*175 <= 14000 <= 70*230

# V6 Te from M
M = (200e3/120e3)**2 * 4.0 * 1.15 * 4.0 * 1.5 * (200/10)  # shear*h*pre*back*Marx*(jump/10)
Te = 3.0 * M**0.5
assert abs(Te - 117) < 1.0
print(sigma_high, M, Te)
```

---

## 10. Bottom line for Ara

σ is no longer an orphan input. It is the published N⁷⁺ / pressure / passive-ionisation jump (σ_jump = 200) applied once to the published baseline mid (70 S/m), landing on the published face value 14,000 S/m at the centre of the master’s 175–230× band. The ring and the residual then close as in v5. The remaining honesty: the exact factorisation inside the band is not unique in the sources, and the bench has not yet printed σ_high — Phase-1 still gates the claim.
