import pandas as pd

df = pd.read_csv("statistics_on_daily_passenger_traffic.csv", encoding="utf-8-sig")
df["日期"] = pd.to_datetime(df["日期"], format="%d-%m-%Y")

def period(d):
    if d < pd.Timestamp("2023-01-08"):
        return "封关期"
    elif d < pd.Timestamp("2023-02-06"):
        return "首阶段通关"
    else:
        return "全面复常期"
df["阶段"] = df["日期"].apply(period)

# 各口岸在三个阶段的总量
station_stage = df.groupby(["管制站", "阶段"])["总计"].sum().unstack(fill_value=0)
# 恢复倍数 = 复常期 / 封关期（封关期为0的口岸显示为NaN，这是对的）
denom = station_stage["封关期"].astype(float).replace(0, float("nan"))
station_stage["恢复倍数"] = (station_stage["全面复常期"] / denom).round(1)
station_stage = station_stage.sort_values("全面复常期", ascending=False)
print(station_stage.to_string())

# 复常期各口岸占比
total = station_stage["全面复常期"].sum()
station_stage["复常期占比%"] = (station_stage["全面复常期"] / total * 100).round(1)
print("\n按复常期占比排序：")
print(station_stage[["全面复常期", "复常期占比%", "恢复倍数"]].to_string())