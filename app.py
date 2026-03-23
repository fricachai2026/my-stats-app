import streamlit as st
import pandas as pd
import numpy as np

# 頁面設定
st.set_page_config(page_title="敘述性統計計算器", layout="centered")

st.title("📊 基本敘述性統計工具")
st.write("請在下方輸入數值，系統將自動計算統計量。")

# 輸入介面：文字輸入
input_data = st.text_area("請輸入數值（以逗號或空格分隔）:", "10, 20, 30, 40, 50")

# 資料處理邏輯
def get_stats(data_list):
    df = pd.DataFrame(data_list, columns=['數值'])
    stats = df['數值'].describe().to_frame().T
    # 增加額外統計量
    stats['變異數 (Var)'] = df['數值'].var()
    stats['中位數 (Median)'] = df['數值'].median()
    return stats

try:
    # 格式化輸入
    clean_data = input_data.replace(',', ' ').split()
    numeric_data = [float(x) for x in clean_data]

    if numeric_data:
        st.subheader("📈 統計結果")
        res = get_stats(numeric_data)
        
        # 重新命名欄位以符合中文習慣
        res = res.rename(columns={
            'count': '樣本數',
            'mean': '平均值',
            'std': '標準差',
            'min': '最小值',
            '25%': '第 25 百分位',
            '50%': '第 50 百分位 (中位數)',
            '75%': '第 75 百分位',
            'max': '最大值'
        })
        
        # 顯示表格
        st.dataframe(res.T.style.format("{:.2f}"))

        # 視覺化展示
        st.subheader("🔔 分佈預覽")
        st.line_chart(numeric_data)
    else:
        st.warning("請輸入有效的數字。")

except ValueError:
    st.error("偵測到非數字字元，請確保輸入內容僅包含數字、逗號或空格。")