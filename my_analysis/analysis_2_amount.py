"""
分析 1.2 - 交易金額分析
分析交易金額的分佈並產生視覺化圖表
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 設定中文字體
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def analyze_transaction_amount(df, output_dir="outputs"):
    """
    分析交易金額分佈並產生圖表

    Args:
        df: 交易資料
        output_dir: 圖表輸出目錄

    Returns:
        dict: 包含統計指標的字典
    """
    print("\n" + "=" * 60)
    print("【分析 1.2】交易金額分析")
    print("=" * 60)

    # 計算統計指標
    stats = {
        "平均數": df["txn_amt"].mean(),
        "中位數": df["txn_amt"].median(),
        "標準差": df["txn_amt"].std(),
        "最小值": df["txn_amt"].min(),
        "最大值": df["txn_amt"].max(),
        "第25百分位": df["txn_amt"].quantile(0.25),
        "第75百分位": df["txn_amt"].quantile(0.75),
    }

    # 顯示統計表格
    print("\n交易金額統計 (新台幣):")
    print("-" * 40)
    print(f"{'統計指標':<15} {'金額':>15}")
    print("-" * 40)
    print(f"{'平均數':<15} {stats['平均數']:>15,.0f}")
    print(f"{'中位數':<15} {stats['中位數']:>15,.0f}")
    print(f"{'標準差':<15} {stats['標準差']:>15,.0f}")
    print(f"{'最小值':<15} {stats['最小值']:>15,.0f}")
    print(f"{'第25百分位':<15} {stats['第25百分位']:>15,.0f}")
    print(f"{'第75百分位':<15} {stats['第75百分位']:>15,.0f}")
    print(f"{'最大值':<15} {stats['最大值']:>15,.0f}")
    print("-" * 40)

    print("\n【核心發現】")
    print(f"1. 交易金額分佈極度右偏（平均值 {stats['平均數']:,.0f} 遠大於中位數 {stats['中位數']:,.0f}）")
    print(f"2. 大部分交易為小額交易，但存在少數極端大額的交易")
    print(f"3. 超過半數的交易金額低於 {stats['中位數']:,.0f} 元")

    # 產生視覺化圖表
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))
    fig.suptitle('交易金額分析 - 極度右偏分佈（小額高頻 + 少數大額）', fontsize=16, fontweight='bold')

    # 1. 交易金額分佈直方圖（完整範圍，顯示右偏）
    axes[0, 0].hist(df["txn_amt"], bins=100, color='steelblue', edgecolor='black', alpha=0.7)
    axes[0, 0].set_xlabel('交易金額 (元)', fontsize=11)
    axes[0, 0].set_ylabel('交易筆數', fontsize=11)
    axes[0, 0].set_title('【圖1】完整金額範圍 - 極度右偏', fontsize=12, fontweight='bold')
    axes[0, 0].axvline(stats['平均數'], color='red', linestyle='--', linewidth=2.5, label=f'平均: {stats["平均數"]:,.0f}元')
    axes[0, 0].axvline(stats['中位數'], color='green', linestyle='--', linewidth=2.5, label=f'中位數: {stats["中位數"]:,.0f}元')
    axes[0, 0].legend(fontsize=10, loc='upper right')
    axes[0, 0].grid(True, alpha=0.3)
    # 關鍵：限制X軸範圍到15萬，讓主要資料清楚可見
    axes[0, 0].set_xlim(0, 150000)
    # 格式化X軸，每5000元一個刻度
    axes[0, 0].ticklabel_format(style='plain', axis='x')
    axes[0, 0].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    axes[0, 0].set_xticks(np.arange(0, 150001, 5000))
    plt.setp(axes[0, 0].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)
    # 加上註解說明完整範圍
    max_amount = df["txn_amt"].max()
    pct_shown = (df[df["txn_amt"] <= 150000].shape[0] / len(df) * 100)
    axes[0, 0].text(0.55, 0.95, f'⚠️ 顯示範圍: 0-15萬元\n包含 {pct_shown:.1f}% 交易\n最大值: {max_amount:,.0f}元',
                    transform=axes[0, 0].transAxes,
                    ha='left', va='top', fontsize=10,
                    bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8, edgecolor='orange', linewidth=2))

    # 2. 交易金額分佈直方圖（只看小額，更清楚）
    small_amounts = df[df["txn_amt"] <= 100000]["txn_amt"]  # 只看10萬以下
    axes[0, 1].hist(small_amounts, bins=60, color='coral', edgecolor='black', alpha=0.7)
    axes[0, 1].set_xlabel('交易金額 (元)', fontsize=11)
    axes[0, 1].set_ylabel('交易筆數', fontsize=11)
    axes[0, 1].set_title(f'【圖2】小額交易放大（≤10萬，佔{len(small_amounts)/len(df)*100:.1f}%）', fontsize=12, fontweight='bold')
    axes[0, 1].axvline(stats['中位數'], color='green', linestyle='--', linewidth=2.5, label=f'中位數: {stats["中位數"]:,.0f}元')
    axes[0, 1].legend(fontsize=10)
    axes[0, 1].grid(True, alpha=0.3)
    # 格式化X軸，每5000元一個刻度
    axes[0, 1].ticklabel_format(style='plain', axis='x')
    axes[0, 1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    axes[0, 1].set_xticks(np.arange(0, 100001, 5000))  # 每5000元一個刻度
    plt.setp(axes[0, 1].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)

    # 3. 箱型圖
    axes[1, 0].boxplot(df["txn_amt"], vert=True, patch_artist=True,
                       boxprops=dict(facecolor='lightblue', alpha=0.7))
    axes[1, 0].set_ylabel('交易金額 (元)', fontsize=11)
    axes[1, 0].set_title('【圖3】箱型圖 - 顯示離群值', fontsize=12, fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    # 格式化Y軸，每5000元一個刻度（0-10萬），然後每50萬一個刻度
    axes[1, 0].ticklabel_format(style='plain', axis='y')
    axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    small_ticks = np.arange(0, 100001, 10000)  # 0-10萬每1萬
    large_ticks = np.arange(100000, df["txn_amt"].max() + 1, 500000)  # 10萬以上每50萬
    all_yticks = np.concatenate([small_ticks, large_ticks])
    axes[1, 0].set_yticks(all_yticks)
    plt.setp(axes[1, 0].yaxis.get_majorticklabels(), fontsize=8)
    # 添加說明
    axes[1, 0].text(0.5, 0.98, '上方點為極端大額交易',
                    transform=axes[1, 0].transAxes,
                    ha='center', va='top', fontsize=9,
                    bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7))

    # 4. 累積分佈圖
    sorted_amounts = np.sort(df["txn_amt"])
    cumulative = np.arange(1, len(sorted_amounts) + 1) / len(sorted_amounts) * 100
    axes[1, 1].plot(sorted_amounts, cumulative, color='darkgreen', linewidth=2.5)
    axes[1, 1].set_xlabel('交易金額 (元)', fontsize=11)
    axes[1, 1].set_ylabel('累積百分比 (%)', fontsize=11)
    axes[1, 1].set_title('【圖4】累積分佈 - 50%在中位數以下', fontsize=12, fontweight='bold')
    axes[1, 1].axhline(50, color='red', linestyle='--', linewidth=2, alpha=0.7, label='50%線')
    axes[1, 1].axvline(stats['中位數'], color='red', linestyle='--', linewidth=2, alpha=0.7,
                       label=f'中位數={stats["中位數"]:,.0f}元')
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].legend(fontsize=10)
    # 限制X軸範圍到15萬，讓主要資料清楚可見
    axes[1, 1].set_xlim(0, 150000)
    # 格式化X軸，每5000元一個刻度
    axes[1, 1].ticklabel_format(style='plain', axis='x')
    axes[1, 1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x):,}'))
    axes[1, 1].set_xticks(np.arange(0, 150001, 5000))
    plt.setp(axes[1, 1].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)

    plt.tight_layout()

    # 儲存圖表
    output_path = f"{output_dir}/1_2_transaction_amount_analysis.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\n✓ 圖表已儲存至: {output_path}")

    plt.close()

    return stats


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data, prepare_alert_transactions

    df_alert, df_txn = load_data()
    df_filtered = prepare_alert_transactions(df_alert, df_txn)
    analyze_transaction_amount(df_filtered)
