import streamlit as st
from datetime import datetime
import json
import os
from agent import generate_answer

def save_session():
    # 保存会话数据
    if st.session_state.session_id:
        session_data = {
            "session_id": st.session_state.session_id,
            "nick_name": st.session_state.nick_name,
            "style":st.session_state.style,
            "messages": st.session_state.messages
        }
        # 如果文件夹不存在则创建
        if not os.path.exists("sessions"):
            os.makedirs("sessions")

        # 保存会话信息
        with open(f"sessions/{st.session_state.session_id}.json", "w", encoding="UTF-8") as f:
            json.dump(session_data, f, indent=4, ensure_ascii=False)

#生成会话标识函数
def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#展示会话列表
def load_sessions():
    session_list = []
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")  #加载session目录下的文件
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

#加载会话信息
def load_session_content(session_name):
    if os.path.exists(f"sessions/{session_name}.json"):
        #读取会话数据
        try:
            with open(f"sessions/{session_name}.json","r",encoding="UTF-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.style = session_data["style"]
                st.session_state.session_id = session_name
        except:
            st.error("加载会话信息失败！")

#删除会话
def delete_session(session_name):
    if os.path.exists(f"sessions/{session_name}.json"):
        try:
            os.remove(f"sessions/{session_name}.json")
            #如果删除的是当前会话需要清空界面消息
            if session_name == st.session_state.session_id:
                st.session_state.messages = []
                st.session_state.session_id = generate_session_id() #删除同时构建新会话
        except:
            st.error("删除会话失败！")

#页面设置
st.set_page_config(
    page_title="Python学习助手",
    page_icon="😸",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
    }
)

#大标题
st.title("Python学习助手")

#初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

#昵称
if "nick_name" not in st.session_state:
    st.session_state.nick_name = ""

#教学风格
if "style" not in st.session_state:
    st.session_state.style = ""

#会话标识
if "session_id" not in st.session_state:
    st.session_state.session_id = generate_session_id()

#侧边栏
with st.sidebar:
    st.title("欢迎使用Python学习助手")
    #新建会话按钮
    if st.button("新建会话",icon="➕️",width="stretch"):
        #保存当前会话信息
        save_session()

        #创建新的会话
        if st.session_state.messages:   #没进行交互聊天就不创建新会话
            st.session_state.messages = []
            st.session_state.session_id = generate_session_id()
            save_session()
            st.rerun()

    #历史会话
    st.text("历史会话")
    session_list = load_sessions()
    for session in session_list:
        col1, col2 = st.columns([4,1])
        with col1:
            #三元运算符应用：值1 if 条件 else 值2
            if st.button(session,width= "stretch",icon="📃",type="primary" if session==st.session_state.session_id else "secondary"):
                #加载会话信息
                load_session_content(session)
                st.rerun()
        with col2:
            if st.button("",width="stretch",icon="🗑️",key=session):
                delete_session(session)
                st.rerun()

    #分割线
    st.divider()


    st.subheader("助手信息")
    nick_name = st.text_input("昵称", placeholder="为你的学习助手取个昵称吧",value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    style = st.text_area("教学方式", placeholder="请输入你喜欢的教学方式",value=st.session_state.style)
    if style:
        st.session_state.style = style

prompt = st.chat_input("请输入您的问题")

#显示聊天信息
st.text(f"会话名称：{st.session_state.session_id}")
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

if prompt:
    st.chat_message("user").write(prompt)
    #保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": prompt})

    response_message = st.empty()  # 创建一个空的st容器用于显示大模型返回结果
    with st.status("正在查询知识库...") as status:
        answer = generate_answer(
        prompt,
        st.session_state.nick_name,
        st.session_state.style,
        st.session_state.messages
        )
        full_response = ""
        for chunk in answer:
            full_response += chunk
            response_message.chat_message("assistant").write(full_response)
        status.update(label="查询完成", state="complete")
        st.session_state.messages.append({"role": "assistant", "content": full_response})

    save_session()

