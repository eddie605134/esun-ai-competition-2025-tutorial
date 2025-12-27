#!/bin/bash
# 簡化執行腳本 (類似 npm run)
# 使用方式: ./run.sh start, ./run.sh amount, 等等

case "$1" in
  start|analyze)
    echo "執行完整分析..."
    uv run python run_analysis.py
    ;;
  stats)
    echo "執行整體統計分析..."
    uv run python analysis_1_basic_stats.py
    ;;
  amount)
    echo "執行交易金額分析..."
    uv run python analysis_2_amount.py
    ;;
  direction)
    echo "執行交易方向分析..."
    uv run python analysis_3_direction.py
    ;;
  time)
    echo "執行時間與對象分析..."
    uv run python analysis_4_time_counterparty.py
    ;;
  timeseries)
    echo "執行時間序列分析..."
    uv run python analysis_5_timeseries.py
    ;;
  eda)
    echo "執行探索性資料分析 (EDA)..."
    uv run python eda_analysis.py
    ;;
  f1|score)
    echo "計算 F1-score..."
    uv run python calculate_f1_score.py
    ;;
  install)
    echo "安裝依賴套件..."
    uv sync
    ;;
  clean)
    echo "清除輸出資料夾..."
    rm -rf outputs/
    echo "✓ 已清除 outputs/ 資料夾"
    ;;
  *)
    echo "可用指令 (類似 npm scripts):"
    echo "  ./run.sh install      - 安裝依賴套件"
    echo "  ./run.sh start        - 執行完整分析"
    echo "  ./run.sh analyze      - 執行完整分析 (別名)"
    echo "  ./run.sh eda          - 執行探索性資料分析 (EDA)"
    echo "  ./run.sh stats        - 執行整體統計分析"
    echo "  ./run.sh amount       - 執行交易金額分析"
    echo "  ./run.sh direction    - 執行交易方向分析"
    echo "  ./run.sh time         - 執行時間與對象分析"
    echo "  ./run.sh timeseries   - 執行時間序列分析"
    echo "  ./run.sh f1           - 計算 F1-score (需要 ../result.csv)"
    echo "  ./run.sh clean        - 清除輸出資料夾"
    echo ""
    echo "範例: ./run.sh start"
    ;;
esac
