import streamlit as st

# 페이지 설정
st.set_page_config(page_title="자기소개", layout="wide")

# 배경색 설정
st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] {
        background-color: #E0F6FF;
    }
    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0);
    }
    </style>
    """, unsafe_allow_html=True)

# 헤더
st.title("👋 안녕하세요!")
st.subheader("저는 심하은입니다")

# 소개 섹션
with st.container():
    col1, col2 = st.columns([1, 2])
    with col1:
        st.write("**프로필 사진 영역**")
        st.image("https://i.pinimg.com/736x/6f/c8/1f/6fc81f5b3f5f5f5f5f5f5f5f5f5f5f5f.jpg", width=200)
    with col2:
        st.write("**한줄 소개**")
        st.write("숙명여자대학교 수학과 26학번 심하은입니다.")

st.divider()

# 경력 섹션
st.subheader("📚 경력 및 경험")
st.write("**숙명여자대학교**")
st.write("학생 | 입학: 2026")

st.write("**학익여자고등학교**")
st.write("입학: 2023 | 졸업: 2025")

st.divider()

# 간단한 소개 섹션
st.subheader("💫 간단한 소개")
col1, col2, col3 = st.columns(3)
with col1:
    st.write("**생일**")
    st.write("0724")
with col2:
    st.write("**MBTI**")
    st.write("ENFJ")
with col3:
    st.write("**거주지**")
    st.write("인천")

st.divider()

# 취미 섹션
st.subheader("🎵 취미")
st.write("- 노래듣기")
st.write("- 드라마 보기")

