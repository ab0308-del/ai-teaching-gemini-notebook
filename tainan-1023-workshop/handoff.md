---
title: 交接紀錄
date: 2026-12-03
updated: 2026-12-03 10:10
by: Codex @ Mac
tags: [handoff]
---
## 目標
整理臺南師培生研習網頁簡報，沿用 AI Agent 研習的暖色插畫底圖模式。
## 已完成
- 本機現為 36 頁。Claude 原先將 PDF 重點改為文字頁、44 頁縮成 34 頁；已移除研習時間，保留提示詞內教案 40／80 分鐘。
- `backgrounds.css` 與 `images/backgrounds/agent/`：整張插畫＋深綠漸層＋亮色文字，密集比較頁保留淺底；第 1 頁維持原封面。
- 第 2 頁同步 AI Agent 的四項介紹，照片 `images/teacher-intro.jpg` 為圓形；APLS 展開為 Apple Professional Learning Specialist。
- 第 8 頁依 Google 官方 2026-12-03：免費 100 本、AI Pro 500 本，來源 50／300 個；舊每日次數改為動態 AI 用量，附官方連結。
- 第 16 頁新增「試試這些新功能」，make me a site、DOCX／PPTX／TXT 各有複製按鈕；第 17 頁新增備課轉折。
- 第 18 頁先講加入來源；第 19 頁四個複製提示詞，兩處「〔第一單元〕」標示可替換；第 21 頁移除實作範本按鈕。
- 第 24 頁加入第 4 點：來源處可直接新增記事並修改。
- 第 32 頁右側加入手機首頁原圖 `images/notebook-mobile-home.png`，可點開放大。
- 新第 33 頁「在 App 裡，下一步怎麼做？」：拍下筆記然後呢、上課錄音然後呢、新增來源有沒有更快速；接著第 34 頁文字雲、第 35 頁成果分享。
- 依指示刪除原第 36 頁延伸資源頁，原第 37 頁結尾順移為第 36 頁；目錄與頁碼同步重建。
- 第 36 頁改用使用者選定的「今天／明天／未來」與好奇心勉勵原文；移除來源分析流程、原標題與謝謝聆聽，保留勉勵原文。最後一頁已移除底圖，改為淺色背景、左側獨立藍綠色師生戶外探索插圖 `images/closing-teacher-exploration.png`（新生成，對比米白背景）與右側文字（手機上下排列）。
## 進行中
等待使用者查看本機；新增頁已檢查桌機無內容溢出、手機無橫向溢出。使用者已同意部署，正在發布目前 36 頁與所需圖片。
## 下一步
- 依使用者後續修改；部署完成後核對 GitHub Pages 線上內容。
- 改內容須改 `rebuild_slides.py`，執行 `python3 rebuild_slides.py index.backup-20261203.html index.html`。
## 注意事項
- 原版輸入備份不可覆蓋。素材已複製至本專案，不依賴 AI Agent 原資料夾。
- Windows 重建需 Python 3；預覽須保留 `backgrounds.css`、`images/`。舊 ZIP 尚未重包，交付時須重包目前 36 頁版本。
- 第 28 頁漫畫提示詞仍用《SPY×FAMILY》，是否改通用角色待使用者決定；補充頁仍在主流程。
