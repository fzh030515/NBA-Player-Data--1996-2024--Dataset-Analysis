import pandas as pd
import os

def load_nba_data():
    """加载 NBA 球员数据"""
    data_path = os.path.join('data', 'NBA_players_data.csv')
    
    try:
        # 尝试加载数据
        df = pd.read_csv(data_path)
        return df
    except FileNotFoundError:
        print(f"Error: The file {data_path} was not found.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None