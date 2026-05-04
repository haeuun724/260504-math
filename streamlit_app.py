import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from matplotlib import font_manager as fm
import os

# 한글 폰트 설정
font_path = os.path.join(os.path.dirname(__file__), 'fonts/NanumGothic-Bold.ttf')
font_prop = fm.FontProperties(fname=font_path)
plt.rcParams['font.family'] = font_prop.get_name()
plt.rcParams['axes.unicode_minus'] = False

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

st.divider()

# 시각화 섹션
st.subheader("📊 시각화")

# 탭으로 여러 차트 표시
tab1, tab2, tab3 = st.tabs(["분포 분석", "데이터 상관관계", "시계열 데이터"])

# 탭 1: 히스토그램과 분포 (Matplotlib + Seaborn)
with tab1:
    st.write("**정규분포 히스토그램**")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    data = np.random.normal(100, 15, 1000)
    sns.histplot(data, kde=True, bins=30, ax=ax, color='skyblue', edgecolor='black')
    ax.set_xlabel('값', fontsize=12, fontproperties=font_prop)
    ax.set_ylabel('빈도', fontsize=12, fontproperties=font_prop)
    ax.set_title('정규분포 데이터 분석', fontsize=14, fontweight='bold', fontproperties=font_prop)
    plt.tight_layout()
    st.pyplot(fig)

# 탭 2: 상관관계 히트맵 (Seaborn)
with tab2:
    st.write("**변수 간 상관관계**")
    
    # 샘플 데이터 생성
    data = pd.DataFrame({
        '판매량': np.random.randint(100, 1000, 100),
        '광고비': np.random.randint(10, 100, 100),
        '고객만족도': np.random.randint(1, 10, 100),
        '재방문율': np.random.randint(20, 100, 100)
    })
    
    fig, ax = plt.subplots(figsize=(8, 6))
    correlation = data.corr()
    sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
                cbar_kws={'label': '상관계수'}, ax=ax, square=True)
    ax.set_title('변수 간 상관관계 분석', fontsize=14, fontweight='bold', fontproperties=font_prop)
    ax.set_xticklabels(ax.get_xticklabels(), fontproperties=font_prop)
    ax.set_yticklabels(ax.get_yticklabels(), fontproperties=font_prop)
    ax.collections[0].colorbar.ax.yaxis.label.set_fontproperties(font_prop)
    plt.tight_layout()
    st.pyplot(fig)

# 탭 3: 시계열 데이터 (Plotly)
with tab3:
    st.write("**월별 매출 추이**")
    
    months = ['1월', '2월', '3월', '4월', '5월', '6월', 
              '7월', '8월', '9월', '10월', '11월', '12월']
    sales = [45000, 52000, 48000, 61000, 55000, 67000,
             72000, 68000, 75000, 82000, 78000, 90000]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=sales,
        mode='lines+markers',
        name='매출',
        line=dict(color='#FF6B6B', width=3),
        marker=dict(size=10)
    ))
    fig.update_layout(
        title='월별 매출 추이',
        xaxis_title='월',
        yaxis_title='매출(단위: 만원)',
        font=dict(size=12, family='NanumGothic-Bold'),
        hovermode='x unified',
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

