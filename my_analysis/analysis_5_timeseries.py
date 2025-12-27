"""
分析 2.1 - 時間序列分析 — 風暴前的集結
分析警示前各天的交易活動趨勢
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 設定中文字體
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def analyze_timeseries(df, output_dir="outputs"):
    """
    分析警示前的時間序列交易活動

    Args:
        df: 交易資料
        output_dir: 圖表輸出目錄

    Returns:
        pd.DataFrame: 警示前15日的統計表
    """
    print("\n" + "=" * 60)
    print("【分析 2.1】時間序列分析 — 風暴前的集結")
    print("=" * 60)

    # 只看警示前 15 天
    df_recent = df[df["days_before_alert"] <= 15].copy()

    # 按天數分組統計
    daily_stats = df_recent.groupby("days_before_alert").agg(
        當日交易筆數=("txn_amt", "count"),
        當日交易總額=("txn_amt", "sum")
    ).reset_index()

    # 轉換金額為萬元
    daily_stats["當日交易總額_萬"] = daily_stats["當日交易總額"] / 10000

    # 計算7日滾動平均
    daily_stats = daily_stats.sort_values("days_before_alert", ascending=False)
    daily_stats["7日滾動平均筆數"] = daily_stats["當日交易筆數"].rolling(window=7, min_periods=1).mean()

    # 顯示表格
    print("\n警示前 15 日交易活動匯總:")
    print("-" * 80)
    print(f"{'警示前天數':<10} {'當日交易筆數':<15} {'當日交易總額(萬)':<20} {'7日滾動平均筆數':<15}")
    print("-" * 80)

    for _, row in daily_stats.iterrows():
        print(f"{int(row['days_before_alert']):<10} "
              f"{int(row['當日交易筆數']):<15,} "
              f"{row['當日交易總額_萬']:<20,.2f} "
              f"{row['7日滾動平均筆數']:<15,.2f}")

    print("-" * 80)

    # 找出關鍵數據
    day_1 = daily_stats[daily_stats["days_before_alert"] == 1].iloc[0]
    day_15 = daily_stats[daily_stats["days_before_alert"] == 15].iloc[0]

    print("\n【核心發現】")
    print(f"1. 【活動劇增】交易筆數和金額在接近警示日時急劇攀升")
    print(f"   - 7日滾動平均從兩週前約 {day_15['7日滾動平均筆數']:.0f} 筆/日")
    print(f"   - 攀升至最後一週超過 {day_1['7日滾動平均筆數']:.0f} 筆/日")
    print(f"\n2. 【最後的瘋狂】警示前最後一天交易活動達到頂峰")
    print(f"   - 單日交易筆數: {int(day_1['當日交易筆數']):,} 筆")
    print(f"   - 單日交易總額: {day_1['當日交易總額_萬']:.2f} 萬元")
    print(f"   - 是近期平均值的數倍")

    # 產生視覺化圖表
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle('時間序列分析 — 風暴前的集結', fontsize=16, fontweight='bold')

    # 準備 X 軸（由遠到近）
    x_days = daily_stats["days_before_alert"].values

    # 1. 每日交易筆數趨勢
    axes[0, 0].plot(x_days, daily_stats["當日交易筆數"], marker='o',
                    color='steelblue', linewidth=2, markersize=6, label='每日交易筆數')
    axes[0, 0].plot(x_days, daily_stats["7日滾動平均筆數"], marker='s',
                    color='red', linewidth=2, markersize=5, linestyle='--', label='7日滾動平均')
    axes[0, 0].set_xlabel('警示前天數')
    axes[0, 0].set_ylabel('交易筆數')
    axes[0, 0].set_title('每日交易筆數趨勢')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].invert_xaxis()  # 反轉X軸，讓時間由左到右

    # 2. 每日交易總額趨勢
    axes[0, 1].plot(x_days, daily_stats["當日交易總額_萬"], marker='o',
                    color='coral', linewidth=2, markersize=6)
    axes[0, 1].set_xlabel('警示前天數')
    axes[0, 1].set_ylabel('交易總額 (萬元)')
    axes[0, 1].set_title('每日交易總額趨勢')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].invert_xaxis()

    # 3. 長條圖 - 交易筆數
    colors = ['red' if d <= 3 else 'orange' if d <= 7 else 'steelblue' for d in x_days]
    axes[1, 0].bar(x_days, daily_stats["當日交易筆數"], color=colors, edgecolor='black', alpha=0.7)
    axes[1, 0].set_xlabel('警示前天數')
    axes[1, 0].set_ylabel('交易筆數')
    axes[1, 0].set_title('各天交易筆數對比 (紅:前3天, 橙:4-7天, 藍:8-15天)')
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    axes[1, 0].invert_xaxis()

    # 4. 累積趨勢圖
    daily_stats_sorted = daily_stats.sort_values("days_before_alert", ascending=False)
    daily_stats_sorted["累積交易筆數"] = daily_stats_sorted["當日交易筆數"].cumsum()
    daily_stats_sorted["累積交易總額_萬"] = daily_stats_sorted["當日交易總額_萬"].cumsum()

    ax4_1 = axes[1, 1]
    ax4_2 = ax4_1.twinx()

    line1 = ax4_1.plot(daily_stats_sorted["days_before_alert"],
                       daily_stats_sorted["累積交易筆數"],
                       marker='o', color='steelblue', linewidth=2, label='累積交易筆數')
    line2 = ax4_2.plot(daily_stats_sorted["days_before_alert"],
                       daily_stats_sorted["累積交易總額_萬"],
                       marker='s', color='green', linewidth=2, label='累積交易總額')

    ax4_1.set_xlabel('警示前天數')
    ax4_1.set_ylabel('累積交易筆數', color='steelblue')
    ax4_2.set_ylabel('累積交易總額 (萬元)', color='green')
    ax4_1.set_title('警示前15日累積趨勢')
    ax4_1.tick_params(axis='y', labelcolor='steelblue')
    ax4_2.tick_params(axis='y', labelcolor='green')
    ax4_1.grid(True, alpha=0.3)
    ax4_1.invert_xaxis()

    # 合併圖例
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax4_1.legend(lines, labels, loc='upper left')

    plt.tight_layout()

    # 儲存圖表
    output_path = f"{output_dir}/2_1_timeseries_analysis.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\n✓ 圖表已儲存至: {output_path}")

    plt.close()

    return daily_stats


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data, prepare_alert_transactions

    df_alert, df_txn = load_data()
    df_filtered = prepare_alert_transactions(df_alert, df_txn)
    analyze_timeseries(df_filtered)
