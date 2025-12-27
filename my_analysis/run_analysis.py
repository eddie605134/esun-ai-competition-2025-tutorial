"""
警示帳戶交易分析 - 主執行程式

此程式會執行以下分析：
1. 整體統計 (1.1)
2. 交易金額分析 (1.2)
3. 交易方向分析 (1.3)
4. 初步時間與對象分析 (1.5)
5. 時間序列分析 (2.1)

執行方式：
    python run_analysis.py

結果將輸出至 outputs/ 資料夾
"""

import os
from datetime import datetime

# 匯入各分析模組
from data_loader import load_data, prepare_alert_transactions
from analysis_1_basic_stats import analyze_basic_statistics
from analysis_2_amount import analyze_transaction_amount
from analysis_3_direction import analyze_transaction_direction
from analysis_4_time_counterparty import analyze_time_and_counterparty
from analysis_5_timeseries import analyze_timeseries


def main():
    """
    主執行函數
    """
    print("=" * 70)
    print("警示帳戶交易分析系統")
    print("=" * 70)
    print(f"執行時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    # 確保輸出資料夾存在
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # ====== 步驟 1: 載入資料 ======
    print("\n【步驟 1】載入資料")
    print("-" * 70)
    df_alert, df_txn = load_data()

    # ====== 步驟 2: 資料前處理 ======
    print("\n【步驟 2】資料前處理")
    print("-" * 70)
    df_filtered = prepare_alert_transactions(df_alert, df_txn)

    # 儲存處理後的資料
    processed_data_path = f"{output_dir}/alert_transactions_before_alert.csv"
    df_filtered.to_csv(processed_data_path, index=False)
    print(f"\n✓ 處理後的資料已儲存至: {processed_data_path}")

    # ====== 步驟 3: 執行各項分析 ======
    print("\n【步驟 3】執行分析")
    print("-" * 70)

    # 儲存分析結果
    results = {}

    # 分析 1.1: 整體統計
    results['basic_stats'] = analyze_basic_statistics(df_filtered)

    # 分析 1.2: 交易金額分析
    results['amount'] = analyze_transaction_amount(df_filtered, output_dir)

    # 分析 1.3: 交易方向分析
    results['direction'] = analyze_transaction_direction(df_filtered, output_dir)

    # 分析 1.5: 初步時間與對象分析
    results['time_counterparty'] = analyze_time_and_counterparty(df_filtered, output_dir)

    # 分析 2.1: 時間序列分析
    results['timeseries'] = analyze_timeseries(df_filtered, output_dir)

    # ====== 步驟 4: 產生綜合報告 ======
    print("\n" + "=" * 70)
    print("【步驟 4】產生綜合分析報告")
    print("=" * 70)

    generate_summary_report(results, df_filtered, output_dir)

    # ====== 完成 ======
    print("\n" + "=" * 70)
    print("分析完成！")
    print("=" * 70)
    print(f"\n所有結果已儲存至 {output_dir}/ 資料夾")
    print("\n產生的檔案:")
    print(f"  - {processed_data_path}")
    print(f"  - {output_dir}/1_2_transaction_amount_analysis.png")
    print(f"  - {output_dir}/1_3_transaction_direction_analysis.png")
    print(f"  - {output_dir}/1_5_time_counterparty_analysis.png")
    print(f"  - {output_dir}/2_1_timeseries_analysis.png")
    print(f"  - {output_dir}/analysis_summary_report.txt")
    print()


def generate_summary_report(results, df, output_dir):
    """
    產生綜合分析報告

    Args:
        results: 各項分析結果
        df: 處理後的交易資料
        output_dir: 輸出目錄
    """
    report_path = f"{output_dir}/analysis_summary_report.txt"

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("警示帳戶交易行為分析報告\n")
        f.write("=" * 80 + "\n")
        f.write(f"產生時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"資料筆數: {len(df):,} 筆交易\n")
        f.write(f"警示帳戶數: {df['alert_acct'].nunique():,} 個\n")
        f.write("=" * 80 + "\n\n")

        # 1. 整體統計
        f.write("一、整體統計\n")
        f.write("-" * 80 + "\n")
        stats = results['basic_stats']
        f.write(f"總交易筆數: {stats['總交易筆數']:,} 筆\n")
        f.write(f"獨立警示帳戶數量: {stats['獨立警示帳戶數量']:,} 個\n")
        f.write(f"平均每帳戶交易筆數: {stats['平均每帳戶交易筆數']:.2f} 筆\n\n")
        f.write("【解讀】平均每個即將被警示的帳戶，在被警示前涉及約 34 筆交易，\n")
        f.write("        顯示警示帳戶在被標記前有相當活躍的交易活動。\n\n")

        # 2. 交易金額分析
        f.write("二、交易金額分析\n")
        f.write("-" * 80 + "\n")
        amount = results['amount']
        f.write(f"平均金額: {amount['平均數']:,.0f} 元\n")
        f.write(f"中位數金額: {amount['中位數']:,.0f} 元\n")
        f.write(f"標準差: {amount['標準差']:,.0f} 元\n")
        f.write(f"金額範圍: {amount['最小值']:,.0f} ~ {amount['最大值']:,.0f} 元\n\n")
        f.write("【解讀】交易金額分佈極度右偏（平均值遠大於中位數），\n")
        f.write("        顯示大部分交易為小額，但存在少數極端大額的交易。\n")
        f.write(f"        超過半數的交易金額低於 {amount['中位數']:,.0f} 元。\n\n")

        # 3. 交易方向分析
        f.write("三、交易方向分析\n")
        f.write("-" * 80 + "\n")
        direction = results['direction']
        f.write(f"作為付款方: {direction['作為付款方']:,} 筆 ({direction['付款方百分比']:.2f}%)\n")
        f.write(f"作為收款方: {direction['作為收款方']:,} 筆 ({direction['收款方百分比']:.2f}%)\n\n")
        f.write("【解讀】在被警示前，這些帳戶作為【收款方】的次數遠多於付款方，\n")
        f.write(f"        佔比超過 {direction['收款方百分比']:.1f}%。\n")
        f.write("        這符合詐騙活動中，人頭帳戶主要用於接收詐騙款項的典型特徵。\n\n")

        # 4. 時間與對象分析
        f.write("四、時間與對象分析\n")
        f.write("-" * 80 + "\n")
        tc = results['time_counterparty']
        f.write(f"平均交易發生時間: 警示前 {tc['平均交易發生時間']:.2f} 天\n")
        f.write(f"警示前7天內交易: {tc['警示前7天內交易筆數']:,} 筆 ({tc['警示前7天內交易百分比']:.2f}%)\n")
        f.write(f"平均交易對象數: {tc['平均交易對象數']:.0f} 個\n")
        f.write(f"最大交易對象數: {tc['最大交易對象數']:.0f} 個\n\n")
        f.write("【解讀】交易活動在接近警示日期時有顯著增加的趨勢，\n")
        f.write(f"        警示前7天內的交易佔比達 {tc['警示前7天內交易百分比']:.2f}%。\n")
        f.write("        部分帳戶呈現出作為資金分散或匯集中心的強烈特徵。\n\n")

        # 5. 綜合結論
        f.write("五、綜合結論\n")
        f.write("=" * 80 + "\n")
        f.write("即將被列為警示的帳戶在事前展現出以下鮮明特徵：\n\n")
        f.write("1. 【角色定位】主要是資金匯集點，接收遠多於付出\n")
        f.write("2. 【時間特徵】交易活動在帳戶生命週期的末期會顯著加速，\n")
        f.write("              呈現「最後的瘋狂」模式\n")
        f.write("3. 【金額特徵】交易以小額高頻為主，但夾雜極端大額交易\n")
        f.write("4. 【網絡特徵】普遍存在「多對一」的扇入結構，\n")
        f.write("              部分帳戶與海量對象有資金往來，是網絡中的關鍵節點\n")
        f.write("5. 【行為特徵】接近警示日時交易活動急劇增加，\n")
        f.write("              顯示詐騙集團在收網前的密集操作\n\n")
        f.write("=" * 80 + "\n")
        f.write("這些發現為後續的特徵工程和模型建立提供了寶貴的方向與洞見。\n")
        f.write("=" * 80 + "\n")

    print(f"\n✓ 綜合分析報告已儲存至: {report_path}")


if __name__ == "__main__":
    main()
