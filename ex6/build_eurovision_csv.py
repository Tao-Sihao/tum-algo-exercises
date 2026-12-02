"""Build eurovision_final_votes.csv from the EurovisionAPI dataset.

Usage:
    git clone --depth 1 https://github.com/EurovisionAPI/dataset.git
    python build_eurovision_csv.py dataset/data

Output: one row per (year, voter, recipient) for every grand final of the
most recent 20 years in which `voter` voted and `recipient` performed.
`points` is the total (jury + televote) given by voter to recipient, 0 if none.
Self-pairs are left out (a country cannot vote for itself).
"""
import json
import sys
from pathlib import Path

import pandas as pd

N_YEARS = 20
NON_COUNTRIES = {"WLD"}          # "Rest of the World" online vote (since 2023)


def main(data_dir):
    senior = Path(data_dir) / "senior"
    countries = json.loads((Path(data_dir) / "countries.json").read_text(encoding="utf-8"))
    years = sorted(int(p.name) for p in senior.iterdir() if p.name.isdigit())
    years = [y for y in years if y > years[-1] - N_YEARS]

    rows = []
    for y in years:
        final = senior / str(y) / "rounds" / "final.json"
        perf = json.loads(final.read_text(encoding="utf-8")).get("performances") if final.exists() else None
        if not perf:
            print(f"{y}: no final results (contest cancelled), skipped")
            continue
        cid_to_country = {}
        for f in (senior / str(y) / "contestants").glob("*/contestant.json"):
            c = json.loads(f.read_text(encoding="utf-8"))
            cid_to_country[c["id"]] = c["country"].upper()

        received = {}
        for p in perf:
            total = next(s for s in p["scores"] if s["name"] == "total")
            received[cid_to_country[p["contestantId"]]] = {k.upper(): v for k, v in (total.get("votes") or {}).items()}

        voters = set().union(*(v.keys() for v in received.values())) - NON_COUNTRIES
        for to, votes in received.items():
            for frm in voters:
                if frm != to:
                    rows.append((y, frm, to, votes.get(frm, 0)))
        print(f"{y}: {len(received)} finalists, {len(voters)} voters")

    df = pd.DataFrame(rows, columns=["year", "voter", "recipient", "points"])
    df["voter_name"] = df["voter"].map(countries)
    df["recipient_name"] = df["recipient"].map(countries)
    out = Path(__file__).with_name("eurovision_final_votes.csv")
    df.sort_values(["year", "voter", "recipient"]).to_csv(out, index=False)
    print(f"wrote {out.name}: {len(df)} rows, years {df.year.min()}-{df.year.max()}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dataset/data")
