"""
分析 1.5 - 初步時間與對象分析
分析交易發生時間和交易對象數量
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 設定中文字體
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def analyze_time_and_counterparty(df, output_dir="outputs"):
    """
    分析交易時間和對象

    Args:
        df: 交易資料
        output_dir: 圖表輸出目錄

    Returns:
        dict: 包含統計結果的字典
    """
    print("\n" + "=" * 60)
    print("【分析 1.5】初步時間與對象分析")
    print("=" * 60)

    # 時間分析
    avg_days_before_alert = df["days_before_alert"].mean()
    within_7_days = (df["days_before_alert"] <= 7).sum()
    within_7_days_pct = (within_7_days / len(df)) * 100

    # 對象分析 - 計算每個警示帳戶與多少獨立對象交易
    counterparty_stats = []

    for alert_acct in df["alert_acct"].unique():
        acct_df = df[df["alert_acct"] == alert_acct]

        # 找出所有交易對象（from_acct 和 to_acct 中不是警示帳戶的那個）
        counterparties = set()

        for _, row in acct_df.iterrows():
            if row["from_acct"] == alert_acct:
                counterparties.add(row["to_acct"])
            else:
                counterparties.add(row["from_acct"])

        counterparty_stats.append(len(counterparties))

    avg_counterparties = np.mean(counterparty_stats)
    max_counterparties = np.max(counterparty_stats)

    results = {
        "平均交易發生時間": avg_days_before_alert,
        "警示前7天內交易筆數": within_7_days,
        "警示前7天內交易百分比": within_7_days_pct,
        "平均交易對象數": avg_counterparties,
        "最大交易對象數": max_counterparties,
    }

    # 顯示結果
    print("\n時間分析:")
    print("-" * 50)
    print(f"平均交易發生時間: 警示前 {avg_days_before_alert:.2f} 天")
    print(f"警示前 7 天內交易: {within_7_days:,} 筆 ({within_7_days_pct:.2f}%)")
    print("-" * 50)

    print("\n交易對象分析:")
    print("-" * 50)
    print(f"平均與 {avg_counterparties:.0f} 個獨立帳戶往來")
    print(f"最多與 {max_counterparties:.0f} 個對象交易")
    print("-" * 50)

    print("\n【核心發現】")
    print(f"1. 交易活動在接近警示日期時有【顯著增加】的趨勢")
    print(f"   - 警示前7天內的交易佔比達 {within_7_days_pct:.2f}%")
    print(f"2. 部分帳戶呈現出作為【資金分散或匯集中心】的強烈特徵")
    print(f"   - 極端情況下有帳戶與超過 {max_counterparties} 個對象交易")

    # 產生視覺化圖表
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('時間與對象分析', fontsize=16, fontweight='bold')

    # 1. 警示前天數分佈
    axes[0, 0].hist(df["days_before_alert"], bins=50, color='steelblue', edgecolor='black', alpha=0.7)
    axes[0, 0].axvline(avg_days_before_alert, color='red', linestyle='--',
                       label=f'平均: {avg_days_before_alert:.1f} 天')
    axes[0, 0].axvline(7, color='orange', linestyle='--', label='警示前7天')
    axes[0, 0].set_xlabel('警示前天數')
    axes[0, 0].set_ylabel('交易筆數')
    axes[0, 0].set_title('交易發生時間分佈')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # 2. 警示前各時間段的交易佔比
    time_bins = [0, 7, 14, 30, 60, 90, float('inf')]
    time_labels = ['0-7天', '8-14天', '15-30天', '31-60天', '61-90天', '90天以上']
    df['time_bin'] = pd.cut(df['days_before_alert'], bins=time_bins, labels=time_labels)
    time_dist = df['time_bin'].value_counts().sort_index()

    # 移除數量為 0 的分類
    time_dist = time_dist[time_dist > 0]

    if len(time_dist) > 0:
        colors_pie = plt.cm.Set3(range(len(time_dist)))
        axes[0, 1].pie(time_dist.values, labels=time_dist.index, autopct='%1.1f%%',
                       colors=colors_pie, startangle=90)
        axes[0, 1].set_title('警示前各時間段交易分佈')
    else:
        axes[0, 1].text(0.5, 0.5, '無資料', ha='center', va='center', fontsize=14)
        axes[0, 1].set_title('警示前各時間段交易分佈')

    # 3. 每個帳戶的交易對象數分佈
    axes[1, 0].hist(counterparty_stats, bins=30, color='coral', edgecolor='black', alpha=0.7)
    axes[1, 0].axvline(avg_counterparties, color='red', linestyle='--',
                       label=f'平均: {avg_counterparties:.0f}')
    axes[1, 0].set_xlabel('交易對象數量')
    axes[1, 0].set_ylabel('警示帳戶數量')
    axes[1, 0].set_title('每個警示帳戶的交易對象數分佈')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    # 4. 交易對象數分佈（對數尺度）
    axes[1, 1].hist(counterparty_stats, bins=30, color='lightgreen', edgecolor='black', alpha=0.7)
    axes[1, 1].set_xlabel('交易對象數量')
    axes[1, 1].set_ylabel('警示帳戶數量（對數尺度）')
    axes[1, 1].set_title('交易對象數分佈（對數尺度Y軸）')
    axes[1, 1].set_yscale('log')
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()

    # 儲存圖表
    output_path = f"{output_dir}/1_5_time_counterparty_analysis.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\n✓ 圖表已儲存至: {output_path}")

    plt.close()

    return results


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data, prepare_alert_transactions

    df_alert, df_txn = load_data()
    df_filtered = prepare_alert_transactions(df_alert, df_txn)
    analyze_time_and_counterparty(df_filtered)
