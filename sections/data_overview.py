import streamlit as st
import pandas as pd
from utils.visualization import plot_score_distribution, create_correlation_heatmap

def show_data_overview(df):
    """展示数据概览页面"""
    st.title("NBA Player Data Overview (1996-2024)")
    
    # 显示数据集基本信息
    st.header("Dataset Basic Information")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Total Player Seasons", len(df))
    
    with col2:
        st.metric("Time Period", "1996-2024")
    
    # 显示数据框的前几行
    st.subheader("Sample Data")
    st.dataframe(df.head())
    
    # 显示数据统计信息
    st.subheader("Data Statistics")
    st.dataframe(df.describe())
    
    # 显示得分分布
    st.header("Points Distribution")
    fig = plot_score_distribution(df)
    st.pyplot(fig)
    
    # 显示相关性热力图
    st.header("Correlation Between Statistics")
    fig = create_correlation_heatmap(df)
    st.pyplot(fig)

# 确保文件末尾没有任何多余的代码