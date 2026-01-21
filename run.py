#!/usr/bin/env python3

from pydantic import BaseModel
from typing import Dict
import httpx

class VoteCounts(BaseModel):
    yes: int
    no: int

class ElectionData(BaseModel):
    # Dict[str, VoteCounts] allows for dynamic keys like "AF", "US", "NY", etc.
    countries: Dict[str, VoteCounts]
    states: Dict[str, VoteCounts]
    totals: VoteCounts


response = httpx.get("https://voteyesornoai.com/marketing/voteai/results")
model = ElectionData.model_validate(response.json())
US_no = model.countries['US'].no
US_yes = model.countries['US'].yes
MA_no = model.states['MA'].no
MA_yes = model.states['MA'].yes
FL_no =  model.states['FL'].no
FL_yes =  model.states['FL'].yes
WY_no =  model.states['WY'].no
WY_yes =  model.states['WY'].yes
CA_no =  model.states['CA'].no
CA_yes =  model.states['CA'].yes


# Print Overall Totals
print(f"--- National Totals ---")
print(f"US Total:  Yes: {US_yes:,} | No: {US_no:,}")

print(f"\n--- State Ratios (Yes:No) ---")

# Massachusetts
ratio_ma = MA_yes / MA_no if MA_no > 0 else 0
print(f"MA: {MA_yes:,} Yes / {MA_no:,} No (Ratio: {ratio_ma:.4f})")

# Florida
ratio_fl = FL_yes / FL_no if FL_no > 0 else 0
print(f"FL: {FL_yes:,} Yes / {FL_no:,} No (Ratio: {ratio_fl:.4f})")

# Wyoming
ratio_wy = WY_yes / WY_no if WY_no > 0 else 0
print(f"WY: {WY_yes:,} Yes / {WY_no:,} No (Ratio: {ratio_wy:.4f})")

# California
ratio_ca = CA_yes / CA_no if CA_no > 0 else 0
print(f"CA: {CA_yes:,} Yes / {CA_no:,} No (Ratio: {ratio_ca:.4f})")
