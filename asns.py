#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""asns.py — 中國線路優化（優選）ASN 清單。split_json.py 同 reclassify_asn.py 共用。

2026-12-06 重寫：由「ASN 白名單」改為「有中國優化線路」為準則，逐粒實測。

保留理由：直接 peer 中國三大骨幹（CN2 / CUII / CMI / CTGNet / CUG），
或 2026-12-06 ping.pe 實測對中國節點有真優化（延遲/丟包同時合格）。

已剔除（實測證據）：
- AS906 DMIT、AS25820 IT7（CN2 GIA 機房）：抽樣 IP 到中國 100% 被牆
- AS3258 / AS4785 xTom：實測不穩定，部分 IP 對中國 100% 被牆
- AS45102 阿里雲、AS132203 騰訊雲、AS136907 華為雲、AS21859 Zenlayer：
  中國雲廠 IP 對中國節點 100% 被牆（AS 有 CMI/CTGNet peer 但對外 IP 不通）
- AS3462 HiNet、AS9924 TFN（台灣）：對中國非優化
- AS4809 / AS9929 / AS58453 / AS58807 / AS10099 / AS23764：純骨幹 AS，
  all.json 內 0 個 IP，留低會令「優選 ASN」名不副實

注意：AS 對唔等於 IP 對。之後改清單前，務必抽樣 IP 用 ping.pe 實測。

想調整優選清單，淨係改呢個檔，然後：
- 有 all.json：跑 python split_json.py
- 冇 all.json：跑 python reclassify_asn.py
"""
PREFERRED_ASN = {
    # ── 香港直連（實測快，有中國骨幹 peer）──
    4760,   # HKT 香港電訊（CMI 雙向 peer；實測廣州 40ms）
    139659, # LucidCloud（CTGNet peer；實測廣州 121ms）
    9304,   # HGC 環電（CN2/CMI/CTGNet peer）
    9269,   # HKBN 香港寬頻（CMI/CTGNet peer）
    3491,   # PCCW 電訊盈科（CN2/CUII/CMI/CTGNet 全有）
}

# ASN 說明（README「納入清單」用）：ASN → (分類, 說明)
ASN_INFO = {
    4760: ("香港直連", "HKT 香港電訊（CMI 雙向，實測最快）"),
    139659: ("香港直連", "LucidCloud（CTGNet，實測廣州 121ms）"),
    9304: ("香港直連", "HGC 環電（CN2/CMI/CTGNet）"),
    9269: ("香港直連", "HKBN 香港寬頻（CMI/CTGNet）"),
    3491: ("香港直連", "PCCW 電訊盈科（CN2/CUII/CMI/CTGNet）"),
}
