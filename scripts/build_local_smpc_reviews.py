#!/usr/bin/env python3
"""藥物頁的「在地仿單（Health Canada product monograph）」區塊 —— CaTxGNN 薄殼（2026-12-25 建）。

共用程式在母 repo `.claude/local_smpc_lib.py` ＋ adapter `.claude/local_smpc_hcpm.py`，
由 .claude/sync_site_tools.py 同步到 `tools/txgnn/.claude/`；本檔只給兩份設定
（英文版與法文版各一份），不重複實作抓取、切段、節錄、gate。

取哪一節：產品專論的第 1 節「INDICATIONS（AND CLINICAL USE）」／「INDICATIONS（ET USAGE/UTILISATION
CLINIQUE）」。
  (1) 本站頁面已有一個作用機轉區塊，取自**美國 FDA 仿單**（2026-11-19）；產品專論的 10 ACTION AND
      CLINICAL PHARMACOLOGY 講的是同一件事，加上去是重複、不是差異化。
  (2) 第 1 節是「這個藥在加拿大核准治什麼」，頁面上原本沒有任何地方講：快速總覽的原適應症格寫
      「Not recorded in the local data」（DPD 只有 DIN、品名與狀態，沒有適應症文字）。
  (3) 核准適應症各國真的不一樣，是 30 站之間最不會重複的一段文字。

**英文與法文兩份都收**（用戶 2026-12-25 決定）：加拿大的產品專論英文版與法文版是兩份各自發布的
PDF（同一個 drug_code，DPD 產品頁的 lang=eng／lang=fra 指到不同檔案）。法文產品專論是別站完全沒有的
文字，也是本站最有價值的在地素材。頁面上兩個區塊各自寫明是哪一份、哪個語言、哪個網址；
只有英文版取得到時就照實只放英文版，法文那一邊列進待查清單（source＝`local smpc (fr)`）。
不翻譯（兩邊都照原文引用）。

鍵：`snapshots/ca_licenses.json.gz` 的 own（DIN）→ DPD API 的 drug_identification_number 完全比對；
對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。只用 class=Human、單一活性成分的 DIN。

用法：
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> [--dry-run] [--out x.json] [藥 ...]
  python3 scripts/build_local_smpc_reviews.py --list     # 只列公開頁有沒有區塊（不連網）
  python3 scripts/build_local_smpc_reviews.py --check    # gate 用（不連網）
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> --verify   # 對原始 PDF 重新切段複查
  （英文版、法文版依序各跑一次；`--out` 會寫成 <檔名>.en.json、<檔名>.fr.json）
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_hcpm  # noqa: E402,F401  （import 就註冊 adapter「hc-pm」）

DOCS = ROOT / "docs"

# 產品專論第 1 節的標題：舊格式「INDICATIONS AND CLINICAL USE」、新格式「1 Indications」（大小寫混用）。
# 封面「RECENT MAJOR LABEL CHANGES」表與每頁的頁眉是「1 Indications … 09/2024」（後面跟日期），
# 所以標題後面**不准有日期**，行尾就要結束——2026-12-25 以 12 份實際 PM 校準過（4 份一開始被封面表吃掉）。
# 2026-12-25 複查補：標題還有「INDICATIONS AND CLINICAL USES」（複數）與舊格式的
# 「INDICATIONS AND USAGE」；原本的寫法照舊比得到（只多加兩種結尾，行尾仍不准有別的字，
# 目錄那種「INDICATIONS AND CLINICAL USE .......」才不會被當成標題）。
HEAD_EN = re.compile(r"^[ \t\x0c]*(?:1[.)]?[ \t]+)?INDICATIONS?"
                     r"(?:[ \t]+AND[ \t]+(?:CLINICAL[ \t]+USES?|USAGE))?[ \t]*:?[ \t]*$", re.M | re.I)
NEXT_EN = re.compile(r"^[ \t\x0c]*(?:1\.1[.)]?[ \t]+\S|(?:2[.)]?[ \t]+)?CONTRA-?INDICATIONS\b)", re.M | re.I)
# 2026-12-25 複查補：法文標題的複數與「EMPLOI」寫法（INDICATIONS ET USAGES CLINIQUES、
# ET UTILISATIONS CLINIQUES、ET EMPLOI CLINIQUE）；原本的寫法照舊比得到。
HEAD_FR = re.compile(r"^[ \t\x0c]*(?:1[.)]?[ \t]+)?INDICATIONS?"
                     r"(?:[ \t]+ET[ \t]+(?:USAGES?|UTILISATIONS?|EMPLOIS?)[ \t]+CLINIQUES?)?[ \t]*:?[ \t]*$", re.M | re.I)
NEXT_FR = re.compile(r"^[ \t\x0c]*(?:1\.1[.)]?[ \t]+\S|(?:2[.)]?[ \t]+)?CONTRE-?INDICATIONS\b)", re.M | re.I)

EXCERPT = {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100, "max_lines": 8,
           "min_total": 8, "drop_tail_fragment": True}
# 頁首頁尾（產品專論每頁都印）：不是段落內容，節錄要跳過
JUNK = re.compile(r"^(?:Page\s*\d|.*Product Monograph\s*$|.*Monographie de produit\s*$|"
                  r"Monographie d|.*Page \d+ (?:of|de) \d+\s*$|Date of (?:Initial )?Approval|"
                  r"Date d.approbation|Control(?:led)? (?:No|Number)|N° de contrôle)", re.I)
BEFORE = [r"^## Cytotoxicity\b", r"^## Safety Considerations\b",
          r"^## Conclusion and Next Steps\b", r"^## Review Log\b", r"^## Disclaimer\b"]

COMMON = {
    "site": "CaTxGNN",
    "adapter": "hc-pm",
    "before": BEFORE,
    "excerpt_opts": EXCERPT,
    "junk_re": JUNK,
    "snapshot": ROOT / "snapshots" / "ca_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    # 切段結果（整段原文＋來源 PDF 的 sha256）：gate 用它把區塊重算一次；--verify 會對原始 PDF 複查
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "max_candidates": 6,
    "source_title": "{product} — product monograph ({regulator})",
    # 待查清單的說明字樣（共用程式的預設是荷蘭文，試點站 NlTxGNN 用的；本站是英文站，自己給一份）
    "why_no_key": "no {key} for this drug in {snap}",
    "none_label": "(none)",
    "why_unusable": "(section {section} has no usable text)",
    "method": ("scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 "
               "tools/txgnn/.claude/local_smpc_lib.py＋adapter local_smpc_hcpm.py）"),
}

CFG_EN = dict(COMMON, **{
    "label": "在地仿單（加拿大產品專論，英文）區塊",
    "lang": "en-CA",
    "pm_lang": "eng",
    "prefix": "ca-lsmpc",
    "key_name": "DIN",
    "heading": "## Approved Indications in Canada",
    "section": "1 INDICATIONS",
    "head_re": HEAD_EN,
    "next_re": NEXT_EN,
    "indication_words": re.compile(
        r"indicated|indication|treatment|treat\b|prevention|prophylaxis|relief|relieve|management|"
        r"symptomatic|adjunct|therapy|used (?:in|for|as)|for the (?:treatment|prevention|relief|management)|"
        r"in (?:patients|adults|children)|contraception|anaesthe|anesthe|analgesi|immuni[sz]ation|"
        r"vaccination|replacement|supplement|diagnos|is of value", re.I),
    "not_indication": re.compile(r"^\s*(?:Dose|Dosage|Contra-?indications|Hypersensitivity to|Do not |"
                                 r"Serious Warnings|Special warnings|Recommended Dose|Administration)", re.I),
    "doc_lang_re": re.compile(r"PRODUCT MONOGRAPH|INDICATIONS AND CLINICAL USE|DOSAGE AND ADMINISTRATION|"
                              r"ACTION AND CLINICAL PHARMACOLOGY", re.I),
    "why_wrong_lang": "not an English product monograph",
    "why_no_section": "no section {section} in this product monograph",
    "uncertain_source": "local smpc",
    "uncertain_issue": "No English Health Canada product monograph section 1 (Indications) could be found for this page",
    "via": "Health Canada DPD API (drugproduct) + DPD product page (lang=eng) + product monograph PDF",
    "lead": ("The text below is quoted verbatim from section {section} of the English Health Canada product "
             "monograph for {product} (DIN {licence_id}), as published by {regulator}. It is the indication "
             "approved in Canada for that product itself — not a prediction on this page. Other products "
             "containing the same active ingredient may have different approved indications."),
    "tail": ("Source: [{title}]({url}), section {section}; DIN {licence_id}; product monograph date "
             "{doc_date}; accessed {accessed}."),
    "summary": "Section {section} of the English Canadian product monograph for {product} added as a quotation",
    "finding": ("頁面原本沒有加拿大核准適應症的原文（快速總覽的原適應症格寫「Not recorded in the local data」）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 Health Canada 產品專論（英文版）第 1 節原文節錄"
                "補上一個區塊，附可點的出處、DIN、專論日期與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("The approved indication was not in the data compiled for this report; this section quotes "
             "section {section} of the English product monograph published by {regulator}."),
    "reason_no_candidate": ("no single-ingredient human DIN with an English product monograph among the {n} "
                            "DIN(s) of this drug in the Drug Product Database"),
    "reason_no_section": ("no English product monograph with a usable section {section} could be retrieved for the DINs of this drug (see searched)"),
})

CFG_FR = dict(COMMON, **{
    "label": "在地仿單（加拿大產品專論，法文）區塊",
    "lang": "fr-CA",
    "pm_lang": "fra",
    "prefix": "ca-lsmpcfr",
    "key_name": "DIN",
    "heading": "## Approved Indications in Canada (French product monograph)",
    "section": "1 INDICATIONS",
    "head_re": HEAD_FR,
    "next_re": NEXT_FR,
    # 法文版的適應症字樣（節錄要真的是適應症內容，程式判定、不靠人讀）
    "indication_words": re.compile(
        r"indiqué|indication|traitement|traiter|prévention|prophylaxie|soulage|prise en charge|"
        r"symptomatique|appoint|adjuvant|thérapie|utilisé (?:dans|pour|comme)|chez (?:les|des) (?:patients|adultes|enfants)|"
        r"contracept|anesthés|analgési|immunisation|vaccination|substitution|supplément|diagnost|"
        r"est utile dans", re.I),
    "not_indication": re.compile(r"^\s*(?:Posologie|Contre-?indications|Hypersensibilité|Ne pas |"
                                 r"Mises en garde|Dose recommandée|Administration)", re.I),
    "doc_lang_re": re.compile(r"MONOGRAPHIE DE PRODUIT|INDICATIONS ET (?:USAGE|UTILISATION) CLINIQUE|"
                              r"POSOLOGIE ET ADMINISTRATION|CONTRE-INDICATIONS", re.I),
    "prefer_prefix": "ca-lsmpc-",   # 法文版盡量跟英文版引用同一個 DIN 的產品
    "why_wrong_lang": "not a French product monograph",
    "why_no_section": "no section {section} in this product monograph",
    "uncertain_source": "local smpc (fr)",
    "uncertain_issue": "No French Health Canada product monograph section 1 (Indications) could be found for this page",
    "via": "Health Canada DPD API (drugproduct) + DPD product page (lang=fra) + product monograph PDF",
    "lead": ("The text below is quoted verbatim, in French, from section {section} of the French-language "
             "Health Canada product monograph for {product} (DIN {licence_id}), as published by {regulator}. "
             "Health Canada publishes an English and a French product monograph separately; this is the French "
             "one. It is the indication approved in Canada for that product itself — not a prediction on this "
             "page, and not a translation made for this site."),
    "tail": ("Source: [{title}]({url}), section {section} (French product monograph); DIN {licence_id}; "
             "product monograph date {doc_date}; accessed {accessed}."),
    "summary": "Section {section} of the French Canadian product monograph for {product} added as a quotation",
    "finding": ("加拿大的產品專論英文版與法文版各自發布；法文版的核准適應症原文是本站獨有的在地素材，"
                "30 站其他站都沒有。依 Health Canada 法文產品專論第 1 節原文節錄補上一個區塊（不翻譯、照原文引用），"
                "附可點的出處、DIN、專論日期與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("This section quotes section {section} of the French-language product monograph published by "
             "{regulator}; it is the regulator's own French text, quoted verbatim and not translated here."),
    "reason_no_candidate": ("no single-ingredient human DIN with a French product monograph among the {n} "
                            "DIN(s) of this drug in the Drug Product Database"),
    "reason_no_section": ("no French product monograph with a usable section {section} could be retrieved for the DINs of this drug (see searched)"),
})

CFGS = [CFG_EN, CFG_FR]


def gate_errors():
    """gate（scripts/check_seo_docs.py）用：英文版與法文版各四項。"""
    errs = []
    for cfg in CFGS:
        errs += L.gate_errors(cfg)
    return errs


if __name__ == "__main__":
    argv = sys.argv[1:]
    rc = 0
    for cfg, sfx in ((CFG_EN, "en"), (CFG_FR, "fr")):
        a = list(argv)
        if "--out" in a:                       # --dry-run 的輸出兩種語言各一份
            i = a.index("--out")
            a[i + 1] = f"{a[i + 1]}.{sfx}.json"
        print(f"[{cfg['label']}]")
        rc |= L.main(cfg, a) or 0
    sys.exit(rc)
