import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="KBO 최신 성적 조회", layout="wide")
st.title("⚾ KBO 타자 성적 (매일 자동 최신화)")

# ttl=86400 (24시간 = 86400초) 설정으로 하루에 딱 한 번만 인터넷에서 데이터를 가져옵니다.
@st.cache_data(ttl=86400)
def get_kbo_data():
    url = "https://www.koreabaseball.com/Record/Player/HitterBasic/Basic1.aspx"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    table = soup.find("table", {"class": "trecords"})
    if not table:
        return pd.DataFrame()

    # 표 컬럼(제목) 가져오기
    headers_list = [th.text.strip() for th in table.find("thead").find_all("th")]
    
    # 표 내용 가져오기
    rows = []
    for tr in table.find("tbody").find_all("tr"):
        cols = [td.text.strip() for td in tr.find_all("td")]
        if cols:
            rows.append(cols)
            
    df = pd.DataFrame(rows, columns=headers_list)
    return df

# 데이터 불러오기
df = get_kbo_data()

if not df.empty:
    # 검색 기능
    search_name = st.sidebar.text_input("선수 이름 검색")
    
    if search_name:
        df = df[df["선수명"].str.contains(search_name, na=False)]
        
    st.dataframe(df, use_container_width=True)
else:
    st.error("데이터를 불러올 수 없습니다.")
