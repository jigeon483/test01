import streamlit as st
from PIL import Image

st.set_page_config(page_title="기분 색상 앱", layout="centered")

st.title("🎨 오늘의 기분 색상 선택 앱 (CSS / style / HTML 없음)")

# 기분 선택
mood = st.selectbox(
    "오늘 기분은 어떤가요?",
    ["😃 행복함", "😐 평범함", "😢 슬픔", "😡 화남", "😌 차분함"]
)

# 기분별 RGB 색상
mood_colors = {
    "😃 행복함": (255, 224, 102),
    "😐 평범함": (189, 189, 189),
    "😢 슬픔":  (116, 185, 255),
    "😡 화남":  (255, 118, 117),
    "😌 차분함": (163, 228, 215)
}

color = mood_colors[mood]

# 색깔 이미지 생성 (가로 800px, 세로 400px)
img = Image.new("RGB", (800, 400), color)

st.subheader(f"현재 기분 색상: {mood}")

# 이미지 출력
st.image(img, use_container_width=True)

