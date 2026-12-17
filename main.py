import os

TEXT = """Libre-Inspired Kitchen Perfume — one 20.0g bottle, 18% fragrance load
Top: lavender 1.0g, mandarin 0.4g, blackcurrant 0.2g, petitgrain 0.3g.
Heart: orange blossom 0.5g, jasmine 0.4g.
Base: musk 0.3g, vanilla 0.3g, cedar 0.1g, ambergris 0.1g.
Fragrance oils total 3.6g. Add perfumer's ethanol 16.4g. Total: 20.0g.
1) Tare a clean 30ml spray bottle on a 0.1g kitchen scale.
2) Weigh in base, then heart, then top oils, as listed.
3) Add the ethanol, cap tightly, shake 30 seconds.
4) Macerate capped, dark and cool, 14 days, shaking daily; rest 2 days before spraying.
Safety: patch-test one drop inside your elbow, wait 24 hours; do not use if redness or itching occurs.
An original inspired-by blend, not the proprietary Libre formula."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
