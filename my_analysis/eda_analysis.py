"""
EDA - 探索性資料分析 (Exploratory Data Analysis)
對警示帳戶交易資料進行全面性的探索分析
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# 設定中文字體
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def perform_eda(df_alert, df_txn, output_dir="outputs"):
    """
    執行完整的探索性資料分析

    Args:
        df_alert: 警示帳戶資料
        df_txn: 交易資料
        output_dir: 輸出目錄

    Returns:
        dict: EDA 結果統計
    """
    print("\n" + "=" * 70)
    print("【EDA】探索性資料分析")
    print("=" * 70)

    results = {}

    # ========== 1. 資料基本資訊 ==========
    print("\n【1】資料集基本資訊")
    print("-" * 70)

    results['alert'] = {
        '資料筆數': len(df_alert),
        '欄位數': len(df_alert.columns),
        '獨立警示帳戶數': df_alert['acct'].nunique(),
        '缺失值總數': df_alert.isnull().sum().sum(),
    }

    results['transaction'] = {
        '資料筆數': len(df_txn),
        '欄位數': len(df_txn.columns),
        '獨立匯款帳戶數': df_txn['from_acct'].nunique(),
        '獨立收款帳戶數': df_txn['to_acct'].nunique(),
        '缺失值總數': df_txn.isnull().sum().sum(),
    }

    print(f"\n警示帳戶資料集:")
    print(f"  - 資料筆數: {results['alert']['資料筆數']:,}")
    print(f"  - 欄位數: {results['alert']['欄位數']}")
    print(f"  - 獨立警示帳戶數: {results['alert']['獨立警示帳戶數']:,}")
    print(f"  - 缺失值總數: {results['alert']['缺失值總數']}")

    print(f"\n交易資料集:")
    print(f"  - 資料筆數: {results['transaction']['資料筆數']:,}")
    print(f"  - 欄位數: {results['transaction']['欄位數']}")
    print(f"  - 獨立匯款帳戶數: {results['transaction']['獨立匯款帳戶數']:,}")
    print(f"  - 獨立收款帳戶數: {results['transaction']['獨立收款帳戶數']:,}")
    print(f"  - 缺失值總數: {results['transaction']['缺失值總數']}")

    # ========== 2. 警示帳戶分析 ==========
    print("\n【2】警示帳戶分析")
    print("-" * 70)

    alert_stats = df_alert['event_date'].describe()
    results['alert_date_stats'] = {
        '最早警示日': int(df_alert['event_date'].min()),
        '最晚警示日': int(df_alert['event_date'].max()),
        '平均警示日': float(df_alert['event_date'].mean()),
        '中位數警示日': float(df_alert['event_date'].median()),
    }

    print(f"警示日期統計:")
    print(f"  - 最早警示日 (天): {results['alert_date_stats']['最早警示日']}")
    print(f"  - 最晚警示日 (天): {results['alert_date_stats']['最晚警示日']}")
    print(f"  - 平均警示日 (天): {results['alert_date_stats']['平均警示日']:.2f}")
    print(f"  - 中位數警示日 (天): {results['alert_date_stats']['中位數警示日']:.2f}")

    # ========== 3. 交易金額分析 ==========
    print("\n【3】交易金額分析")
    print("-" * 70)

    txn_amt_stats = df_txn['txn_amt'].describe()
    results['txn_amount'] = {
        '總交易金額': float(df_txn['txn_amt'].sum()),
        '平均交易金額': float(df_txn['txn_amt'].mean()),
        '中位數交易金額': float(df_txn['txn_amt'].median()),
        '最大交易金額': float(df_txn['txn_amt'].max()),
        '最小交易金額': float(df_txn['txn_amt'].min()),
        '標準差': float(df_txn['txn_amt'].std()),
    }

    print(f"交易金額統計:")
    print(f"  - 總交易金額: {results['txn_amount']['總交易金額']:,.0f} 元")
    print(f"  - 平均金額: {results['txn_amount']['平均交易金額']:,.0f} 元")
    print(f"  - 中位數金額: {results['txn_amount']['中位數交易金額']:,.0f} 元")
    print(f"  - 最大金額: {results['txn_amount']['最大交易金額']:,.0f} 元")
    print(f"  - 最小金額: {results['txn_amount']['最小交易金額']:,.0f} 元")

    # ========== 4. 交易通路分析 ==========
    print("\n【4】交易通路分析")
    print("-" * 70)

    channel_dist = df_txn['channel_type'].value_counts()
    channel_mapping = {
        '01': 'ATM',
        '02': '臨櫃',
        '03': '行動銀行',
        '04': '網路銀行',
        '05': '語音',
        '99': '系統排程',
        'UNK': '未知'
    }

    print("交易通路分佈:")
    for channel, count in channel_dist.items():
        channel_name = channel_mapping.get(channel, channel)
        pct = (count / len(df_txn)) * 100
        print(f"  - {channel_name} ({channel}): {count:,} 筆 ({pct:.2f}%)")

    # ========== 5. 幣別分析 ==========
    print("\n【5】幣別分析")
    print("-" * 70)

    currency_dist = df_txn['currency_type'].value_counts()
    print("幣別分佈:")
    for currency, count in currency_dist.items():
        pct = (count / len(df_txn)) * 100
        print(f"  - {currency}: {count:,} 筆 ({pct:.2f}%)")

    # ========== 6. 帳戶類型分析 ==========
    print("\n【6】帳戶類型分析")
    print("-" * 70)

    from_acct_type_dist = df_txn['from_acct_type'].value_counts()
    to_acct_type_dist = df_txn['to_acct_type'].value_counts()

    acct_type_mapping = {
        '01': '玉山帳戶',
        '02': '他行帳戶',
        'UNK': '未知'
    }

    print("匯款方帳戶類型:")
    for acct_type, count in from_acct_type_dist.items():
        type_name = acct_type_mapping.get(acct_type, acct_type)
        pct = (count / len(df_txn)) * 100
        print(f"  - {type_name} ({acct_type}): {count:,} 筆 ({pct:.2f}%)")

    print("\n收款方帳戶類型:")
    for acct_type, count in to_acct_type_dist.items():
        type_name = acct_type_mapping.get(acct_type, acct_type)
        pct = (count / len(df_txn)) * 100
        print(f"  - {type_name} ({acct_type}): {count:,} 筆 ({pct:.2f}%)")

    # ========== 7. 自我轉帳分析 ==========
    print("\n【7】自我轉帳分析")
    print("-" * 70)

    self_txn_dist = df_txn['is_self_txn'].value_counts()
    print("自我轉帳統計:")
    for is_self, count in self_txn_dist.items():
        pct = (count / len(df_txn)) * 100
        label = "是" if is_self == 'Y' else "否" if is_self == 'N' else "未知"
        print(f"  - {label} ({is_self}): {count:,} 筆 ({pct:.2f}%)")

    # ========== 8. 時間分佈分析 ==========
    print("\n【8】交易日期分佈分析")
    print("-" * 70)

    txn_date_stats = df_txn['txn_date'].describe()
    results['txn_date'] = {
        '最早交易日': int(df_txn['txn_date'].min()),
        '最晚交易日': int(df_txn['txn_date'].max()),
        '平均交易日': float(df_txn['txn_date'].mean()),
        '交易日期範圍': int(df_txn['txn_date'].max() - df_txn['txn_date'].min()),
    }

    print(f"交易日期統計:")
    print(f"  - 最早交易日 (天): {results['txn_date']['最早交易日']}")
    print(f"  - 最晚交易日 (天): {results['txn_date']['最晚交易日']}")
    print(f"  - 交易日期範圍: {results['txn_date']['交易日期範圍']} 天")
    print(f"  - 平均交易日 (天): {results['txn_date']['平均交易日']:.2f}")

    # ========== 9. 產生視覺化圖表 ==========
    print("\n【9】產生 EDA 視覺化圖表")
    print("-" * 70)

    generate_eda_visualizations(df_alert, df_txn, channel_dist, from_acct_type_dist,
                                to_acct_type_dist, output_dir)

    print(f"\n✓ EDA 分析完成")

    return results


def generate_eda_visualizations(df_alert, df_txn, channel_dist, from_acct_type_dist,
                                to_acct_type_dist, output_dir):
    """
    產生 EDA 視覺化圖表
    """

    # 建立大型圖表 (3x3)
    fig = plt.figure(figsize=(18, 15))

    # 1. 警示日期分佈
    ax1 = plt.subplot(3, 3, 1)
    ax1.hist(df_alert['event_date'], bins=30, color='red', alpha=0.7, edgecolor='black')
    ax1.set_xlabel('警示日 (天)')
    ax1.set_ylabel('警示帳戶數')
    ax1.set_title('警示日期分佈')
    ax1.grid(True, alpha=0.3)

    # 2. 交易日期分佈
    ax2 = plt.subplot(3, 3, 2)
    ax2.hist(df_txn['txn_date'], bins=50, color='steelblue', alpha=0.7, edgecolor='black')
    ax2.set_xlabel('交易日 (天)')
    ax2.set_ylabel('交易筆數')
    ax2.set_title('交易日期分佈')
    ax2.grid(True, alpha=0.3)

    # 3. 交易金額分佈 (對數尺度)
    ax3 = plt.subplot(3, 3, 3)
    ax3.hist(np.log10(df_txn['txn_amt'] + 1), bins=50, color='green', alpha=0.7, edgecolor='black')
    ax3.set_xlabel('交易金額 (log10)')
    ax3.set_ylabel('交易筆數')
    ax3.set_title('交易金額分佈 (對數尺度)')
    ax3.grid(True, alpha=0.3)

    # 4. 交易通路分佈 (圓餅圖)
    ax4 = plt.subplot(3, 3, 4)
    channel_mapping = {
        '01': 'ATM',
        '02': '臨櫃',
        '03': '行動銀行',
        '04': '網路銀行',
        '05': '語音',
        '99': '系統排程',
        'UNK': '未知'
    }
    labels = [f"{channel_mapping.get(ch, ch)}\n{count:,}" for ch, count in channel_dist.items()]
    colors = plt.cm.Set3(range(len(channel_dist)))
    ax4.pie(channel_dist.values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
    ax4.set_title('交易通路分佈')

    # 5. 匯款方帳戶類型
    ax5 = plt.subplot(3, 3, 5)
    acct_type_mapping = {'01': '玉山', '02': '他行', 'UNK': '未知'}
    labels5 = [acct_type_mapping.get(t, t) for t in from_acct_type_dist.index]
    ax5.bar(labels5, from_acct_type_dist.values, color=['#ff9999', '#66b3ff', '#99ff99'],
            edgecolor='black', alpha=0.7)
    ax5.set_ylabel('交易筆數')
    ax5.set_title('匯款方帳戶類型')
    ax5.grid(True, alpha=0.3, axis='y')
    for i, (label, value) in enumerate(zip(labels5, from_acct_type_dist.values)):
        ax5.text(i, value, f'{value:,}', ha='center', va='bottom')

    # 6. 收款方帳戶類型
    ax6 = plt.subplot(3, 3, 6)
    labels6 = [acct_type_mapping.get(t, t) for t in to_acct_type_dist.index]
    ax6.bar(labels6, to_acct_type_dist.values, color=['#ff9999', '#66b3ff', '#99ff99'],
            edgecolor='black', alpha=0.7)
    ax6.set_ylabel('交易筆數')
    ax6.set_title('收款方帳戶類型')
    ax6.grid(True, alpha=0.3, axis='y')
    for i, (label, value) in enumerate(zip(labels6, to_acct_type_dist.values)):
        ax6.text(i, value, f'{value:,}', ha='center', va='bottom')

    # 7. 每日平均交易筆數
    ax7 = plt.subplot(3, 3, 7)
    daily_txn = df_txn.groupby('txn_date').size()
    ax7.plot(daily_txn.index, daily_txn.values, color='purple', linewidth=1.5)
    ax7.set_xlabel('交易日 (天)')
    ax7.set_ylabel('交易筆數')
    ax7.set_title('每日交易筆數趨勢')
    ax7.grid(True, alpha=0.3)

    # 8. 每日平均交易金額
    ax8 = plt.subplot(3, 3, 8)
    daily_amt = df_txn.groupby('txn_date')['txn_amt'].mean()
    ax8.plot(daily_amt.index, daily_amt.values, color='orange', linewidth=1.5)
    ax8.set_xlabel('交易日 (天)')
    ax8.set_ylabel('平均交易金額 (元)')
    ax8.set_title('每日平均交易金額趨勢')
    ax8.grid(True, alpha=0.3)

    # 9. 交易金額箱型圖
    ax9 = plt.subplot(3, 3, 9)
    ax9.boxplot(df_txn['txn_amt'], vert=True, patch_artist=True,
                boxprops=dict(facecolor='lightcoral', alpha=0.7))
    ax9.set_ylabel('交易金額 (元)')
    ax9.set_title('交易金額箱型圖')
    ax9.grid(True, alpha=0.3, axis='y')

    plt.suptitle('探索性資料分析 (EDA) - 綜合視覺化', fontsize=18, fontweight='bold')
    plt.tight_layout()

    # 儲存圖表
    output_path = f"{output_dir}/eda_comprehensive_analysis.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✓ 圖表已儲存至: {output_path}")

    plt.close()


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data

    df_alert, df_txn = load_data()
    perform_eda(df_alert, df_txn)
