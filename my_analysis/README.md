# 警示帳戶交易行為分析

這是一個完整的警示帳戶交易行為分析專案，根據玉山人工智慧公開挑戰賽的資料進行深入分析。

## 專案結構

```
my_analysis/
├── README.md                          # 本說明文件
├── EDA_GUIDE.md                       # EDA 探索性資料分析指南
├── run_analysis.py                    # 主執行程式（執行所有分析）
├── data_loader.py                     # 資料載入與前處理模組
├── eda_analysis.py                    # EDA 探索性資料分析
├── analysis_1_basic_stats.py         # 分析 1.1: 整體統計
├── analysis_2_amount.py               # 分析 1.2: 交易金額分析（含圖表）
├── analysis_3_direction.py            # 分析 1.3: 交易方向分析（含圖表）
├── analysis_4_time_counterparty.py   # 分析 1.5: 初步時間與對象分析（含圖表）
├── analysis_5_timeseries.py          # 分析 2.1: 時間序列分析（含圖表）
├── run.sh                             # Shell 執行腳本（類似 npm run）
├── Makefile                           # Make 指令檔
└── outputs/                           # 輸出資料夾（執行後自動產生）
    ├── alert_transactions_before_alert.csv        # 處理後的交易資料
    ├── eda_comprehensive_analysis.png             # EDA 綜合分析圖表（9張圖）
    ├── 1_2_transaction_amount_analysis.png        # 交易金額分析圖表
    ├── 1_3_transaction_direction_analysis.png     # 交易方向分析圖表
    ├── 1_5_time_counterparty_analysis.png         # 時間與對象分析圖表
    ├── 2_1_timeseries_analysis.png                # 時間序列分析圖表
    └── analysis_summary_report.txt                # 綜合分析報告
```

## 分析內容

本專案包含以下分析模組：

### EDA - 探索性資料分析

**全面性的資料探索，建議最先執行**

- 資料集基本資訊（筆數、欄位、缺失值）
- 警示帳戶時間分佈
- 交易金額統計分析
- 交易通路分佈（ATM、行動銀行、網路銀行等）
- 幣別分析
- 帳戶類型分析（玉山 vs 他行）
- 自我轉帳分析
- 交易日期分佈
- **產生 9 張綜合視覺化圖表**

**執行指令**：
```bash
./run.sh eda
# 或
make eda
```

**詳細說明**：請參閱 [EDA_GUIDE.md](EDA_GUIDE.md)

---

### 深入分析模組（針對警示帳戶）

以下五項分析專注於警示帳戶在被標記前的交易行為：

### 1.1 整體統計
- 總交易筆數
- 獨立警示帳戶數量
- 平均每帳戶交易筆數
- **核心發現**：了解警示帳戶的基本活躍度

### 1.2 交易金額分析（含圖表）
- 交易金額的統計指標（平均數、中位數、標準差等）
- 四張視覺化圖表：
  - 交易金額分佈直方圖（原始尺度）
  - 交易金額分佈直方圖（對數尺度）
  - 交易金額箱型圖
  - 交易金額累積分佈圖
- **核心發現**：交易金額分佈極度右偏，大部分為小額但有極端大額交易

### 1.3 交易方向分析（含圖表）
- 警示帳戶作為付款方 vs 收款方的比例
- 兩張視覺化圖表：
  - 交易方向比例圓餅圖
  - 交易方向比較長條圖
- **核心發現**：警示帳戶作為收款方的次數遠多於付款方（超過60%），符合人頭帳戶特徵

### 1.5 初步時間與對象分析（含圖表）
- 平均交易發生時間（距離警示日天數）
- 警示前7天內交易佔比
- 每個帳戶的交易對象數量分析
- 四張視覺化圖表：
  - 交易發生時間分佈
  - 警示前各時間段交易分佈圓餅圖
  - 每個警示帳戶的交易對象數分佈
  - 交易對象數分佈（對數尺度）
- **核心發現**：交易活動在接近警示日時顯著增加，部分帳戶為資金匯集中心

### 2.1 時間序列分析 — 風暴前的集結（含圖表）
- 警示前15日的每日交易活動統計
- 7日滾動平均分析
- 四張視覺化圖表：
  - 每日交易筆數趨勢線圖
  - 每日交易總額趨勢線圖
  - 各天交易筆數長條圖（按時間區段上色）
  - 累積趨勢圖（雙軸）
- **核心發現**：警示前最後一天交易活動達到頂峰，呈現「最後的瘋狂」模式

## 使用方式

### 快速開始（推薦）

```bash
# 1. 進入資料夾
cd my_analysis

# 2. 安裝依賴（第一次執行）
uv sync

# 3. 執行分析（類似 npm run start）
./run.sh start
# 或使用 make
make start
```

### 1. 執行完整分析

**方法 A - 使用 shell script（最簡單，類似 npm run）：**
```bash
./run.sh start
# 或
./run.sh analyze
```

**方法 B - 使用 Makefile：**
```bash
make start
```

**方法 C - 使用完整 uv 指令：**
```bash
uv run python run_analysis.py
```

**方法 D - 手動啟動環境後執行：**
```bash
source .venv/bin/activate
python run_analysis.py
deactivate
```

執行後會：
- 載入並處理資料
- 執行所有五項分析
- 產生所有圖表（PNG格式）
- 產生綜合分析報告（TXT格式）
- 所有結果儲存在 `outputs/` 資料夾

### 2. 執行單一分析

**使用 shell script（推薦）：**
```bash
./run.sh eda           # 執行 EDA 探索性資料分析
./run.sh stats         # 只執行 1.1 整體統計
./run.sh amount        # 只執行 1.2 交易金額分析
./run.sh direction     # 只執行 1.3 交易方向分析
./run.sh time          # 只執行 1.5 時間與對象分析
./run.sh timeseries    # 只執行 2.1 時間序列分析
```

**使用 Makefile：**
```bash
make eda               # 執行 EDA 探索性資料分析
make stats
make amount
make direction
make time
make timeseries
```

**使用完整 uv 指令：**
```bash
uv run python analysis_2_amount.py
uv run python analysis_5_timeseries.py
```

## 資料需求

本專案需要以下 CSV 檔案（位於 `../data/` 資料夾）：
- `acct_alert.csv` - 警示帳戶資料
- `acct_transaction.csv` - 交易資料

## 依賴套件

```
pandas
matplotlib
numpy
```

安裝方式：
```bash
pip install pandas matplotlib numpy
```

或使用專案的虛擬環境：
```bash
cd ..
source .venv/bin/activate  # 如果使用 uv 建立的虛擬環境
```

## 輸出結果說明

### 圖表檔案
所有圖表以高解析度（300 DPI）PNG格式儲存，適合用於報告或簡報。

### 綜合報告
`analysis_summary_report.txt` 包含：
- 各項分析的數據統計
- 每項分析的核心發現與解讀
- 綜合結論與建議

### 處理後資料
`alert_transactions_before_alert.csv` 包含：
- 所有警示帳戶在被標記前的交易記錄
- 額外欄位：
  - `alert_acct`: 被標記為警示的帳戶
  - `direction`: 交易方向（incoming/outgoing）
  - `days_before_alert`: 交易發生在警示前幾天

## 核心發現總結

即將被列為警示的帳戶在事前展現出以下特徵：

1. **角色定位**：主要是資金匯集點，接收遠多於付出
2. **時間特徵**：交易活動在末期顯著加速，呈現「最後的瘋狂」模式
3. **金額特徵**：交易以小額高頻為主，但夾雜極端大額交易
4. **網絡特徵**：普遍存在「多對一」的扇入結構
5. **行為特徵**：接近警示日時交易活動急劇增加

這些發現可用於：
- 特徵工程
- 預測模型建立
- 異常交易偵測規則設計

## 參考資料

本分析參考了 `esun-ai-competition-2025-main/analysis/generated_report.md` 的見解，
並以可執行的 Python 程式碼重新實作，加入豐富的視覺化圖表與詳細解釋。

## 授權

本專案為教育用途，遵循原始資料集的使用規範。
