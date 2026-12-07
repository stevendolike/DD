#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_asn.py — ASN 級別審計工具。

用途：以「ASN 是否直接 peer 中國骨幹」為準則，審計 all.json 內每個 ASN，
輸出可重現嘅 ASN 報告（asn_report.json + docs/asn-report.md），
避免再靠人手逐個 IP 抽樣。

準則：
  骨幹 peer（CN2 / CUII / CMI / CTGNet / CUG / 163 / 169 / CM）＝
  該 ASN 同中國運營商骨幹有直接互聯，理論上對中國優化。
  但注意：ASN 有 peer ≠ 該 ASN 所有 IP 都通（GFW 逐 IP 封鎖），
  所以報告會同時列出 IP 數同國家分佈，實際品質仍需抽樣驗證。

用法：
  python audit_asn.py                # 預設 >=3 IP 嘅 ASN
  python audit_asn.py --min-ips 1    # 全部 ASN
"""
import argparse
import collections
import concurrent.futures as cf
import json
import os
import sys
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))

BACKBONE = {
    4809: "CN2", 9929: "CUII", 58453: "CMI", 58807: "CMI2",
    10099: "CUG", 23764: "CTGNet", 4134: "163", 4837: "169", 9808: "CM",
}
NEAR_REGIONS = {"HK", "JP", "SG", "TW", "KR"}
UA = {"User-Agent": "DD-audit-asn/1.0"}


def _get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def fetch_neighbours(asn):
    d = _get(f"https://stat.ripe.net/data/asn-neighbours/data.json?resource=AS{asn}")
    return d.get("data", {}).get("neighbours", [])


def fetch_holder(asn):
    d = _get(f"https://stat.ripe.net/data/as-overview/data.json?resource=AS{asn}")
    return d.get("data", {}).get("holder", "?")


def audit(asn):
    try:
        nb = fetch_neighbours(asn)
        cn = sorted({BACKBONE[x["asn"]] for x in nb if x.get("asn") in BACKBONE})
    except Exception:
        cn = None
    try:
        holder = fetch_holder(asn)
    except Exception:
        holder = "?"
    return asn, cn, holder


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-ips", type=int, default=3)
    args = ap.parse_args()

    with open(os.path.join(BASE, "all.json"), encoding="utf-8") as f:
        raw = json.load(f)
    data = raw["data"] if isinstance(raw, dict) else raw

    count = collections.Counter()
    geo = collections.defaultdict(collections.Counter)
    for it in data:
        m = it.get("meta") or {}
        a = m.get("asn")
        if not a:
            continue
        count[a] += 1
        geo[a][m.get("country")] += 1

    cands = sorted(a for a, n in count.items() if n >= args.min_ips)
    print(f"審計 {len(cands)} 個 ASN（>= {args.min_ips} IP）...")

    results = {}
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for asn, cn, holder in ex.map(audit, cands):
            results[asn] = {"cn_peers": cn, "holder": holder}

    rows = []
    for asn in cands:
        r = results[asn]
        near = {k: v for k, v in geo[asn].items() if k in NEAR_REGIONS}
        rows.append({
            "asn": asn,
            "ips": count[asn],
            "cn_peers": r["cn_peers"],
            "holder": r["holder"],
            "countries": dict(geo[asn].most_common()),
            "near": dict(near),
            "has_cn_peer": bool(r["cn_peers"]),
        })

    rows.sort(key=lambda x: (not x["has_cn_peer"], -x["ips"]))
    out = {
        "generated_from": raw.get("generated_at") if isinstance(raw, dict) else None,
        "min_ips": args.min_ips,
        "total_asn": len(rows),
        "with_cn_peer": sum(1 for r in rows if r["has_cn_peer"]),
        "asns": rows,
    }
    with open(os.path.join(BASE, "asn_report.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    with_peer = [r for r in rows if r["has_cn_peer"]]
    print(f"有中國骨幹 peer：{len(with_peer)} / {len(rows)}")
    print(f"報告已寫入 asn_report.json")


if __name__ == "__main__":
    main()
