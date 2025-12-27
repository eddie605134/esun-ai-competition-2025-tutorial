# 快速開始指南

## 一鍵執行（類似 npm run）

```bash
# 1. 進入資料夾
cd my_analysis

# 2. 安裝依賴（第一次執行）
uv sync

# 3. 執行分析（三種方法，選一個）
./run.sh start        # 方法 1: 使用 shell script（最簡單）
make start            # 方法 2: 使用 Makefile
uv run python run_analysis.py  # 方法 3: 直接使用 uv run
```

## 所有可用指令

### 方法 1: 使用 run.sh（推薦，最像 npm）

```bash
./run.sh install      # 安裝依賴套件
./run.sh start        # 執行完整分析（所有模組）
./run.sh analyze      # 同上（別名）
./run.sh stats        # 只執行 1.1 整體統計
./run.sh amount       # 只執行 1.2 交易金額分析
./run.sh direction    # 只執行 1.3 交易方向分析
./run.sh time         # 只執行 1.5 時間與對象分析
./run.sh timeseries   # 只執行 2.1 時間序列分析
./run.sh clean        # 清除輸出資料夾
```

### 方法 2: 使用 Makefile

```bash
make install          # 安裝依賴套件
make start            # 執行完整分析
make amount           # 只執行交易金額分析
make direction        # 只執行交易方向分析
make time             # 只執行時間與對象分析
make timeseries       # 只執行時間序列分析
make clean            # 清除輸出資料夾
```

## 指令對照表（vs npm）

| npm 風格              | 本專案指令           | 說明            |
|-----------------------|----------------------|-----------------|
| `npm install`         | `./run.sh install`   | 安裝依賴        |
| `npm run start`       | `./run.sh start`     | 執行主程式      |
| `npm run dev`         | `./run.sh start`     | 執行開發版本    |
| `npm run clean`       | `./run.sh clean`     | 清除輸出        |
| `npm add package`     | `uv add package`     | 新增套件        |
| `npm list`            | `uv pip list`        | 列出已安裝套件  |

或使用 Makefile：

| npm 風格              | 本專案指令           | 說明            |
|-----------------------|----------------------|-----------------|
| `npm install`         | `make install`       | 安裝依賴        |
| `npm run start`       | `make start`         | 執行主程式      |
| `npm run clean`       | `make clean`         | 清除輸出        |

## 快速示範

```bash
# 完整流程（從安裝到執行）
cd my_analysis
./run.sh install
./run.sh start

# 或使用 make
cd my_analysis
make install
make start

# 只想看交易金額分析圖表？
./run.sh amount
# 或
make amount

# 只想看時間序列圖表？
./run.sh timeseries
# 或
make timeseries
```

就是這麼簡單！🚀
