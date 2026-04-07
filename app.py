import streamlit as st
from PIL import Image
import random
import os

# --------------------------
# 页面配置
# --------------------------
st.set_page_config(
    page_title="橄榄树的AI画展",
    page_icon="🖼️",
    layout="centered"
)

# --------------------------
# 全局样式美化
# --------------------------
st.markdown("""
<style>
    .title {
        text-align: center;
        color: #D2691E;
        font-size: 40px !important;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .stButton>button {
        font-size: 16px;
        height: 50px;
        width: 250px;
        border-radius: 8px;
        border-width: 3px;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------
# 主标题
# --------------------------
st.markdown('<p class="title">橄榄树的AI画展</p>', unsafe_allow_html=True)

# 首页默认图片
try:
    home_img = Image.open("1.png").resize((250, 250))
    st.image(home_img)
except:
    st.warning("请将 1.png 放在程序同一目录下")

# --------------------------
# 资源列表
# --------------------------
views = ["view1.png", "view2.png", "view3.jpg", "view4.jpg"]
teachers = ["tea1.png", "tea2.png", "tea3.png"]

# 会话状态
if "current_img" not in st.session_state:
    st.session_state.current_img = None
if "show_mode" not in st.session_state:
    st.session_state.show_mode = None

# --------------------------
# 功能函数
# --------------------------
def show_scenery():
    st.session_state.show_mode = "风景"
    st.session_state.current_img = "view1.png"

def show_humanity():
    st.session_state.show_mode = "人文"
    st.session_state.current_img = "tea1.png"

def change_random_img():
    if st.session_state.show_mode == "风景":
        st.session_state.current_img = random.choice(views)
    elif st.session_state.show_mode == "人文":
        st.session_state.current_img = random.choice(teachers)

def close_show():
    st.session_state.show_mode = None
    st.session_state.current_img = None

# --------------------------
# 主按钮
# --------------------------
col1, col2 = st.columns(2)
with col1:
    st.button("🌿 校园风景", on_click=show_scenery)
with col2:
    st.button("👩‍🏫 人文风格", on_click=show_humanity)

st.divider()

# --------------------------
# 展示区
# --------------------------
if st.session_state.show_mode and st.session_state.current_img:
    mode_title = "校园风景" if st.session_state.show_mode == "风景" else "人文风格"
    st.subheader(f"🖼️ {mode_title}")

    # 播放音乐
    try:
        if st.session_state.show_mode == "风景":
            st.audio("校园晨光 .mp3", format="audio/mp3", loop=True)
        else:
            st.audio("信念之光 .mp3", format="audio/mp3", loop=True)
    except:
        st.info("音乐文件未找到，不影响图片展示")

    # 展示图片
    try:
        img = Image.open(st.session_state.current_img).resize((400, 400))
        st.image(img)
    except:
        st.error(f"图片 {st.session_state.current_img} 不存在")

    # 切换与关闭
    c1, c2 = st.columns(2)
    with c1:
        st.button("🔀 随机切换", on_click=change_random_img)
    with c2:
        st.button("❌ 关闭展示", on_click=close_show)
