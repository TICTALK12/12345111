import pandas as pd

# KBO 웹사이트의 표를 그대로 읽어옵니다.
url = "https://www.koreabaseball.com/Record/Player/HitterBasic/Basic1.aspx"
df = pd.read_html(url)[0]

# kbo_data.csv 라는 파일로 내 컴퓨터에 저장합니다.
df.to_csv("kbo_data.csv", index=False, encoding="utf-8-sig")
print("업데이트 완료!")
