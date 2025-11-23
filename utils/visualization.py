import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def set_plot_style():
    """设置绘图风格"""
    plt.style.use('seaborn-v0_8-pastel')
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.facecolor'] = 'white'
    plt.rcParams['axes.edgecolor'] = 'gray'

def plot_score_distribution(df):
    """绘制得分分布直方图"""
    set_plot_style()
    
    plt.figure(figsize=(12, 6))
    sns.histplot(df['pts'], bins=30, kde=True, color='blue', edgecolor='black')
    plt.title('Distribution of Points Per Game (pts)', fontsize=16)
    plt.xlabel('Points Per Game', fontsize=14)
    plt.ylabel('Number of Players', fontsize=14)
    plt.grid(True, alpha=0.3)
    
    return plt

def plot_top_players_by_position(df, position, top_n=10):
    """绘制特定位置的顶级球员得分情况"""
    set_plot_style()
    
    # 筛选特定位置的球员
    position_df = df[df['Position'] == position]
    
    # 获取得分最高的前 N 名球员
    top_players = position_df.nlargest(top_n, 'pts')
    
    plt.figure(figsize=(12, 6))
    bars = sns.barplot(x='Player', y='pts', data=top_players, palette='viridis')
    plt.title(f'Top {top_n} {position}s by Points Per Game', fontsize=16)
    plt.xlabel('Player', fontsize=14)
    plt.ylabel('Points Per Game', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    
    # 在柱状图上添加数值标签
    for bar in bars.patches:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{height:.1f}', ha='center', va='bottom')
    
    return plt

def plot_team_performance(df):
    """绘制球队表现对比图"""
    set_plot_style()
    
    # 按球队分组计算平均得分
    team_stats = df.groupby('Team')['pts'].mean().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(14, 7))
    bars = sns.barplot(x=team_stats.index, y=team_stats.values, palette='coolwarm')
    plt.title('Top 10 Teams by Average Points Per Game', fontsize=16)
    plt.xlabel('Team', fontsize=14)
    plt.ylabel('Average Points Per Game', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    
    # 在柱状图上添加数值标签
    for bar in bars.patches:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{height:.1f}', ha='center', va='bottom')
    
    return plt

def plot_scoring_trend(df):
    """绘制得分趋势图"""
    set_plot_style()
    
    # 按年份分组计算平均得分
    yearly_avg = df.groupby(df['Season'].dt.year)['pts'].mean()
    
    plt.figure(figsize=(14, 7))
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2, markersize=8, color='red')
    plt.title('Average Points Per Game Trend (1996-2024)', fontsize=16)
    plt.xlabel('season', fontsize=14)
    plt.ylabel('Average Points Per Game', fontsize=14)
    plt.grid(True, alpha=0.3)
    
    return plt

def create_correlation_heatmap(df):
    """创建相关性热力图"""
    set_plot_style()
    
    # 选择数值型列计算相关性
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    correlation = df[numeric_cols].corr()
    
    plt.figure(figsize=(14, 10))
    sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
    plt.title('Correlation Heatmap of NBA Player Statistics', fontsize=16)
    
    return plt

def create_interactive_scatter(df):
    """创建交互式散点图"""
    # 创建散点图，展示得分与助攻的关系，按位置区分颜色
    fig = px.scatter(df, x='pts', y='ast', color='Position', 
                    title='Points vs Assists by Position',
                    labels={'pts': 'Points Per Game', 'ast': 'Assists Per Game'},
                    hover_data=['Player', 'season'])
    
    return fig

def create_radar_chart(df, player_name):
    """创建球员能力雷达图"""
    # 获取指定球员的数据
    player = df[df['Player'] == player_name].iloc[0]
    
    # 选择雷达图的指标
    categories = ['pts', 'ast', 'reb', 'FG%', '3P%', 'FT%']
    
    # 创建雷达图
    fig = go.Figure(data=go.Scatterpolar(
        r=[player[cat] for cat in categories],
        theta=categories,
        fill='toself'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, max([player[cat] for cat in categories]) * 1.1]
            )
        ),
        title=f'{player_name}\'s Performance Radar Chart',
        showlegend=False
    )
    
    return fig