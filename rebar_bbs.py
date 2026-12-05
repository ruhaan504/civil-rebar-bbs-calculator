"""
Rebar Weight & Bar Bending Schedule (BBS) Calculator
Computes unit steel weight (D^2 / 162.2 kg/m), number of bars from spacing,
total cutting length (with optional 90-degree hook/bend allowances), and total
reinforcement weight in kg and metric tons.
"""

from dataclasses import dataclass
from typing import List
import math

STANDARD_DIAMETERS_MM = (8, 10, 12, 16, 20, 25, 32)


def unit_weight_kg_per_m(diameter_mm: float) -> float:
    """Standard civil engineering formula: W = D^2 / 162.2 (kg/m)."""
    if diameter_mm <= 0:
        raise ValueError("Bar diameter must be positive.")
    return (diameter_mm ** 2) / 162.2


@dataclass
class RebarEntry:
    label: str
    diameter_mm: float
    straight_length_m: float
    spacing_mm: float
    distribution_span_m: float
    hooks_90_deg: int = 0
    hook_length_factor: float = 9.0

    def bar_count(self) -> int:
        if self.spacing_mm <= 0 or self.distribution_span_m <= 0:
            raise ValueError("Spacing and distribution span must be positive.")
        spacing_m = self.spacing_mm / 1000.0
        return math.floor(self.distribution_span_m / spacing_m) + 1

    def cutting_length_m(self) -> float:
        if self.straight_length_m <= 0:
            raise ValueError("Straight length must be positive.")
        hook_allowance_m = self.hooks_90_deg * self.hook_length_factor * (self.diameter_mm / 1000.0)
        return self.straight_length_m + hook_allowance_m

    def summary(self) -> dict:
        n = self.bar_count()
        cut_len = self.cutting_length_m()
        total_len = n * cut_len
        w_per_m = unit_weight_kg_per_m(self.diameter_mm)
        total_kg = total_len * w_per_m
        return {
            "label": self.label,
            "diameter_mm": self.diameter_mm,
            "bars": n,
            "cutting_length_m": round(cut_len, 3),
            "total_length_m": round(total_len, 2),
            "unit_weight_kg_m": round(w_per_m, 3),
            "total_weight_kg": round(total_kg, 2),
        }


def generate_bbs_report(entries: List[RebarEntry], wastage_percent: float = 3.0) -> dict:
    rows = [e.summary() for e in entries]
    subtotal_kg = sum(r["total_weight_kg"] for r in rows)
    total_with_wastage_kg = subtotal_kg * (1.0 + wastage_percent / 100.0)
    return {
        "rows": rows,
        "subtotal_kg": round(subtotal_kg, 2),
        "wastage_percent": wastage_percent,
        "total_kg": round(total_with_wastage_kg, 2),
        "total_tons": round(total_with_wastage_kg / 1000.0, 3),
    }


if __name__ == "__main__":
    slab_bars = [
        RebarEntry(
            label="Main Bottom Bars (Short Span)",
            diameter_mm=12,
            straight_length_m=2.92,
            spacing_mm=150,
            distribution_span_m=3.92,
            hooks_90_deg=2,
        ),
        RebarEntry(
            label="Distribution Bars (Long Span)",
            diameter_mm=10,
            straight_length_m=3.92,
            spacing_mm=200,
            distribution_span_m=2.92,
            hooks_90_deg=0,
        ),
    ]

    report = generate_bbs_report(slab_bars, wastage_percent=3.0)
    print("=== Bar Bending Schedule (BBS) Summary ===")
    for row in report["rows"]:
        print(
            f"- {row['label']}: {row['bars']} bars x {row['cutting_length_m']} m "
            f"(T{int(row['diameter_mm'])}) = {row['total_weight_kg']} kg"
        )
    print(f"Subtotal Steel Weight : {report['subtotal_kg']} kg")
    print(f"Total (+{report['wastage_percent']}% wastage): {report['total_kg']} kg ({report['total_tons']} metric tons)")
