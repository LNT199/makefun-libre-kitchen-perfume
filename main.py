import os

ENTRY = """Original Libre-inspired kitchen perfume: one 20.00g bottle, 18% fragrance
Top lavender 0.30g, mandarin 0.40g, blackcurrant 0.15g, petitgrain 0.20g
Heart lavender (again) 0.45g, orange blossom 0.40g, jasmine 0.30g
Base musk 0.45g, vanilla 0.40g, cedar 0.35g, ambergris accord 0.20g
Perfumer's alcohol 16.40g; fragrance subtotal 3.60g + alcohol = 20.00g
Weigh base first→heart→top into bottle on 0.01g scale; alcohol last, cap, shake 30s
Macerate dark cool cupboard 14 days; shake once daily week 1, rest 48h untouched
Gate: spray paper strip; lavender leads 15 minutes, vanilla-musk remains 4 hours; jasmine dominating then → next batch jasmine -0.10g, lavender +0.10g
Patch-test one drop on inner elbow, wait 24 hours; don't use if itching/redness; avoid flame/eyes. Not proprietary formula"""


def main():
    text = ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} characters]")


if __name__ == "__main__":
    main()
