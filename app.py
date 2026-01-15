import streamlit as st
import google.generativeai as genai
import os

# ページ設定
st.set_page_config(page_title="社内用AIツール")
st.title("🤖 社内用AIアシスタント")

# APIキーの読み込み（設定画面から読み込む安全な方法）
try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
except:
    st.error("APIキーが設定されていません。管理者に連絡してください。")
    st.stop()

# ユーザーの入力エリア
user_input = st.text_area("依頼内容を入力してください", height=150)

# 送信ボタン
if st.button("送信"):
    if not user_input:
        st.warning("文字を入力してください。")
    else:
        with st.spinner("AIが考え中..."):
            try:
                # ここで使用するモデルを指定（gemini-2.0-flash や gemini-1.5-pro など）
                model = genai.GenerativeModel('gemini-1.5-flash')
                
                # AI Studioで作ったプロンプト（指示）があればここに追記します
                # 例： prompt = "あなたはプロの編集者です。以下の文章を校正して。\n\n" + user_input
                prompt = user_input 

                response = model.generate_content(prompt)
                
                # 結果の表示
                st.success("完了しました！")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
