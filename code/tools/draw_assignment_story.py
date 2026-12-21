#!/usr/bin/env python3
"""Render the repository overview from the authoritative gate catalog."""
import json
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[2]
gates=json.loads((root/'code/workflow.json').read_text())['gates']
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="910" viewBox="0 0 1100 910"><rect width="1100" height="910" fill="#101b2e"/><text x="40" y="54" fill="white" font-family="sans-serif" font-size="28">One assignment, seventeen evidence gates</text>']
for i,g in enumerate(gates):
 x=40+(i%2)*530;y=90+(i//2)*80
 parts.append(f'<rect x="{x}" y="{y}" width="500" height="64" rx="10" fill="#213b52"/><text x="{x+18}" y="{y+27}" fill="#8ce4cc" font-family="sans-serif" font-size="14">{escape(g["stage"])}</text><text x="{x+18}" y="{y+49}" fill="white" font-family="sans-serif" font-size="18">{g["number"]}. {escape(g["title"])}</text>')
parts.append('<text x="40" y="850" fill="white" font-family="sans-serif" font-size="20">Later unfamiliar work tests useful reuse and justified restraint.</text></svg>')
(root/'images/assignment-workflow.svg').write_text(''.join(parts))
