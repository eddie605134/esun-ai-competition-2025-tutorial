"""
資料載入與前處理模組
載入交易資料和警示帳戶資料，並進行資料前處理
"""
import pandas as pd
from datetime import datetime


def load_data(
    alert_path="../data/acct_alert.csv",
    transaction_path="../data/acct_transaction.csv"
):
    """
    載入警示帳戶資料與交易資料

    Args:
        alert_path: 警示帳戶CSV檔案路徑
        transaction_path: 交易資料CSV檔案路徑

    Returns:
        df_alert: 警示帳戶資料
        df_txn: 交易資料
    """
    print("正在載入資料...")
    df_alert = pd.read_csv(alert_path)
    df_txn = pd.read_csv(transaction_path)

    print(f"✓ 載入警示帳戶資料: {len(df_alert):,} 筆")
    print(f"✓ 載入交易資料: {len(df_txn):,} 筆")

    return df_alert, df_txn


def prepare_alert_transactions(df_alert, df_txn):
    """
    篩選出警示帳戶在被標記前的所有交易記錄

    此函數會:
    1. 找出所有涉及警示帳戶的交易（無論是作為匯款方或收款方）
    2. 只保留發生在警示日期之前的交易
    3. 計算每筆交易距離警示日的天數

    Args:
        df_alert: 警示帳戶資料（包含 acct 和 event_date）
        df_txn: 交易資料

    Returns:
        df_filtered: 處理後的資料，包含額外欄位:
            - alert_acct: 被標記為警示的帳戶
            - event_date: 該帳戶被標記為警示的日期
            - days_before_alert: 交易發生在警示日前幾天
    """
    print("\n正在處理警示帳戶的交易記錄...")

    # 複製資料以避免修改原始資料
    df_alert_from = df_alert.rename(columns={"acct": "from_acct"})
    df_alert_to = df_alert.rename(columns={"acct": "to_acct"})

    # 配對警示帳戶作為匯款方的交易
    df_merged_from = pd.merge(df_txn, df_alert_from, on="from_acct", how="inner")
    df_merged_from["alert_acct"] = df_merged_from["from_acct"]
    df_merged_from["direction"] = "outgoing"  # 標記為匯出

    # 配對警示帳戶作為收款方的交易
    df_merged_to = pd.merge(df_txn, df_alert_to, on="to_acct", how="inner")
    df_merged_to["alert_acct"] = df_merged_to["to_acct"]
    df_merged_to["direction"] = "incoming"  # 標記為匯入

    # 合併兩組資料
    df_combined = pd.concat([df_merged_from, df_merged_to], ignore_index=True)

    # 注意：原始資料的日期欄位是數字（天數），不是日期格式
    # txn_date 和 event_date 都是整數，代表天數

    # 只保留警示日期之前的交易
    df_filtered = df_combined[df_combined["txn_date"] < df_combined["event_date"]].copy()

    # 計算交易發生在警示前幾天（直接相減，因為都是整數天數）
    df_filtered["days_before_alert"] = (
        df_filtered["event_date"] - df_filtered["txn_date"]
    )

    # 移除重複的交易
    df_filtered = df_filtered.drop_duplicates()

    print(f"✓ 篩選完成: {len(df_filtered):,} 筆警示前交易")
    print(f"✓ 涉及 {df_filtered['alert_acct'].nunique():,} 個警示帳戶")

    # 顯示一些 debug 資訊
    if len(df_filtered) > 0:
        print(f"✓ 交易時間範圍: 警示前 {df_filtered['days_before_alert'].min()} ~ {df_filtered['days_before_alert'].max()} 天")

    return df_filtered
