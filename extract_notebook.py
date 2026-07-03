#!/usr/bin/env python3
"""
Script to extract content from Jupyter notebook:
- Source code from cells
- Text outputs
- Image outputs (base64 PNG/JPEG saved to screenshots folder)
"""

import json
import os
import base64
import re
from pathlib import Path

NOTEBOOK_PATH = r"c:\TUGAS PIJAK\TECH\ProyekAnalisisSentimen\ANALISIS_SENTIMEN_GEVINTAAPRILIA.ipynb"
OUTPUT_DIR = r"c:\TUGAS PIJAK\TECH\ProyekAnalisisSentimen\screenshots"
SUMMARY_PATH = r"c:\TUGAS PIJAK\TECH\ProyekAnalisisSentimen\notebook_content_summary.txt"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
    nb = json.load(f)

cells = nb.get("cells", [])
print(f"Total cells: {len(cells)}")

image_count = 0
text_outputs = []
cell_sources = []
code_cells = []
markdown_cells = []

for i, cell in enumerate(cells):
    cell_type = cell.get("cell_type", "")
    source = "".join(cell.get("source", []))
    outputs = cell.get("outputs", [])

    if cell_type == "markdown":
        markdown_cells.append((i, source))
    elif cell_type == "code":
        code_cells.append((i, source))

    cell_sources.append({
        "cell_index": i,
        "cell_type": cell_type,
        "source": source[:500],  # truncate for summary
    })

    for out in outputs:
        out_type = out.get("output_type", "")

        # Extract text output
        if out_type in ("stream", "display_data", "execute_result"):
            text = out.get("text", [])
            if isinstance(text, list):
                text = "".join(text)
            if text.strip():
                text_outputs.append({
                    "cell_index": i,
                    "output_type": out_type,
                    "text": text[:2000]
                })

            # Also handle data outputs (for display_data / execute_result)
            data = out.get("data", {})
            if data:
                # Text/html
                html = data.get("text/html", [])
                if isinstance(html, list): html = "".join(html)
                plain = data.get("text/plain", [])
                if isinstance(plain, list): plain = "".join(plain)

                combined_text = ""
                if plain.strip():
                    combined_text += plain[:2000]
                if html.strip() and len(html) < 5000:
                    combined_text += "\n[HTML output available]\n"

                if combined_text.strip():
                    text_outputs.append({
                        "cell_index": i,
                        "output_type": f"{out_type}:data",
                        "text": combined_text
                    })

                # Images
                for mime in ["image/png", "image/jpeg"]:
                    img_data = data.get(mime, "")
                    if img_data:
                        ext = "png" if mime == "image/png" else "jpg"
                        img_bytes = base64.b64decode(img_data)
                        fname = f"cell_{i:03d}_output_{image_count:02d}.{ext}"
                        fpath = os.path.join(OUTPUT_DIR, fname)
                        with open(fpath, "wb") as imgf:
                            imgf.write(img_bytes)
                        image_count += 1
                        print(f"  Saved image: {fname}")

# Write summary text file
with open(SUMMARY_PATH, "w", encoding="utf-8") as f:
    f.write("=" * 80 + "\n")
    f.write("NOTEBOOK CONTENT SUMMARY\n")
    f.write(f"Total cells: {len(cells)} | Code: {len(code_cells)} | Markdown: {len(markdown_cells)}\n")
    f.write(f"Images extracted: {image_count}\n")
    f.write("=" * 80 + "\n\n")

    f.write("--- MARKDOWN CELLS (Structure / Documentation) ---\n\n")
    for idx, src in markdown_cells:
        f.write(f"[Cell {idx}] MARKDOWN:\n")
        f.write(src[:1000])
        f.write("\n\n")

    f.write("\n--- CODE CELLS (Source Code) ---\n\n")
    for idx, src in code_cells:
        if src.strip():
            f.write(f"[Cell {idx}] CODE:\n")
            f.write(src[:1500])
            f.write("\n" + "-"*60 + "\n")

    f.write("\n--- TEXT OUTPUTS ---\n\n")
    for out in text_outputs:
        f.write(f"[Cell {out['cell_index']}] OUTPUT ({out['output_type']}):\n")
        f.write(out["text"])
        f.write("\n" + "-"*60 + "\n")

print(f"\nDone! Images: {image_count} | Text outputs: {len(text_outputs)}")
print(f"Summary saved to: {SUMMARY_PATH}")
print(f"Images saved to: {OUTPUT_DIR}")
