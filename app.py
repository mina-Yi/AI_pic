import streamlit as st
from PIL import Image
import random
import pygame
import os

# 初始化pygame混音器（播放音乐）
pygame.mixer.init()

# --------------------------
# 页面配置（必须放在最顶部）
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
    st.image(home_img, use_column_width=False)
except:
    st.warning("请将 1.png 放在程序同一目录下")

# --------------------------
# 图片与音乐资源（和原代码一致）
# --------------------------
views = ["view1.png", "view2.png", "view3.jpg", "view4.jpg"]
teachers = ["tea1.png", "tea2.png", "tea3.png"]

# 会话状态：记录当前展示的图片、音乐、分类
if "current_img" not in st.session_state:
    st.session_state.current_img = None
if "current_sound" not in st.session_state:
    st.session_state.current_sound = None
if "show_mode" not in st.session_state:
    st.session_state.show_mode = None  # None / 风景 / 人文


# --------------------------
# 功能函数
# --------------------------
def stop_music():
    """停止当前音乐"""
    if st.session_state.current_sound:
        st.session_state.current_sound.stop()
        st.session_state.current_sound = None

def play_music(music_file):
    """播放指定音乐"""
    stop_music()
    if os.path.exists(music_file):
        sound = pygame.mixer.Sound(music_file)
        sound.play(loops=-1)  # 循环播放
        st.session_state.current_sound = sound

def show_scenery():
    """展示校园风景"""
    st.session_state.show_mode = "风景"
    play_music("校园晨光 .mp3")
    st.session_state.current_img = "view1.png"

def show_humanity():
    """展示人文风格"""
    st.session_state.show_mode = "人文"
    play_music("信念之光 .mp3")
    st.session_state.current_img = "tea1.png"

def change_random_img():
    """随机切换图片"""
    if st.session_state.show_mode == "风景":
        st.session_state.current_img = random.choice(views)
    elif st.session_state.show_mode == "人文":
        st.session_state.current_img = random.choice(teachers)

def close_show():
    """关闭展示，回到首页"""
    stop_music()
    st.session_state.show_mode = None
    st.session_state.current_img = None


# --------------------------
# 主界面按钮
# --------------------------
col1, col2 = st.columns(2)
with col1:
    st.button("🌿 校园风景", on_click=show_scenery)
with col2:
    st.button("👩‍🏫 人文风格", on_click=show_humanity)

st.divider()  # 分割线

# --------------------------
# 展示区：根据模式显示图片和切换按钮
# --------------------------
if st.session_state.show_mode and st.session_state.current_img:
    # 展示标题
    mode_title = "校园风景" if st.session_state.show_mode == "风景" else "人文风格"
    st.subheader(f"🖼️ {mode_title}")

    # 展示图片
    try:
        img = Image.open(st.session_state.current_img).resize((350, 350))
        st.image(img, use_column_width=False)
    except:
        st.error(f"图片 {st.session_state.current_img} 不存在！")

    # 切换按钮 + 关闭按钮
    c1, c2 = st.columns(2)
    with c1:
        st.button("🔀 随机切换", on_click=change_random_img)
    with c2:
        st.button("❌ 关闭展示", on_click=close_show)

# --------------------------
# 程序结束时自动停止音乐
# --------------------------
import atexit
atexit.register(stop_music)
