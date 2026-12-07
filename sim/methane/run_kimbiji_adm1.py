"""ADM1 sweep for the Tanzania Kimbiji case (engine C). Run, not validated.

Usage (outside CI; needs exposan, ~30 s per point on one core):
  YWSIM_ALLOW_INTEGRATION=1 nice -n 19 taskset -c 7 \
    python -m sim.methane.run_kimbiji_adm1 OUT.json

HRT, temperature and dilution are NOT reported in the Kimbiji abstract, so
they are swept over assumed ranges (see docs/case-studies/tanzania-kimbiji).
"""
import itertools
import json
import sys

from sim.methane import adm1_feed

HRT_D = (30, 40, 60)          # assumption; 42.5 d = ARTI design HRT, Voegeli 2009
T_C = (28.8, 30.9)            # Voegeli 2009 reactor means, Dar es Salaam (proxy site)
WET_KG_M3 = (250, 500)        # assumption: feed:water about 1:3 and 1:1


def main(out):
    feed = adm1_feed.mix_feeds([("FW", 0.75), ("GW", 0.25)])
    rows = []
    for hrt, t, wet in itertools.product(HRT_D, T_C, WET_KG_M3):
        try:
            rows.append(adm1_feed.run(feed, wet, hrt, t))
        except Exception as exc:  # record failures, do not hide them
            rows.append({"hrt_d": hrt, "T_C": t, "wet_kg_m3": wet,
                         "error": repr(exc)})
        print(json.dumps(rows[-1]), flush=True)
    with open(out, "w") as fh:
        json.dump({"feed": feed, "status": "run, not validated",
                   "rows": rows}, fh, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
