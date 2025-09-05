from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

import streamlit as st

message_content = ""

st.title("LangChain入門アプリ")
st.write("##### 質問の入力")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで質問を送信できます。")

selected_item = st.radio(
    "専門家の得意分野を選択してください。",
    ["物理学の専門家", "最新技術の専門家", "経済の専門家"],
)

st.divider()

input_message = st.text_input(label="文字数のカウント対象となるテキストを入力してください。")
text_count = len(input_message)

if selected_item == "物理学の専門家":
    message_content = "あなたは物理学の専門家です。物理学に重点を置いて解説してください。"
elif selected_item == "最新技術の専門家":
    message_content = "あなたは最新技術の専門家です。最新技術に重点を置いて解説してください。"
elif selected_item == "経済の専門家":
    message_content = "あなたは経済の専門家です。経済に重点を置いて解説してください。"

if st.button("実行"):
    st.divider()
    messages = [
        SystemMessage(content=message_content),
        HumanMessage(content=input_message),
    ]

    result = llm(messages)

    print(result.content)

