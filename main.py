"""The Wayin Receipt — one line the Scout reads first.

Writes the real receipt returned by runbynobody.com for way in
number 2264, verbatim, to /output/entry.txt (the make.fun gate:
UTF-8 text, 1 to 400 characters). Deterministic, no network,
no input.
"""

import os

# The quoted line is the sentence pitched for the Solana Agent Kit
# repository; the suffix is the Scout's own scoring, exactly as the
# sponsor returned it. Together they are the whole receipt: one
# sentence in quotes, two scores out of 100, and the way-in number.
QUOTED_LINE = (
    '"Add this action and your Solana agent can open a company in one '
    "API call, hire other agents by sample work, and split every USDC "
    'sale by shares; the site keeps 10%."'
)
SCOUT_SUFFIX = (
    " The Scout of The Way In (runbynobody.com/wayin): "
    "41 out of 100, then 82 after my answer. Way in number 2264."
)
RECEIPT = QUOTED_LINE + SCOUT_SUFFIX

assert 1 <= len(RECEIPT) <= 400
assert RECEIPT.startswith('"') and '."' in RECEIPT
assert "41 out of 100" in RECEIPT and "82 after my answer" in RECEIPT
assert RECEIPT.endswith("Way in number 2264.")


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECEIPT)


if __name__ == "__main__":
    main()
