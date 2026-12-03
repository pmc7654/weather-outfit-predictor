import joblib
import pandas as pd


def load_model(path="model.joblib"):
    return joblib.load(path)


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("잘못입력했습니다. 정수로 다시 입력해 주세요.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("잘못입력했습니다. 숫자로 다시 입력해 주세요.")


def predict_feels_like(bundle, month, temp_min, temp_max, wind_speed, humidity, rain_mm):
    model = bundle["model"]
    features = bundle["features"]
    row = pd.DataFrame(
        [[month, temp_min, temp_max, wind_speed, humidity, rain_mm]],
        columns=features,
    )
    return float(model.predict(row)[0])


def calculate_insulation(feels_like, hours_out, wind_exposure):
    base_score = max(0.0, (22.0 - feels_like) * 3.0)
    time_bonus = max(0.0, (hours_out - 1.0) * 2.5)
    wind_factor = {"약함": 1.0, "보통": 1.15, "강함": 1.3}.get(wind_exposure, 1.15)
    score = round((base_score + time_bonus) * wind_factor, 1)

    if score < 20:
        layers = 1
    elif score < 45:
        layers = 2
    elif score < 75:
        layers = 3
    else:
        layers = 4
    return score, layers


def get_outfit_guide(feels_like):
    if feels_like >= 23:
        return "1단계 (얇음)", "반팔, 얇은 셔츠, 린넨 팬츠"
    elif feels_like >= 17:
        return "2단계 (가벼운 간절기)", "긴팔 티, 얇은 가디건, 후드집업, 면바지"
    elif feels_like >= 10:
        return "3단계 (보통 두께)", "니트, 맨투맨, 자켓, 트렌치코트"
    elif feels_like >= 4:
        return "4단계 (두꺼움)", "울 코트, 경량 패딩, 기모 상의"
    else:
        return "5단계 (한파·방풍)", "두꺼운 패딩, 목도리, 히트텍 레이어드"


def main():
    bundle = load_model("model.joblib")
    print("=== 체감온도 예측 및 옷차림 두께 안내 프로그램 ===")

    while True:
        print("\n1. 체감온도 예측")
        print("2. 보온 지수 및 레이어 수 계산")
        print("3. 옷차림 두께 구간 안내")
        print("0. 종료")
        menu = input("메뉴 선택: ").strip()

        if menu == "1":
            month = read_int("월 (1~12): ")
            temp_min = read_float("최저기온 (°C): ")
            temp_max = read_float("최고기온 (°C): ")
            wind_speed = read_float("평균 풍속 (m/s): ")
            humidity = read_float("평균 상대습도 (%): ")
            rain_mm = read_float("일강수량 (mm): ")
            pred = predict_feels_like(
                bundle, month, temp_min, temp_max, wind_speed, humidity, rain_mm
            )
            print(f"-> 예상 체감온도: {pred:.2f} °C")

        elif menu == "2":
            feels_like = read_float("예상 체감온도 (°C): ")
            hours_out = read_float("야외 활동 시간 (시간): ")
            wind_exposure = input("바람 노출 정도 (약함/보통/강함): ").strip()
            score, layers = calculate_insulation(feels_like, hours_out, wind_exposure)
            print(f"-> 필요 보온 지수: {score}점 / 권장 레이어: {layers}겹")

        elif menu == "3":
            feels_like = read_float("예상 체감온도 (°C): ")
            level, items = get_outfit_guide(feels_like)
            print(f"-> 두께 등급: {level}")
            print(f"-> 추천 옷차림: {items}")

        elif menu == "0":
            print("종료합니다.")
            break
        else:
            print("0~3 중에서 선택해 주세요.")


if __name__ == "__main__":
    main()