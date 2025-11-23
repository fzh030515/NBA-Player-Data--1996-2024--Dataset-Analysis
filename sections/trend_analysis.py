import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.visualization import plot_scoring_trend, set_plot_style

def show_trend_analysis(df):
    """展示趋势分析页面"""
    st.title("NBA Trends Analysis (1996-2024)")
    
    # 得分趋势
    st.header("Scoring Trend Over Time")
    fig = plot_scoring_trend(df)
    st.pyplot(fig)
    
    # 三分球趋势
    st.header("3-Point Shooting Trend")
    
    # 按年份分组计算三分球相关统计
    three_point_trend = df.groupby(df['Season'].dt.year).agg({
        '3PA': 'mean',  # 平均三分出手次数
        '3P': 'mean',   # 平均三分命中次数
        '3P%': 'mean'   # 平均三分命中率
    })
    
    set_plot_style()
    fig, ax1 = plt.subplots(figsize=(14, 7))
    
    # 绘制三分出手和命中次数
    ax1.set_xlabel('Season', fontsize=14)
    ax1.set_ylabel('3-Point Attempts/Makes', fontsize=14)
    ax1.plot(three_point_trend.index, three_point_trend['3PA'], 'b-', marker='o', label='3PA')
    ax1.plot(three_point_trend.index, three_point_trend['3P'], 'g-', marker='s', label='3P')
    ax1.tick_params(axis='y')
    ax1.legend(loc='upper left')
    
    # 创建第二个y轴显示命中率
    ax2 = ax1.twinx()
    ax2.set_ylabel('3-Point Percentage', fontsize=14)
    ax2.plot(three_point_trend.index, three_point_trend['3P%'], 'r-', marker='^', label='3P%')
    ax2.tick_params(axis='y')
    ax2.legend(loc='upper right')
    
    plt.title('3-Point Shooting Trend (1996-2024)', fontsize=16)
    plt.grid(True, alpha=0.3)
    
    st.pyplot(fig)
    
    # 位置演变趋势
    st.header("Player Position Evolution")
    
    # 按年份计算各位置球员的比例
    position_trend = df.groupby([df['Season'].dt.year, 'Position']).size().unstack()
    position_percentage = position_trend.div(position_trend.sum(axis=1), axis=0) * 100
    
    set_plot_style()
    plt.figure(figsize=(14, 8))
    position_percentage.plot(kind='area', stacked=True, colormap='viridis', alpha=0.7, ax=plt.gca())
    plt.title('Distribution of Player Positions Over Time', fontsize=16)
    plt.xlabel('Season]', fontsize=14)
    plt.ylabel('Percentage of Players (%)', fontsize=14)
    plt.grid(True, alpha=0.3)
    plt.legend(title='Position')
    
    st.pyplot(plt)
    
    # 数据总结
    st.header("Key Observations")
    
    observations = [
        "1. Scoring has consistently increased over the past 28 years, indicating a more offensive-oriented game.",
        "2. Three-point shooting has become increasingly important, with both attempts and makes rising significantly.",
        "3. The league has seen a shift towards more versatile players, with position boundaries becoming less distinct.",
        "4. Player efficiency has generally improved, reflecting better training, nutrition, and game strategy.",
        "5. The style of play has evolved from a more inside-oriented game to a more perimeter-oriented game."
    ]
    
    for obs in observations:
        st.write(obs)