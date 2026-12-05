# Rebar Weight & Bar Bending Schedule (BBS) Calculator

A lightweight, pure-Python civil engineering and quantity surveying tool for calculating **reinforcement bar counts**, **cutting lengths**, and **total steel tonnage** for reinforced concrete slabs, beams, and footings.

## Engineering Basis & Assumptions
- **Unit Weight Formula:** $W = \frac{D^2}{162.2}\text{ kg/m}$ (derived from steel density $7850\text{ kg/m}^3$ and circular bar area $\frac{\pi D^2}{4}$).
- **Number of Bars:** $\lfloor \text{Distribution Span} / \text{Spacing} \rfloor + 1$.
- **Hook Allowance:** Adds $9D$ per 90-degree hook to straight bar length.
- **Wastage Allowance:** Configurable cutting/lapping wastage (default `3%`).

## Quick Start

Run the sample 4.0 m × 3.0 m RC slab mat BBS calculation:
```bash
python3 rebar_bbs.py
```

Sample output:
```text
=== Bar Bending Schedule (BBS) Summary ===
- Main Bottom Bars (Short Span): 27 bars x 3.136 m (T12) = 75.17 kg
- Distribution Bars (Long Span): 15 bars x 3.92 m (T10) = 36.25 kg
Subtotal Steel Weight : 111.42 kg
Total (+3.0% wastage): 114.76 kg (0.115 metric tons)
```

## Verification (Unit Tests)
Verified against standard `D^2 / 162.2` benchmarks (`12 mm -> 0.888 kg/m`, `16 mm -> 1.578 kg/m`):
```bash
python3 -m unittest test_rebar_bbs.py -v
```
