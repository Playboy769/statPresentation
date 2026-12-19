# 獨立重跑紀錄

**日期**：2026-12-19（約 21:27 起）
**執行者**：3 個 AI 子代理（Claude Code subagent），各自在全新、空白的資料夾以
`git clone --branch v1.0` 取得 repo，只依 README 與 SKILL.md 操作，不讀作者本機的副本。
**注意**：這是 AI 子代理代為重跑，**不是**組員以外的真人操作；README 的可讀性對真人新手是否足夠，仍未經真人驗證。

**環境**：Windows 11、Git Bash、Python 3.14.4（全新 venv，`pip install -r requirements.txt` 全數成功，版本與 pin 一致）、R 4.6.1。

## 結果總表

| 重跑 | 範圍 | 結果 |
|---|---|---|
| A | 步驟 1 線上分析、步驟 2 R 檢核、步驟 3 單元測試 | 步驟 2 `44 / 44 checks passed`、步驟 3 `Ran 19 tests ... OK`。步驟 1 照原樣**失敗**（FRED 回 403，見下）；以 Yahoo `^VIX`、`^GSPC` 暫代 FRED 後可跑完 |
| B | 步驟 1／1' 確定性、步驟 3、步驟 4 skill | 步驟 3 OK（19 項）。skill 三案例符合文件：正常案例 exit 0、旗標 `FAT_TAILS, CLUSTERING`；重複日期 exit 2（`STOPPED: 3 duplicate dates`）；過短檔 exit 2（99 筆 < 250），兩個異常案例都沒有計算任何統計量。步驟 1／1' 因 FRED 403 無法執行，**確定性未驗證** |
| C | 網站與文件 | 34 個 .html／.htm／.md 中 105 個相對連結，0 個壞連結；GitHub Pages 抽查 12 個檔案（首頁、報告、簡報、LICENSE、renv.lock、文件、3 張 SVG）全部 HTTP 200；`md_to_html.py` 重產的 HTML 與已提交版本只差換行符號；`r/renv.lock` 為合法 JSON，含 MASS 與 jsonlite |

## 與 README 預期輸出的差異（重跑 A，資料延伸到 2026-12-18）

| 項目 | README（11-24 下載） | 重跑 |
|---|---|---|
| 訓練期 n／sd | 1400／1.2836% | 1400／1.2685% |
| 超額峰態 | 11.89 | 12.38 |
| 樣本外 k=3 | observed 0.0100、常態低估 x3.70 | observed 0.0100、x3.70（相同） |
| 2,000 日視窗超出 3σ | 30／預期 5.4 | 29／預期 5.4 |

數字隨資料視窗滾動小幅移動，結論方向不變：三視窗皆拒絕常態，3σ 極端日約為常態預期的 5 倍以上。
重跑 A 的 VIX 與指數改用 Yahoo 資料，**VIX 條件分析（17.8% vs 1.3%）未在重跑中驗證**。

## 發現的問題與處理

| # | 問題 | 處理 |
|---|---|---|
| 1 | FRED `fredgraph.csv` 對這台電腦回 403（Akamai 封鎖；FRED 首頁正常）。`run_all.py` 先抓 VIX，失敗就整支中斷，SPY 也算不出來 | 屬外部網路限制，程式未改（改用其他資料來源會改變分析口徑）。README「已知問題」加註，並說明可換網路重試 |
| 2 | 全新 clone 沒有 `data/raw/`，`--offline` 無法第一次就用 | README 註明必須先成功跑過步驟 1 |
| 3 | Git Bash 找不到 `Rscript` | README 補上 PATH 說明與完整路徑範例 |
| 4 | 步驟 4 的 `make_test_inputs.py` 需要 2330.TW 的 raw，預設只抓 SPY | README 補上先跑 `python python/run_all.py --tickers 2330.TW` |
| 5 | venv 啟動只寫了 cmd 與 macOS/Linux 寫法 | README 補 Git Bash 寫法 |
| 6 | Windows（autocrlf）重跑 `md_to_html.py` 會讓 git 顯示 HTML 有改動（只差換行） | 記錄於此，未改 |
| 7 | 步驟 5 活頁簿對帳未在重跑中測試（需 Excel） | 維持選用 |

## 尚待真人驗證

- 在 FRED 可連線的網路下，重跑步驟 1、1' 並比對兩次輸出是否逐位元相同。
- 由組員以外的真人照 README 操作一次。
