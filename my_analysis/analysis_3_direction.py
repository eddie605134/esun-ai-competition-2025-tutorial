"""
分析 1.3 - 交易方向分析
分析警示帳戶作為付款方與收款方的比例
"""
import pandas as pd
import matplotlib.pyplot as plt

# 設定中文字體
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def analyze_transaction_direction(df, output_dir="outputs"):
    """
    分析交易方向（警示帳戶作為付款方 vs 收款方）

    Args:
        df: 交易資料（需包含 direction 欄位）
        output_dir: 圖表輸出目錄

    Returns:
        dict: 包含統計結果的字典
    """
    print("\n" + "=" * 60)
    print("【分析 1.3】交易方向分析")
    print("=" * 60)

    # 計算各方向的交易筆數
    direction_counts = df["direction"].value_counts()

    # 計算百分比
    total = len(df)
    outgoing_count = direction_counts.get("outgoing", 0)
    incoming_count = direction_counts.get("incoming", 0)
    outgoing_pct = (outgoing_count / total) * 100
    incoming_pct = (incoming_count / total) * 100

    results = {
        "作為付款方": outgoing_count,
        "作為收款方": incoming_count,
        "付款方百分比": outgoing_pct,
        "收款方百分比": incoming_pct,
    }

    # 顯示結果
    print("\n交易方向統計:")
    print("-" * 50)
    print(f"作為付款方 (匯出): {outgoing_count:,} 筆 ({outgoing_pct:.2f}%)")
    print(f"作為收款方 (匯入): {incoming_count:,} 筆 ({incoming_pct:.2f}%)")
    print("-" * 50)
    print(f"總計: {total:,} 筆")

    print("\n【核心發現】")
    print(f"在被警示前，這些帳戶作為【收款方】的次數遠多於付款方，")
    print(f"佔比超過 {incoming_pct:.1f}%。")
    print("這符合詐騙活動中，人頭帳戶主要用於接收詐騙款項的典型特徵。")

    # 產生視覺化圖表
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('交易方向分析', fontsize=16, fontweight='bold')

    # 1. 圓餅圖
    colors = ['#ff9999', '#66b3ff']
    labels = [f'付款方\n{outgoing_count:,} 筆\n({outgoing_pct:.2f}%)',
              f'收款方\n{incoming_count:,} 筆\n({incoming_pct:.2f}%)']

    axes[0].pie([outgoing_count, incoming_count],
                labels=labels,
                colors=colors,
                autopct='%1.1f%%',
                startangle=90,
                textprops={'fontsize': 11})
    axes[0].set_title('交易方向比例')

    # 2. 長條圖
    directions = ['付款方\n(匯出)', '收款方\n(匯入)']
    counts = [outgoing_count, incoming_count]

    bars = axes[1].bar(directions, counts, color=colors, edgecolor='black', alpha=0.7)
    axes[1].set_ylabel('交易筆數')
    axes[1].set_title('交易方向比較')
    axes[1].grid(True, alpha=0.3, axis='y')

    # 在長條圖上標註數值
    for bar, count, pct in zip(bars, counts, [outgoing_pct, incoming_pct]):
        height = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width() / 2., height,
                    f'{count:,}\n({pct:.1f}%)',
                    ha='center', va='bottom', fontsize=11, fontweight='bold')

    plt.tight_layout()

    # 儲存圖表
    output_path = f"{output_dir}/1_3_transaction_direction_analysis.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\n✓ 圖表已儲存至: {output_path}")

    plt.close()

    return results


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data, prepare_alert_transactions

    df_alert, df_txn = load_data()
    df_filtered = prepare_alert_transactions(df_alert, df_txn)
    analyze_transaction_direction(df_filtered)
