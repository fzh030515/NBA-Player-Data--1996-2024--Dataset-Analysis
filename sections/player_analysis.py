import streamlit as st
import pandas as pd
from utils.visualization import plot_top_players_by_position, create_radar_chart, create_interactive_scatter

def show_player_analysis(df):
    """展示球员分析页面"""
    st.title("NBA Player Performance Analysis")
    
    # 按位置分析顶级球员
    st.header("Top Players by Position")
    
    # 选择位置
    positions = df['Position'].unique()
    selected_position = st.selectbox("Select Position", positions)
    
    # 选择显示的球员数量
    top_n = st.slider("Number of Players to Show", min_value=5, max_value=20, value=10)
    
    # 绘制顶级球员得分图
    fig = plot_top_players_by_position(df, selected_position, top_n)
    st.pyplot(fig)
    
    # 球员详细数据查询
    st.header("Player Detailed Statistics")
    
    # 选择球员
    players = df['Player'].unique()
    selected_player = st.selectbox("Select a Player", players)
    
 # 显示球员详细数据
    player_data = df[df['Player'] == selected_player].iloc[0]
    st.subheader(f"{selected_player}") # 只显示球员姓名
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Points Per Game", f"{player_data['pts']:.2f}")
        st.metric("Assists Per Game", f"{player_data['ast']:.2f}")
        st.metric("Rebounds Per Game", f"{player_data['reb']:.2f}")
    
    with col2:
        st.metric("Field Goal %", f"{player_data['FG%']:.3f}")
        st.metric("3-Point %", f"{player_data['3P%']:.3f}")
        st.metric("Free Throw %", f"{player_data['FT%']:.3f}")
    
    with col3:
        st.metric("Turnovers Per Game", f"{player_data['TOV']:.2f}")
    
    # 球员能力雷达图
    st.subheader("Player Ability Radar Chart")
    fig = create_radar_chart(df, selected_player)
    st.plotly_chart(fig)
    
    # 交互式散点图：得分 vs 助攻
    st.header("Points vs Assists Analysis")
    fig = create_interactive_scatter(df)
    st.plotly_chart(fig)