# Mermaid 圖表

| 原始碼 | 輸出 | 用在 |
|---|---|---|
| `ai_workflow.mmd` | `ai_workflow.svg` | `docs/ai_workflow.md` |
| `skill_flow.mmd` | `skill_flow.svg` | `skills/return-distribution-check/SKILL.md` |
| `timeline.mmd` | `timeline.svg` | `index.htm` 合作歷程 |

重新產生（需 Node.js；Chrome 已安裝時可設 `PUPPETEER_SKIP_DOWNLOAD=1` 並用 `-p` 指定瀏覽器）：

```
npx -y @mermaid-js/mermaid-cli@12.2.0 -i docs/diagrams/timeline.mmd -o docs/diagrams/timeline.svg -c docs/diagrams/mermaid-config.json
```

`timeline.mmd` 的實際進度依 git log 填寫，新增工作後要手動更新再重新產生。
