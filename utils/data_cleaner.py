import pandas as pd
import numpy as np
from datetime import datetime

def parse_season(season_str):
    """
    解析不同格式的赛季字符串，统一转换为赛季开始年份的1月1日。
    支持的格式：
    - "Jan-00" -> 2000-01-01
    - "2012-13" -> 2012-01-01
    - "2023" -> 2023-01-01
    """
    if pd.isna(season_str):
        return None
    
    season_str = str(season_str).strip()
    
    # 格式1: "2012-13" -> 取前面的年份
    if '-' in season_str and len(season_str) == 7:
        try:
            year = int(season_str.split('-')[0])
            return datetime(year, 1, 1)
        except:
            pass
    
    # 格式2: "Jan-00" -> 月份-年份
    try:
        return pd.to_datetime(season_str, format='%b-%y')
    except:
        pass
    
    # 格式3: "2023" -> 纯年份
    try:
        year = int(season_str)
        return datetime(year, 1, 1)
    except:
        pass
    
    # 如果所有格式都匹配失败，返回NaT（Not a Time）
    return pd.NaT

# 在 clean_nba_data 函数中调用上面的解析函数
def clean_nba_data(df):
    """清洗 NBA 球员数据"""
    # 复制数据以避免修改原始数据
    cleaned_df = df.copy()
    
    # --- 修改开始 ---
    
    # 1. 定义不需要用均值填充的球员统计列
    # 根据你的实际列名进行调整
    player_stats_cols = ['pts', 'ast', 'reb', 'FG%', '3P%', 'FT%', 'TOV'] 
    
    # 2. 获取数值型列，但排除球员统计列
    numeric_cols = cleaned_df.select_dtypes(include=['int64', 'float64']).columns
    cols_to_impute = [col for col in numeric_cols if col not in player_stats_cols]
    
    # 3. 只对非球员统计的数值型列使用均值填充
    if cols_to_impute:
        cleaned_df[cols_to_impute] = cleaned_df[cols_to_impute].fillna(cleaned_df[cols_to_impute].mean())
    
    # --- 修改结束 ---
    
    # 对于字符型列，使用众数填充
    categorical_cols = cleaned_df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        # 检查众数是否存在，避免报错
        if not cleaned_df[col].mode().empty:
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])
        else:
            cleaned_df[col] = cleaned_df[col].fillna('') # 用空字符串填充
    
    # 处理异常值 - 使用 IQR 方法
    # 同样，我们只对非球员统计列进行异常值处理，或者可以完全移除这一步
    # 对于球员数据，异常值（如极高的得分）可能是真实的
    cols_to_handle_outliers = [col for col in numeric_cols if col not in player_stats_cols and col != 'season']
    for col in cols_to_handle_outliers:
        Q1 = cleaned_df[col].quantile(0.25)
        Q3 = cleaned_df[col].quantile(0.75)
        IQR = Q3 - Q1
        
        if IQR > 0: # 避免除以零
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            # 将异常值替换为边界值
            cleaned_df[col] = np.where(cleaned_df[col] < lower_bound, lower_bound, cleaned_df[col])
            cleaned_df[col] = np.where(cleaned_df[col] > upper_bound, upper_bound, cleaned_df[col])
    
    # 转换赛季列的日期格式（处理混合格式）
    if 'season' in cleaned_df.columns:
        cleaned_df['Season'] = cleaned_df['season'].apply(parse_season)
    
    return cleaned_df