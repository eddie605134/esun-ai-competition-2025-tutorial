"""
F1-score 計算工具
用於評估 result.csv 的預測結果

使用方式:
    cd my_analysis
    uv run python calculate_f1_score.py

說明:
    1. 讀取 ../result.csv (預測結果)
    2. 讀取 ../data/acct_alert.csv (實際警示帳戶)
    3. 計算 Precision, Recall, F1-score
    4. 按照比賽規則四捨五入至小數點後第7位
"""

import pandas as pd
import os


def load_data(result_path, alert_path):
    """
    載入預測結果和實際標籤

    Args:
        result_path: result.csv 路徑
        alert_path: acct_alert.csv 路徑

    Returns:
        df_result: 預測結果 DataFrame
        df_alert: 實際警示帳戶 DataFrame
    """
    if not os.path.exists(result_path):
        raise FileNotFoundError(f"找不到預測結果檔案: {result_path}")

    if not os.path.exists(alert_path):
        raise FileNotFoundError(f"找不到警示帳戶檔案: {alert_path}")

    df_result = pd.read_csv(result_path)
    df_alert = pd.read_csv(alert_path)

    print(f"✓ 載入預測結果: {len(df_result)} 筆")
    print(f"✓ 載入警示帳戶: {len(df_alert)} 筆")

    return df_result, df_alert


def calculate_f1_score(df_result, df_alert):
    """
    計算 F1-score

    Args:
        df_result: 預測結果，包含 'acct' 和 'label' 欄位
        df_alert: 警示帳戶，包含 'acct' 欄位

    Returns:
        dict: 包含 TP, FP, FN, TN, Precision, Recall, F1-score
    """
    # 建立實際標籤 (1=警示帳戶, 0=正常帳戶)
    df_result['actual'] = df_result['acct'].isin(df_alert['acct']).astype(int)
    df_result['predicted'] = df_result['label']

    # 計算混淆矩陣
    TP = len(df_result[(df_result['actual'] == 1) & (df_result['predicted'] == 1)])
    FP = len(df_result[(df_result['actual'] == 0) & (df_result['predicted'] == 1)])
    FN = len(df_result[(df_result['actual'] == 1) & (df_result['predicted'] == 0)])
    TN = len(df_result[(df_result['actual'] == 0) & (df_result['predicted'] == 0)])

    # 計算 Precision, Recall, F1-score
    if (TP + FP) == 0:
        precision = 0.0
    else:
        precision = TP / (TP + FP)

    if (TP + FN) == 0:
        recall = 0.0
    else:
        recall = TP / (TP + FN)

    if (precision + recall) == 0:
        f1_score = 0.0
    else:
        f1_score = 2 * (precision * recall) / (precision + recall)

    # 按照比賽規則：四捨五入至小數點後第7位
    precision_rounded = round(precision, 7)
    recall_rounded = round(recall, 7)
    f1_score_rounded = round(f1_score, 7)

    return {
        'TP': TP,
        'FP': FP,
        'FN': FN,
        'TN': TN,
        'Precision': precision,
        'Recall': recall,
        'F1-score': f1_score,
        'Precision (rounded)': precision_rounded,
        'Recall (rounded)': recall_rounded,
        'F1-score (rounded)': f1_score_rounded
    }


def print_results(results, df_result):
    """
    印出評估結果
    """
    print("\n" + "="*60)
    print("F1-SCORE 評估結果")
    print("="*60)

    print(f"\n總預測帳戶數: {len(df_result)}")

    print("\n【混淆矩陣】")
    print(f"TP (True Positive):  {results['TP']:>6} - 實際為警示，預測為警示")
    print(f"FP (False Positive): {results['FP']:>6} - 實際為正常，預測為警示")
    print(f"FN (False Negative): {results['FN']:>6} - 實際為警示，預測為正常")
    print(f"TN (True Negative):  {results['TN']:>6} - 實際為正常，預測為正常")

    print("\n【評估指標】")
    print(f"Precision (精確率):  {results['Precision']:.9f}")
    print(f"Recall (召回率):     {results['Recall']:.9f}")
    print(f"F1-score:            {results['F1-score']:.9f}")

    print("\n【比賽評分 - 四捨五入至小數點後第7位】")
    print(f"Precision: {results['Precision (rounded)']}")
    print(f"Recall:    {results['Recall (rounded)']}")
    print(f"F1-score:  {results['F1-score (rounded)']} ⭐")

    print("="*60)

    # 額外顯示一些統計
    predicted_alerts = len(df_result[df_result['label'] == 1])
    predicted_normal = len(df_result[df_result['label'] == 0])

    print(f"\n【預測分佈】")
    print(f"預測為警示帳戶: {predicted_alerts} 筆 ({predicted_alerts/len(df_result)*100:.2f}%)")
    print(f"預測為正常帳戶: {predicted_normal} 筆 ({predicted_normal/len(df_result)*100:.2f}%)")


def show_error_cases(df_result, df_alert, show_limit=10):
    """
    顯示預測錯誤的案例
    """
    df_result['actual'] = df_result['acct'].isin(df_alert['acct']).astype(int)

    # False Negatives (漏報：實際是警示，預測為正常)
    fn_cases = df_result[(df_result['actual'] == 1) & (df_result['label'] == 0)]

    # False Positives (誤報：實際是正常，預測為警示)
    fp_cases = df_result[(df_result['actual'] == 0) & (df_result['label'] == 1)]

    if len(fn_cases) > 0:
        print(f"\n【False Negatives - 漏報警示帳戶】(顯示前 {min(show_limit, len(fn_cases))} 筆)")
        print(fn_cases[['acct', 'label', 'actual']].head(show_limit).to_string(index=False))

    if len(fp_cases) > 0:
        print(f"\n【False Positives - 誤報正常帳戶】(顯示前 {min(show_limit, len(fp_cases))} 筆)")
        print(fp_cases[['acct', 'label', 'actual']].head(show_limit).to_string(index=False))


if __name__ == "__main__":
    # 設定檔案路徑（從 my_analysis 資料夾往上一層找）
    result_path = "../result.csv"
    alert_path = "../data/acct_alert.csv"

    try:
        # 載入資料
        df_result, df_alert = load_data(result_path, alert_path)

        # 計算 F1-score
        results = calculate_f1_score(df_result, df_alert)

        # 印出結果
        print_results(results, df_result)

        # 顯示錯誤案例 (可選)
        show_error_cases(df_result, df_alert, show_limit=10)

    except FileNotFoundError as e:
        print(f"\n錯誤: {e}")
        print("\n請確認：")
        print("1. result.csv 存在於上層目錄 (../result.csv)")
        print("2. data/acct_alert.csv 存在於上層目錄 (../data/acct_alert.csv)")
    except Exception as e:
        print(f"\n發生錯誤: {e}")
        import traceback
        traceback.print_exc()
