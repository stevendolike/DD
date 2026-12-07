#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""asns.py — 中國線路優化（優選）ASN 清單。split_json.py / reclassify_asn.py / audit_asn.py 共用。

2026-12-06 改為「ASN 篩選」：準則由「逐個 IP 實測」改為「該 ASN 是否直接
peer 中國運營商骨幹」。理由：
  - 中國優化與否由上游互聯決定（AS 級別），逐 IP 抽樣只能反映單點。
  - ping.pe 樣本會隨機抽 IP，同一 ASN 不同 IP 結果差異極大，不能作 AS 級判準。

納入準則（任一）：
  1. 直接 peer 中國骨幹：CN2(4809) / CUII(9929) / CMI(58453,58807) /
     CTGNet(23764) / CUG(10099) / 163(4134) / 169(4837) / CM(9808)
  2. 在 HK/JP/SG/TW/KR 有節點（地理上對中國可優化）
  並在 all.json 內有 >= 3 個 IP（空清單 ASN 不納入）。

注意：ASN 有 peer ≠ 每個 IP 都通。GFW 會逐 IP 封鎖，實際可用性仍需抽樣驗證。
完整審計見 asn_report.json（由 audit_asn.py 產生）。
"""
PREFERRED_ASN = {
    # ── 大型雲廠（CTGNet/CMI/CUG peer，鄰近節點多）──
    14061,   # DigitalOcean（CTGNet；SG 152 IP）
    20473,   # Vultr（CTGNet；JP/SG/KR）
    31898,   # Oracle Cloud（CTGNet；JP/SG/KR）
    16276,   # OVH（CMI/CTGNet；SG）
    63949,   # Linode/Akamai（CMI/CTGNet；JP/SG）
    16509,   # AWS（163/CMI/CTGNet/CUG；JP/SG/KR）
    30058,   # FDCservers（CTGNet；SG）
    9009,    # M247（163/169/CTGNet/CUG；JP/HK/SG）
    13335,   # Cloudflare（CMI/CTGNet；JP/KR/SG）
    # ── 中國雲廠（CMI/CTGNet peer）──
    132203,  # 騰訊雲國際（CMI/CTGNet）
    45102,   # 阿里雲（163/CMI/CTGNet/CUG）
    21859,   # Zenlayer（CMI/CTGNet/CUG）
    136907,  # 華為雲（CMI/CTGNet）
    # ── 中小型（有骨幹 peer，鄰近節點少）──
    149440,  # Evoxt（CUG；JP/HK）
    139659,  # LucidCloud（CTGNet；HK 22 IP）
    202053,  # UpCloud（CTGNet；SG）
    25820,   # IT7 Networks（CTGNet/CUG；JP）
    8075,    # Microsoft Azure（CMI/CTGNet；SG）
    38136,   # Akari Networks（CMI；TW/SG）
    139341,  # ACE（CMI/CTGNet；JP/SG）
    3258,    # xTom Japan（CTGNet/CUG；JP）
    8888,    # xTom SG（163/CMI/CTGNet/CUG；SG）
    24482,   # SG.GS（CN2/CMI/CTGNet/CUG；SG）
    4760,    # HKT（CMI；HK）
}

# 優選 ASN 只計指定地區嘅 IP（預設鄰近 + 用戶指定 US/DE）：
# 即使 ASN 有 CTGNet/CMI peer，佢喺歐洲/美國嘅 IP 對中國未必優化，
# 但用戶明確要求保留 US/DE，故納入（品質自負）。
PREFERRED_REGIONS = {"HK", "JP", "SG", "TW", "KR", "MO", "US", "DE"}

# ASN 說明（README「納入清單」用）：ASN → (分類, 說明)
ASN_INFO = {
    14061: ("大型雲廠", "DigitalOcean（CTGNet；SG 節點多）"),
    20473: ("大型雲廠", "Vultr（CTGNet；JP/SG/KR）"),
    31898: ("大型雲廠", "Oracle Cloud（CTGNet；JP/SG/KR）"),
    16276: ("大型雲廠", "OVH（CMI/CTGNet；SG）"),
    63949: ("大型雲廠", "Linode / Akamai（CMI/CTGNet；JP/SG）"),
    16509: ("大型雲廠", "AWS（163/CMI/CTGNet/CUG；JP/SG/KR）"),
    30058: ("大型雲廠", "FDCservers（CTGNet；SG）"),
    9009: ("大型雲廠", "M247（163/169/CTGNet/CUG；JP/HK/SG）"),
    13335: ("大型雲廠", "Cloudflare（CMI/CTGNet；JP/KR/SG）"),
    132203: ("中國雲廠", "騰訊雲國際（CMI/CTGNet）"),
    45102: ("中國雲廠", "阿里雲（163/CMI/CTGNet/CUG）"),
    21859: ("中國雲廠", "Zenlayer（CMI/CTGNet/CUG）"),
    136907: ("中國雲廠", "華為雲（CMI/CTGNet）"),
    149440: ("中小型", "Evoxt（CUG；JP/HK）"),
    139659: ("中小型", "LucidCloud（CTGNet；HK）"),
    202053: ("中小型", "UpCloud（CTGNet；SG）"),
    25820: ("中小型", "IT7 Networks（CTGNet/CUG；JP）"),
    8075: ("中小型", "Microsoft Azure（CMI/CTGNet；SG）"),
    38136: ("中小型", "Akari Networks（CMI；TW/SG）"),
    139341: ("中小型", "ACE（CMI/CTGNet；JP/SG）"),
    3258: ("中小型", "xTom Japan（CTGNet/CUG；JP）"),
    8888: ("中小型", "xTom SG（163/CMI/CTGNet/CUG；SG）"),
    24482: ("中小型", "SG.GS（CN2/CMI/CTGNet/CUG；SG）"),
    4760: ("香港直連", "HKT 香港電訊（CMI；HK）"),
}
