import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

url = "http://www.weather.com.cn/weather/101280101.shtml"

resp = requests.get(url, headers=headers, timeout=10)
resp.raise_for_status()
resp.encoding = "utf-8"
soup = BeautifulSoup(resp.text, "lxml")

forecast_list = soup.select(".t.clearfix li")
data = []

for item in forecast_list:
    try:
        date = item.select_one("h1").get_text(strip=True)
        weather = item.select_one(".wea").get_text(strip=True)
        tem_text = item.select_one(".tem").get_text(strip=True)
        wind = item.select_one(".win").get_text(strip=True)

        # 拆分温度（高温/低温）
        temps = tem_text.split("/")
        low = temps[-1].replace("℃", "").strip()
        high = temps[0].replace("℃", "").strip()

        data.append({
            "日期": date,
            "天气": weather,
            "最低温": int(low),
            "最高温": int(high),
            "风向风力": wind
        })
    except:
        continue

# 转为DataFrame
df = pd.DataFrame(data)
print("====原始数据====")
print(df)

# 简单数据分析
print("\n====统计分析====")
print("平均最高温度：", df["最高温"].mean())
print("平均最低温度：", df["最低温"].mean())
print("最高温最大值：", df["最高温"].max())
print("最低温最小值：", df["最低温"].min())

# 保存 csv
df.to_csv("weather_gz.csv", index=False, encoding="utf-8-sig")

# 绘图
plt.figure(figsize=(10, 5))
plt.plot(df["日期"], df["最高温"], marker="o", label="最高温")
plt.plot(df["日期"], df["最低温"], marker="s", label="最低温")
plt.title("广州七日预报温度趋势")
plt.xlabel("日期")
plt.ylabel("温度 ℃")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
