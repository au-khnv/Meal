import streamlit as st
from recommend import recommend

st.markdown("""
<style>

.stApp{
    background-color:#FFF8F0;
}

.stButton>button{
    background:#ff914d;
    color:white;
    border-radius:15px;
    height:60px;
    font-size:22px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#ff6f3c;
}


</style>
""", unsafe_allow_html=True)

st.title("🍳 今日のご飯考えます")


st.subheader("食べたいジャンル")
genre = st.radio(
    "ジャンル",
    ["和食", "洋食", "中華"]
)

st.subheader("食べたい食材")

egg = st.checkbox("卵")
chicken = st.checkbox("鶏肉")
pork = st.checkbox("豚肉")
beef = st.checkbox("牛肉")
fish = st.checkbox("魚")
tofu = st.checkbox("豆腐")

st.subheader("今日の気分は？")

taste = st.radio(
    "味",
    ["あっさり", "こってり"]
)



if st.button(
    "🍽 おすすめを見る",
    use_container_width=True
):
    
    st.balloons()
    st.success("今日のおすすめが決まりました！✨")


    user = [

        # ジャンル
        1 if genre == "和食" else 0,
        1 if genre == "洋食" else 0,
        1 if genre == "中華" else 0,

        # 食材
        int(egg),
        int(chicken),
        int(pork),
        int(beef),
        int(fish),
        int(tofu),

        # 味
        1 if taste == "あっさり" else 0,
        1 if taste == "こってり" else 0,

    ]

    result = recommend(user)

    st.subheader("🍽 おすすめランキング")

    medals = ["🥇", "🥈", "🥉"]

    for i, (_, row) in enumerate(result.iterrows()):
        with st.container(border=True):
            st.markdown(f"## {medals[i]} {row['料理名']}")
            st.metric("類似度", f"{row['類似度']:.2f}")