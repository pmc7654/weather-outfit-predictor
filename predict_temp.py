import joblib
import pandas as pd


def predict_feels_like(month, temp_min, temp_max, wind_speed, humidity, rain_mm):
    bundle = joblib.load("model.joblib")
    model = bundle["model"]
    features = bundle["features"]
    row = pd.DataFrame(
        [[month, temp_min, temp_max, wind_speed, humidity, rain_mm]],
        columns=features,
    )
    return float(model.predict(row)[0])


def main():
    print("=== [기능 1] 체감온도 예측 ===")
    month = int(input("월 (1~12): "))
    temp_min = float(input("최저기온 (°C): "))
    temp_max = float(input("최고기온 (°C): "))
    wind_speed = float(input("평균 풍속 (m/s): "))
    humidity = float(input("평균 상대습도 (%): "))
    rain_mm = float(input("일강수량 (mm): "))

    pred = predict_feels_like(month, temp_min, temp_max, wind_speed, humidity, rain_mm)
    print(f"-> 예상 체감온도: {pred:.2f} °C")


if __name__ == "__main__":
    main()