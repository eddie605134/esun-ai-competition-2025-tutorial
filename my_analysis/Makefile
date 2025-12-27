# Makefile for my-analysis project
# 使用方式: make start, make amount, 等等

.PHONY: help install start analyze eda stats amount direction time timeseries f1 score clean

help:
	@echo "可用指令 (類似 npm scripts):"
	@echo "  make install      - 安裝依賴套件 (uv sync)"
	@echo "  make start        - 執行完整分析"
	@echo "  make analyze      - 執行完整分析 (別名)"
	@echo "  make eda          - 執行探索性資料分析 (EDA)"
	@echo "  make stats        - 執行整體統計分析"
	@echo "  make amount       - 執行交易金額分析"
	@echo "  make direction    - 執行交易方向分析"
	@echo "  make time         - 執行時間與對象分析"
	@echo "  make timeseries   - 執行時間序列分析"
	@echo "  make f1           - 計算 F1-score (需要 ../result.csv)"
	@echo "  make clean        - 清除輸出資料夾"

install:
	uv sync

start:
	uv run python run_analysis.py

analyze:
	uv run python run_analysis.py

stats:
	uv run python analysis_1_basic_stats.py

amount:
	uv run python analysis_2_amount.py

direction:
	uv run python analysis_3_direction.py

time:
	uv run python analysis_4_time_counterparty.py

timeseries:
	uv run python analysis_5_timeseries.py

eda:
	uv run python eda_analysis.py

f1:
	uv run python calculate_f1_score.py

score:
	uv run python calculate_f1_score.py

clean:
	rm -rf outputs/
	@echo "✓ 已清除 outputs/ 資料夾"
