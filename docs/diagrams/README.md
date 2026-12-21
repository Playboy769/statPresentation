# Mermaid 圖表

| 原始碼 | 輸出 | 用在 |
|---|---|---|
| `ai_workflow.mmd` | `ai_workflow.svg` | `docs/ai_workflow.md` |
| `skill_flow.mmd` | `skill_flow.svg` | `skills/return-distribution-check/SKILL.md` |
| `timeline_gantt.py` | `timeline.svg` | `index.htm` 合作歷程（甘特圖，標楷體；用 Python 直接產生 SVG，不經 Mermaid） |

重新產生 AI 流程圖與技能流程圖（需 Node.js；Chrome 已安裝時可設 `PUPPETEER_SKIP_DOWNLOAD=1` 並用 `-p` 指定瀏覽器）：

```
npx -y @mermaid-js/mermaid-cli@12.2.0 -i docs/diagrams/ai_workflow.mmd -o docs/diagrams/ai_workflow.svg -c docs/diagrams/mermaid-config.json
```

重新產生時程甘特圖：

```
python docs/diagrams/timeline_gantt.py
```

`timeline_gantt.py` 的實際進度依 git log 填寫，新增工作後在 `ACTUAL` 加一列再重跑。
