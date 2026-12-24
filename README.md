# 黎曼圓規：宇宙平衡漩渦 | The Riemann Compass

> **「幾何唔止係世界嘅語言，係成個宇宙嘅語言。」**  
> *"Geometry is not merely the language of the world — it is the language of the universe."*

🌐 **Live Web Game (GitHub Pages):** [https://livingmoss852-spec.github.io/riemann-compass/](https://livingmoss852-spec.github.io/riemann-compass/)

![The Riemann Compass Visual Overview](preview.svg)

**The Riemann Compass（黎曼圓規）** 係一個零門檻、開源嘅互動幾何遊戲同視覺實驗室（粵繁／英文雙語切換）。唔需要背任何高深代數術語，中一二學生同任何對設計、黃金比例、直線與曲線有興趣嘅人，都可以親手扭動「角尺」同「圓規」，喺 60 秒內用肉眼睇明困擾人類 167 年嘅 **黎曼猜想（Riemann Hypothesis）**。

An open-source, zero-jargon interactive web game & Python visual lab (Cantonese / Traditional Chinese & English) that translates the **Riemann Hypothesis** into pure compass-and-ruler geometry anyone can play, hear, and understand.

---

## 🎮 三大互動關卡 | Three Interactive Levels

1. **🎯 關卡一：黎曼圓規尋寶遊戲 (Zero Hunter & Mirror Twins)**
   - 實時運算 **50 支旋轉圓規機械連桿**（Borwein 交錯加速算法，精度達 $<10^{-8}$，預計算三角函數表令每條軌跡運算只需 `~0.6 ms`）。
   - 同步顯示主漩渦 `x` 與黎曼對稱雙生線 `1 - x`：當你偏離 `0.500` 時，兩條軌跡會分裂失衡、永遠無法同時命中原點 `(0,0)`；唯獨對準 **`x = 1/2 (0.500)`** 黃金中軸線，雙線瞬間合體並逐一刺穿紅心！
   - 內置 **Web Audio 宇宙共鳴合成器** 及 **高清分享圖一鍵匯出**。
2. **🌊 關卡二：圓規波浪雕刻質數 (Smooth Waves Carve Primes)**
   - 將關卡一搵到嘅 1 至 30 條光滑宇宙零點波浪疊加，親眼見證光滑曲線點樣喺每個質數（`2, 3, 5, 7, 11, 13, 17, 19, 23, 29`）頭頂升起精準尖峰！
   - 內置黎曼顯式公式 $x^{\sigma - 1/2}$ 失衡模擬器。
3. **🌀 關卡三：黃金螺旋 × 六角質數輪 × 易經 64 卦對稱圓環 (Universal Spirals)**
   - 自由比較六進制質數輪（`6n ± 1` 雙黃金射線）、十進制、向日葵黃金角（`137.5°`）、烏拉姆方格螺旋，以及《易經》先天 64 卦二進制圓環（每條穿過圓心嘅直徑兩端恆為陰陽互補對偶，總和等於 `63`）。

---

## 🚀 本地執行 | Run Locally

- **網頁版**：直接用瀏覽器打開 `index.html`（單一檔案、零外部依賴、支援手機觸控縮放拖曳）。
- **Python 海報生成器**：
  ```bash
  python3 riemann_compass.py
  ```
  自動運算並輸出高清四合一圖解海報 `riemann_compass_poster.png`。

---

## 🌍 開源共創 | Open Collaboration

歡迎世界各地嘅學生、設計師、教育者同開發者提交 Issue 或 Pull Request，一齊用幾何直覺同 AI 將最深奧嘅科學知識變成每個人都玩得明嘅公共財產！

MIT License
