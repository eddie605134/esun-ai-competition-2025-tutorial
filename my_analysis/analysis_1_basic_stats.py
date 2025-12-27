"""
分析 1.1 - 整體統計
計算警示帳戶交易的基本統計資料
"""
import pandas as pd


def analyze_basic_statistics(df):
    """
    分析警示帳戶交易的整體統計

    Args:
        df: 警示帳戶的交易資料

    Returns:
        dict: 包含各項統計指標的字典
    """
    print("\n" + "=" * 60)
    print("【分析 1.1】整體統計")
    print("=" * 60)

    # 計算統計指標
    total_transactions = len(df)
    unique_alert_accounts = df["alert_acct"].nunique()
    avg_transactions_per_account = total_transactions / unique_alert_accounts

    results = {
        "總交易筆數": total_transactions,
        "獨立警示帳戶數量": unique_alert_accounts,
        "平均每帳戶交易筆數": avg_transactions_per_account
    }

    # 顯示結果
    print(f"\n總交易筆數: {total_transactions:,} 筆")
    print(f"獨立警示帳戶數量: {unique_alert_accounts:,} 個")
    print(f"平均每帳戶交易筆數: {avg_transactions_per_account:.2f} 筆")

    print("\n【核心發現】")
    print(f"平均每個即將被警示的帳戶,在被警示前涉及約 {avg_transactions_per_account:.0f} 筆交易。")
    print("這顯示警示帳戶在被標記前有相當活躍的交易活動。")

    return results


if __name__ == "__main__":
    # 測試用
    from data_loader import load_data, prepare_alert_transactions

    df_alert, df_txn = load_data()
    df_filtered = prepare_alert_transactions(df_alert, df_txn)
    analyze_basic_statistics(df_filtered)
