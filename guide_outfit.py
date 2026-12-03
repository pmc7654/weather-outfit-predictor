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
    print("=== [기능 3] 옷차림 두께 구간 안내 ===")
    feels_like = float(input("예상 체감온도 (°C): "))

    level, items = get_outfit_guide(feels_like)
    print(f"-> 두께 등급: {level}")
    print(f"-> 추천 옷차림: {items}")


if __name__ == "__main__":
    main()