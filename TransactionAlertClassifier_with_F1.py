"""
2025玉山人工智慧挑戰賽範例程式碼 - 加入 F1-score 評估
"""
import os
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.metrics import f1_score, precision_score, recall_score, classification_report, confusion_matrix
import numpy as np


def LoadCSV(dir_path):
    """
    讀取挑戰賽提供的3個資料集：交易資料、警示帳戶註記、待預測帳戶清單
    Args:
        dir_path (str): 資料夾，請把上述3個檔案放在同一個資料夾

    Returns:
        df_txn: 交易資料 DataFrame
        df_alert: 警示帳戶註記 DataFrame
        df_test: 待預測帳戶清單 DataFrame
    """
    df_txn = pd.read_csv(os.path.join(dir_path, 'acct_transaction.csv'))
    df_alert = pd.read_csv(os.path.join(dir_path, 'acct_alert.csv'))
    df_test = pd.read_csv(os.path.join(dir_path, 'acct_predict.csv'))

    print("(Finish) Load Dataset.")
    return df_txn, df_alert, df_test


def PreProcessing(df):
    """
    資料處理的範例程式，計算每個帳戶的一些統計量，當作模型因子
    參賽者可自行發想、設計自己的因子
    """
    # 1. 'total_send/recv_amt': total amount sent/received by each acct
    send = df.groupby('from_acct')['txn_amt'].sum().rename('total_send_amt')
    recv = df.groupby('to_acct')['txn_amt'].sum().rename('total_recv_amt')

    # 2. max, min, avg txn_amt for each account
    max_send = df.groupby('from_acct')['txn_amt'].max().rename('max_send_amt')
    min_send = df.groupby('from_acct')['txn_amt'].min().rename('min_send_amt')
    avg_send = df.groupby('from_acct')['txn_amt'].mean().rename('avg_send_amt')

    max_recv = df.groupby('to_acct')['txn_amt'].max().rename('max_recv_amt')
    min_recv = df.groupby('to_acct')['txn_amt'].min().rename('min_recv_amt')
    avg_recv = df.groupby('to_acct')['txn_amt'].mean().rename('avg_recv_amt')

    df_result = pd.concat([max_send, min_send, avg_send, max_recv, min_recv, avg_recv, send, recv], axis=1).fillna(0).reset_index()
    df_result.rename(columns={'index': 'acct'}, inplace=True)

    # 2. 'is_esun': is esun account or not
    df_from = df[['from_acct', 'from_acct_type']].rename(columns={'from_acct': 'acct', 'from_acct_type': 'is_esun'})
    df_to = df[['to_acct', 'to_acct_type']].rename(columns={'to_acct': 'acct', 'to_acct_type': 'is_esun'})
    df_acc = pd.concat([df_from, df_to], ignore_index=True).drop_duplicates().reset_index(drop=True)

    # 4. merge (1), (2), and (3)
    df_result = pd.merge(df_result, df_acc, on='acct', how='left')
    print("(Finish) PreProcessing.")
    return df_result

def TrainTestSplit(df, df_alert, df_test):
    """
    切分訓練集及測試集，並為訓練集的帳戶標上警示label (0為非警示、1為警示)

    備註:
        1. 測試集為待預測帳戶清單，你需要預測它們
        2. 此切分僅為範例，較標準的做法是基於訓練集再且分成train和validation，請有興趣的參賽者自行切分
        3. 由於待預測帳戶清單僅為玉山戶，所以我們在此範例僅使用玉山帳戶做訓練
    """
    X_train = df[(~df['acct'].isin(df_test['acct'])) & (df['is_esun']==1)].drop(columns=['is_esun']).copy()
    y_train = X_train['acct'].isin(df_alert['acct']).astype(int)
    X_test = df[df['acct'].isin(df_test['acct'])].drop(columns=['is_esun']).copy()

    print(f"(Finish) Train-Test-Split")
    print(f"  訓練集大小: {len(X_train)} 個帳戶")
    print(f"  警示帳戶: {y_train.sum()} 個 ({y_train.sum()/len(y_train)*100:.2f}%)")
    print(f"  正常帳戶: {(y_train==0).sum()} 個 ({(y_train==0).sum()/len(y_train)*100:.2f}%)")
    return X_train, X_test, y_train

def Modeling(X_train, y_train, X_test):
    """
    Decision Tree的範例程式，參賽者可以在這裡實作自己需要的方法
    """
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train.drop(columns=['acct']), y_train)
    y_pred = model.predict(X_test.drop(columns=['acct']))

    print(f"(Finish) Modeling")
    return model, y_pred

def EvaluateModel(X_train, y_train):
    """
    使用交叉驗證評估模型效能
    """
    print("\n" + "="*60)
    print("模型評估 - 使用 5-Fold 交叉驗證")
    print("="*60)

    # 準備特徵（移除帳戶ID）
    X = X_train.drop(columns=['acct']).values
    y = y_train.values

    # 建立模型
    model = DecisionTreeClassifier(random_state=42)

    # 5-Fold 交叉驗證
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    # 計算各項指標
    print("\n計算中...")
    f1_scores = cross_val_score(model, X, y, cv=cv, scoring='f1')
    precision_scores = cross_val_score(model, X, y, cv=cv, scoring='precision')
    recall_scores = cross_val_score(model, X, y, cv=cv, scoring='recall')
    accuracy_scores = cross_val_score(model, X, y, cv=cv, scoring='accuracy')

    # 顯示結果
    print("\n" + "-"*60)
    print("交叉驗證結果 (5-Fold):")
    print("-"*60)
    print(f"{'指標':<15} {'平均值':>10} {'標準差':>10} {'最小值':>10} {'最大值':>10}")
    print("-"*60)
    print(f"{'F1-Score':<15} {f1_scores.mean():>10.4f} {f1_scores.std():>10.4f} {f1_scores.min():>10.4f} {f1_scores.max():>10.4f}")
    print(f"{'Precision':<15} {precision_scores.mean():>10.4f} {precision_scores.std():>10.4f} {precision_scores.min():>10.4f} {precision_scores.max():>10.4f}")
    print(f"{'Recall':<15} {recall_scores.mean():>10.4f} {recall_scores.std():>10.4f} {recall_scores.min():>10.4f} {recall_scores.max():>10.4f}")
    print(f"{'Accuracy':<15} {accuracy_scores.mean():>10.4f} {accuracy_scores.std():>10.4f} {accuracy_scores.min():>10.4f} {accuracy_scores.max():>10.4f}")
    print("-"*60)

    print("\n各 Fold 的 F1-Score:")
    for i, score in enumerate(f1_scores, 1):
        print(f"  Fold {i}: {score:.4f}")

    # 訓練最終模型並顯示特徵重要性
    print("\n" + "-"*60)
    print("特徵重要性分析:")
    print("-"*60)
    model.fit(X, y)
    feature_names = X_train.drop(columns=['acct']).columns
    feature_importance = pd.DataFrame({
        'Feature': feature_names,
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)

    print(feature_importance.to_string(index=False))
    print("-"*60)

    return {
        'f1_mean': f1_scores.mean(),
        'f1_std': f1_scores.std(),
        'precision_mean': precision_scores.mean(),
        'recall_mean': recall_scores.mean(),
        'accuracy_mean': accuracy_scores.mean(),
        'f1_scores': f1_scores,
        'feature_importance': feature_importance
    }

def OutputCSV(path, df_test, X_test, y_pred):
    """
    根據測試資料集及預測結果，產出預測結果之CSV，該CSV可直接上傳於TBrain
    """
    df_pred = pd.DataFrame({
        'acct': X_test['acct'].values,
        'label': y_pred
    })

    df_out = df_test[['acct']].merge(df_pred, on='acct', how='left')
    df_out.to_csv(path, index=False)

    print(f"\n(Finish) Output saved to {path}")
    print(f"  預測為警示帳戶: {y_pred.sum()} 個 ({y_pred.sum()/len(y_pred)*100:.2f}%)")
    print(f"  預測為正常帳戶: {(y_pred==0).sum()} 個 ({(y_pred==0).sum()/len(y_pred)*100:.2f}%)")

if __name__ == "__main__":
    dir_path = "./data/"

    # 載入資料
    df_txn, df_alert, df_test = LoadCSV(dir_path)

    # 特徵工程
    df_X = PreProcessing(df_txn)

    # 切分訓練測試集
    X_train, X_test, y_train = TrainTestSplit(df_X, df_alert, df_test)

    # 評估模型（使用交叉驗證）
    eval_results = EvaluateModel(X_train, y_train)

    # 訓練最終模型並預測
    model, y_pred = Modeling(X_train, y_train, X_test)

    # 輸出結果
    out_path = "result.csv"
    OutputCSV(out_path, df_test, X_test, y_pred)

    # 總結
    print("\n" + "="*60)
    print("執行完成總結")
    print("="*60)
    print(f"✓ 模型: Decision Tree Classifier")
    print(f"✓ 交叉驗證 F1-Score: {eval_results['f1_mean']:.4f} (±{eval_results['f1_std']:.4f})")
    print(f"✓ 預測結果已儲存至: {out_path}")
    print("="*60)
