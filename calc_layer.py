def calculate_insulation(feels_like, hours_out, wind_exposure):
    # 기준 온도(22°C) 대비 추위 점수 + 외출 시간·바람 노출 보정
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


def main():
    print("=== [기능 2] 보온 지수 및 레이어 계산 ===")
    feels_like = float(input("예상 체감온도 (°C): "))
    hours_out = float(input("야외 활동 시간 (시간): "))
    wind_exposure = input("바람 노출 정도 (약함/보통/강함): ").strip()

    score, layers = calculate_insulation(feels_like, hours_out, wind_exposure)
    print(f"-> 필요 보온 지수: {score}점 / 권장 레이어: {layers}겹")


if __name__ == "__main__":
    main()