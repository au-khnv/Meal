import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


def recommend(user_vector):
    # CSV読み込み
    df = pd.read_csv("recipes.csv")

    # 特徴量だけ取り出す
    feature = df.drop(columns=["料理名"])

    # 類似度計算
    similarity = cosine_similarity([user_vector], feature)[0]

    # DataFrameに追加
    df["類似度"] = similarity

    # 高い順に並べる
    result = df.sort_values("類似度", ascending=False)

    return result.head(3)