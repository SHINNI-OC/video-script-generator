import streamlit as st
from utils import generate_script

st.title("视频脚本生成器")

with st.sidebar:
    api_key = st.text_input("请输入OpenAI API密钥：", type="password")
    api_base = st.text_input("请输入OpenAI API地址：")
    st.markdown("[获取OpenAI API密钥](https://platform.openai.com/account/api-keys)")

subject = st.text_input("请输入视频的主题")
video_length = st.number_input("请输入视频的时长（单位：分钟）", min_value=0.1, step=0.1)
creativity = st.slider("请输入视频脚本的创造力（数字小说明更严谨，数字大说明更多样）", min_value=0.0, max_value=1.0, value=0.2, step=0.1)

submit = st.button("生成脚本")

if submit and not api_key:
    st.info("请输入你的OpenAI API密钥")
    st.stop()
if submit and not api_base:
    st.info("请输入你的OpenAI API URL")
    st.stop()
if submit and not subject:
    st.info("请输入要生成的视频主题")
    st.stop()
if submit and not video_length >= 0.1:
    st.info("视频时长必须大于0.1")
    st.stop()
if submit:
    with st.spinner("正在生成视频脚本..."):
        search_result, title, script = generate_script(subject, video_length, creativity, api_key, api_base)
    st.success("视频脚本已生成！")
    st.subheader("标题：")
    st.write(title)
    st.subheader("脚本：")
    st.write(script)
    with st.expander("维基百科检索结果："):
        st.subheader("检索结果：")
        st.write(search_result)