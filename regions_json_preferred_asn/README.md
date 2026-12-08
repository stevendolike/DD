# 優選 ASN（全部 Port）

**共 2,417 條** · [返回主頁](../README.md)

📥 [整合全部](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/_all.txt)

| 國家 | 條目數 | Raw URL |
|------|--------|---------|
| DE | 1,367 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/DE.txt) |
| HK | 34 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/HK.txt) |
| JP | 194 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/JP.txt) |
| KR | 34 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/KR.txt) |
| SG | 312 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/SG.txt) |
| TW | 6 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/TW.txt) |
| US | 470 | [raw](https://raw.githubusercontent.com/stevendolike/DD/main/regions_json_preferred_asn/US.txt) |

## 📋 納入清單

共 **24** 粒 ASN（改 `asns.py` 調整）

> 準則：ASN 直接 peer 中國骨幹（CN2 / CUII / CMI / CTGNet / CUG / 163 / 169 / CM），
> 且只計 HK / JP / SG / TW / KR / MO / US / DE 節點（`PREFERRED_REGIONS`）。
> 注意：ASN 有 peer ≠ 每個 IP 都通，GFW 會逐 IP 封鎖；實際可用性仍需自行驗證。

**大型雲廠**

| ASN | 說明 |
|-----|------|
| [AS9009](https://bgp.tools/as/9009) | M247（163/169/CTGNet/CUG；JP/HK/SG） |
| [AS13335](https://bgp.tools/as/13335) | Cloudflare（CMI/CTGNet；JP/KR/SG） |
| [AS14061](https://bgp.tools/as/14061) | DigitalOcean（CTGNet；SG 節點多） |
| [AS16276](https://bgp.tools/as/16276) | OVH（CMI/CTGNet；SG） |
| [AS16509](https://bgp.tools/as/16509) | AWS（163/CMI/CTGNet/CUG；JP/SG/KR） |
| [AS20473](https://bgp.tools/as/20473) | Vultr（CTGNet；JP/SG/KR） |
| [AS30058](https://bgp.tools/as/30058) | FDCservers（CTGNet；SG） |
| [AS31898](https://bgp.tools/as/31898) | Oracle Cloud（CTGNet；JP/SG/KR） |
| [AS63949](https://bgp.tools/as/63949) | Linode / Akamai（CMI/CTGNet；JP/SG） |

**中國雲廠**

| ASN | 說明 |
|-----|------|
| [AS21859](https://bgp.tools/as/21859) | Zenlayer（CMI/CTGNet/CUG） |
| [AS45102](https://bgp.tools/as/45102) | 阿里雲（163/CMI/CTGNet/CUG） |
| [AS132203](https://bgp.tools/as/132203) | 騰訊雲國際（CMI/CTGNet） |
| [AS136907](https://bgp.tools/as/136907) | 華為雲（CMI/CTGNet） |

**中小型**

| ASN | 說明 |
|-----|------|
| [AS3258](https://bgp.tools/as/3258) | xTom Japan（CTGNet/CUG；JP） |
| [AS8075](https://bgp.tools/as/8075) | Microsoft Azure（CMI/CTGNet；SG） |
| [AS8888](https://bgp.tools/as/8888) | xTom SG（163/CMI/CTGNet/CUG；SG） |
| [AS24482](https://bgp.tools/as/24482) | SG.GS（CN2/CMI/CTGNet/CUG；SG） |
| [AS25820](https://bgp.tools/as/25820) | IT7 Networks（CTGNet/CUG；JP） |
| [AS38136](https://bgp.tools/as/38136) | Akari Networks（CMI；TW/SG） |
| [AS139341](https://bgp.tools/as/139341) | ACE（CMI/CTGNet；JP/SG） |
| [AS139659](https://bgp.tools/as/139659) | LucidCloud（CTGNet；HK） |
| [AS149440](https://bgp.tools/as/149440) | Evoxt（CUG；JP/HK） |
| [AS202053](https://bgp.tools/as/202053) | UpCloud（CTGNet；SG） |

**香港直連**

| ASN | 說明 |
|-----|------|
| [AS4760](https://bgp.tools/as/4760) | HKT 香港電訊（CMI；HK） |

---
*最後更新：2026-12-08 07:27 UTC*
