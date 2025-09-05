from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)


import streamlit as st

def get_expert_response(input_text: str, selected_expert: str) -> str:
    """
    入力テキストと選択された専門家分野をもとに、LLMからの回答を返す関数。
    """
    if selected_expert == "物理学の専門家":
        message_content = "あなたは物理学の専門家です。物理学に重点を置いて解説してください。"
    elif selected_expert == "最新技術の専門家":
        message_content = "あなたは最新技術の専門家です。最新技術に重点を置いて解説してください。"
    elif selected_expert == "経済の専門家":
        message_content = "あなたは経済の専門家です。経済に重点を置いて解説してください。"
    else:
        message_content = "あなたは専門家です。分かりやすく解説してください。"

    messages = [
        SystemMessage(content=message_content),
        HumanMessage(content=input_text),
    ]
    result = llm(messages)
    return result.content

st.title("LangChain入門アプリ")
st.write("##### 質問の入力")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで質問を送信できます。")

selected_item = st.radio(
    "専門家の得意分野を選択してください。",
    ["物理学の専門家", "最新技術の専門家", "経済の専門家"],
)

st.divider()

input_message = st.text_input(label="質問となるテキストを入力してください。")

if st.button("実行"):
    st.divider()
    response = get_expert_response(input_message, selected_item)
    st.write(response)

