#!/usr/bin/env python3
"""藥物頁「## Clinical Trials Registered in the Philippines」（在地試驗表）的薄殼（PhTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「Clinical Trial Evidence」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、英文（菲律賓）字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文**；「Trial site in the Philippines」是這張表 30 站不會相同的在地欄。
機構名分隔符用「 · 」：2026-12-25 對菲律賓的試驗機構名實測，「 / 」「; 」「 | 」等候選都可能出現在機構名本身，「 · 」0 次。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run       # 只查、只印數字
  python3 scripts/build_local_trials.py --check         # gate 用（不連網）
  python3 scripts/build_local_trials.py --check-online  # 重查 CTG，確認索引（含「沒有試驗」的頁）仍然成立
  python3 scripts/build_local_trials.py --refresh       # 不連網，依既有紀錄重算表格文字（改字樣後用）
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Philippines"          # CTG AREA[LocationCountry] 與回傳 locations[].country 都是這個字串（2026-12-25 實測）
HEADING = "## Clinical Trials Registered in the Philippines"
BEFORE = [r"^## Philippines Market Information\b", r"^## Safety Considerations\b",
          r"^## Conclusion and Next Steps\b", r"^## Review Log\b", r"^## Disclaimer\b"]

TEXT = {
    "country": "the Philippines",
    "cols": ["Registry ID", "Trial title", "Phase", "Status", "Enrolment",
             "Trial site in the Philippines", "Period"],
    "lead": ("This table lists interventional clinical trials registered on ClinicalTrials.gov that name {drug} "
             "as a studied intervention and that have at least one trial site in {country}. "
             "It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials "
             "of the indications predicted by the model, with no country filter, while this table answers whether "
             "this drug has registered trials in {country}. "
             "Trial titles and site names are quoted from the registry entry and are not translated. "
             "A registered trial is not evidence that the drug works for that indication, and it does not change "
             "the evidence level or the recommendation on this page."),
    "units": {"total": ("trial found", "trials found")},
    "fac_sep": " · ",
    "fac_more": " and {n} more",
    "tail": ("Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); "
             "{total_w}, {shown} shown, ordered by phase and enrolment. Accessed {accessed}."),
    "summary": "Registered trials in {country}: {n} (selected from ClinicalTrials.gov by the country of the trial site)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在菲律賓的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("This table shows registry entries only. Registration is not evidence of efficacy, and no evidence "
             "level on this page was changed."),
}

CFG = L.Cfg(ROOT, "ph", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
