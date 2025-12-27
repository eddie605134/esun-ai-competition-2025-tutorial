# 使用 uv 建立環境安裝指南

本指南將一步一步教你如何使用 uv 建立並啟動專案環境。

## 前置需求

確保你已經安裝 uv。如果還沒安裝，請執行：

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或使用 brew (macOS)
brew install uv
```

## 步驟 1: 進入專案資料夾

```bash
cd /Users/eddiechang/Desktop/北市大文件/上課用/影像辨識/final/my_analysis
```

或使用相對路徑（如果你目前在 final 資料夾）：

```bash
cd my_analysis
```

## 步驟 2: 使用 uv 初始化並安裝依賴

```bash
uv sync
```

這個指令會：
- 自動讀取 `pyproject.toml` 設定檔
- 建立虛擬環境（在 `.venv` 資料夾）
- 安裝所有依賴套件（pandas, matplotlib, numpy）
- 產生 `uv.lock` 鎖定檔案

**預期輸出**：
```
Using Python 3.12.x
Creating virtualenv at: .venv
Resolved X packages in Xms
...
Installed X packages in Xms
```

## 步驟 3: 啟動虛擬環境

### 方法 1: 使用 uv run（推薦）

直接使用 uv 執行程式，不需要手動啟動環境：

```bash
uv run python run_analysis.py
```

這是最簡單的方式！uv 會自動在虛擬環境中執行程式。

### 方法 2: 手動啟動虛擬環境

如果你想進入虛擬環境的 shell：

```bash
# macOS/Linux
source .venv/bin/activate

# 啟動後，命令提示字元會變成：
# (.venv) username@hostname:~/my_analysis$
```

啟動環境後，你可以直接執行：

```bash
python run_analysis.py
```

## 步驟 4: 執行分析程式

### 執行完整分析（推薦）

**方法 1 - 使用簡化指令（類似 npm run）：**
```bash
uv run start
# 或
uv run analyze
```

**方法 2 - 使用完整指令：**
```bash
uv run python run_analysis.py
```

**方法 3 - 在啟動環境後：**
```bash
python run_analysis.py
```

### 執行單一分析模組

我們設定了類似 npm scripts 的簡化指令：

```bash
# 只執行整體統計
uv run stats

# 只執行交易金額分析
uv run amount

# 只執行交易方向分析
uv run direction

# 只執行時間與對象分析
uv run time

# 只執行時間序列分析
uv run timeseries
```

## 步驟 5: 查看結果

執行完成後，檢查 `outputs/` 資料夾：

```bash
ls -lh outputs/
```

你會看到：
- 4 個 PNG 圖表檔案
- 1 個綜合分析報告（TXT）
- 1 個處理後的資料檔案（CSV）

## 離開虛擬環境

如果你使用方法 2 手動啟動了環境，要離開時執行：

```bash
deactivate
```

## 常用指令摘要

```bash
# 安裝/更新依賴
uv sync

# 執行程式（簡化指令，類似 npm run）
uv run start           # 執行完整分析
uv run amount          # 只執行交易金額分析
uv run direction       # 只執行交易方向分析
uv run time            # 只執行時間與對象分析
uv run timeseries      # 只執行時間序列分析
uv run stats           # 只執行整體統計

# 或使用完整指令
uv run python run_analysis.py

# 新增套件
uv add 套件名稱

# 查看已安裝套件
uv pip list

# 進入虛擬環境
source .venv/bin/activate

# 離開虛擬環境
deactivate
```

## 完整執行範例

從頭到尾的完整流程：

```bash
# 1. 進入專案資料夾
cd /Users/eddiechang/Desktop/北市大文件/上課用/影像辨識/final/my_analysis

# 2. 安裝依賴（第一次執行）
uv sync

# 3. 執行分析（使用簡化指令）
uv run start

# 4. 查看結果
ls outputs/
```

完成！就像使用 npm run start 一樣簡單！

## 疑難排解

### 問題：找不到 data 資料夾

確保資料檔案在正確的位置：
```
final/
├── data/
│   ├── acct_alert.csv
│   ├── acct_transaction.csv
│   └── acct_predict.csv
└── my_analysis/
    └── run_analysis.py
```

### 問題：uv 指令找不到

重新安裝 uv 或重啟終端機。

### 問題：Python 版本不符

確保系統有 Python 3.12 或更高版本：
```bash
python3 --version
```

## 更多資訊

- uv 官方文件: https://docs.astral.sh/uv/
- 專案 README: [README.md](README.md)
