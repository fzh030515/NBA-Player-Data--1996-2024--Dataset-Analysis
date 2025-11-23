import streamlit as st
import pandas as pd  # 我们需要导入pandas来处理数据
from utils.data_loader import load_nba_data
from utils.data_cleaner import clean_nba_data
from sections.data_overview import show_data_overview
from sections.player_analysis import show_player_analysis
from sections.trend_analysis import show_trend_analysis

# 设置页面配置
st.set_page_config(
    page_title="NBA Player Data Analysis (1996-2024)",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """主函数，运行 Streamlit 应用"""
    # 添加页面标题和介绍
    st.title("NBA Player Data Analysis (1996-2024)")
    st.markdown("""
    This application provides a comprehensive analysis of NBA player data from 1996 to 2024. 
    You can explore various aspects of player and team performance, as well as trends over time.
    """)
    
    # 加载和清洗数据
    with st.spinner("Loading and processing data..."):
        df = load_nba_data()
        
        if df is not None:
            # 在清洗前，先查看一下原始数据的样子
            # st.write("Before cleaning:", df[['Player', 'pts']].head()) # 可选：取消注释以查看清洗前数据
            
            df = clean_nba_data(df)
            st.success("Data loaded and processed successfully!")
        else:
            st.error("Failed to load data. Please check if the data file exists in the data directory.")
            return
    
    # ==================== 开始：添加调试代码 ====================
    # 在侧边栏添加一个调试信息部分
    with st.sidebar.expander("🔍 Debug Info (Click to Expand)", expanded=False):
        st.subheader("DataFrame Info After Cleaning")
        
        # 1. 显示数据框的基本信息
        st.write(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")
        
        # 2. 检查'pts'列是否存在
        if 'pts' in df.columns:
            st.write("✅ 'pts' column exists.")
            
            # 3. 显示'pts'列的基本统计信息
            st.subheader("'pts' Column Statistics")
            pts_stats = df['pts'].describe()
            st.write(pts_stats)
            
            # 4. 显示'pts'列的前10个值，看看是否有重复
            st.subheader("First 10 values of 'pts'")
            st.write(df['pts'].head(10).tolist())
            
            # 5. 检查是否所有'pts'值都相同
            all_same_pts = df['pts'].nunique() == 1
            st.write(f"⚠️ All 'pts' values are the same: {all_same_pts}")
            
            if all_same_pts:
                st.warning("All values in the 'pts' column are identical! The issue is in the data cleaning process.")
        
        else:
            st.warning("❌ 'pts' column does NOT exist in the DataFrame.")
        
        # 6. 显示几行包含关键信息的数据，供直观检查
        st.subheader("Sample Data (First 5 rows)")
        # 选择一些关键列进行显示
        display_columns = ['Player', 'Position', 'pts', 'ast', 'reb']
        # 过滤掉数据框中不存在的列
        display_columns = [col for col in display_columns if col in df.columns]
        st.dataframe(df[display_columns].head())
    # ==================== 结束：添加调试代码 ====================
    
    # 创建侧边栏导航
    st.sidebar.title("Navigation")
    selected_section = st.sidebar.radio(
        "Go to",
        ["Data Overview", "Player Analysis", "Trend Analysis"]
    )
    
    # 根据选择显示不同的页面
    if selected_section == "Data Overview":
        show_data_overview(df)
    elif selected_section == "Player Analysis":
        # 在调用分析函数前，df已经是我们检查过的那个数据框
        show_player_analysis(df)
    elif selected_section == "Trend Analysis":
        show_trend_analysis(df)
    
    # 添加页脚
    st.markdown("---")
    st.markdown("""
    **NBA Player Data Analysis (1996-2024)**  
    Data Source: Kaggle - NBA Dataset (1996-2024)  
    Created with Streamlit, Pandas, and Matplotlib
    """)

if __name__ == "__main__":
    main()