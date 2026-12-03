import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

CSV_PATH = "OBS_ASOS_DD_20261203212856.csv"

df = pd.read_csv(CSV_PATH, encoding="cp949")

# 날짜 및 결측치 처리
df["일시_dt"] = pd.to_datetime(df["일시"])
df["month"] = df["일시_dt"].dt.month
df["일강수량_결측0"] = df["일강수량(mm)"].fillna(0.0)
df["평균기온_근사"] = (df["최저기온(°C)"] + df["최고기온(°C)"]) / 2.0

# 기온·풍속·습도 기반 체감온도(°C) 타깃 생성
T = df["평균기온_근사"]
V_kmh = df["평균 풍속(m/s)"] * 3.6
RH = df["평균 상대습도(%)"]

wind_chill = (
    13.12
    + 0.6215 * T
    - 11.37 * (V_kmh ** 0.16)
    + 0.3965 * T * (V_kmh ** 0.16)
)
e = (RH / 100.0) * 6.105 * np.exp(17.27 * T / (237.7 + T))
apparent_temp = T + 0.33 * e - 0.70 * df["평균 풍속(m/s)"] - 4.00

df["체감온도"] = np.where(T <= 10.0, wind_chill, apparent_temp)

features = [
    "month",
    "최저기온(°C)",
    "최고기온(°C)",
    "평균 풍속(m/s)",
    "평균 상대습도(%)",
    "일강수량_결측0",
]
target = "체감온도"

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_test)
r2 = r2_score(y_test, preds)
mae = mean_absolute_error(y_test, preds)

print(f"Test R^2: {r2:.4f}")
print(f"Test MAE: {mae:.4f} °C")

joblib.dump({"model": model, "features": features}, "model.joblib")
print("모델 저장 완료: model.joblib")