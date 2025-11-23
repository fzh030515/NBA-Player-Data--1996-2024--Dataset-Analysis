import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.visualization import plot_team_performance, set_plot_style

def show_team_analysis(df):
    """展示球队分析页面"""
    st.title("NBA Team Performance Analysis")
    
    # 球队得分排名
    st.header("Team Scoring Rankings")
    fig = plot_team_performance(df)
    st.pyplot(fig)
    
    # 选择球队进行详细分析
    st.header("Team Detailed Analysis")
    
    # 选择球队
    teams = df['Team'].unique()
    selected_team = st.selectbox("Select a Team", teams)
    
    # 筛选该球队的数据
    team_data = df[df['Team'] == selected_team]
    
    # 显示球队基本信息
    st.subheader(f"{selected_team} Team Statistics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Average Points", f"{team_data['PTS'].mean():.2f}")
        st.metric("Average Assists", f"{team_data['AST'].mean():.2f}")
    
    with col2:
        st.metric("Average Rebounds", f"{team_data['TRB'].mean():.2f}")
        st.metric("Average Steals", f"{team_data['STL'].mean():.2f}")
    
    with col3:
        st.metric("Average Blocks", f"{team_data['BLK'].mean():.2f}")
        st.metric("Field Goal %", f"{team_data['FG%'].mean():.3f}")
    
    # 球队球员得分排名
    st.subheader(f"{selected_team} Top Scorers")
    
    # 选择显示的球员数量
    top_n = st.slider("Number of Players", min_value=3, max_value=15, value=5)
    
    # 获取球队得分最高的球员
    team_top_scorers = team_data.nlargest(top_n, 'PTS')
    
    set_plot_style()
    plt.figure(figsize=(10, 6))
    bars = plt.bar(team_top_scorers['Player'], team_top_scorers['PTS'], color='green')
    plt.title(f"{selected_team} Top {top_n} Scorers", fontsize=16)
    plt.xlabel("Player", fontsize=14)
    plt.ylabel("Points Per Game", fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    
    # 在柱状图上添加数值标签
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{height:.1f}', ha='center', va='bottom')
    
    st.pyplot(plt)
    
    # 球队历年表现趋势
    st.subheader(f"{selected_team} Performance Trend")
    
    # 按年份分组计算平均得分
    team_yearly = team_data.groupby(team_data['Year'].dt.year)['PTS'].mean()
    
    set_plot_style()
    plt.figure(figsize=(12, 6))
    plt.plot(team_yearly.index, team_yearly.values, marker='o', linewidth=2, markersize=8, color='purple')
    plt.title(f"{selected_team} Average Points Per Game by Year", fontsize=16)
    plt.xlabel("Year", fontsize=14)
    plt.ylabel("Average Points Per Game", fontsize=14)
    plt.grid(True, alpha=0.3)
    
    st.pyplot(plt)