coffee = 5        # 커피 개수
price = 300       # 한 잔 가격
balance = 0       # 현재 누적 금액

while True:
    if coffee == 0:
        print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
        break

    print(f"\n현재 잔액: {balance}원 | 남은 커피: {coffee}개")
    print("1. 돈 넣기")
    print("2. 커피 받기")
    print("3. 거스름돈 반환")
    print("0. 종료")
    choice = input("메뉴를 선택하세요: ")

    # ----------------------------
    # 프로그램 종료
    # ----------------------------
    if choice == "0":
        print("자판기 이용을 종료합니다.")
        break

    # ----------------------------
    # 돈 투입
    # ----------------------------
    elif choice == "1":
        money = int(input("돈을 넣어주세요: "))
        balance += money
        print(f"{money}원이 추가되었습니다. 현재 잔액: {balance}원")

    # ----------------------------
    # 커피 받기
    # ----------------------------
    elif choice == "2":
        if balance < price:
            print(f"금액이 부족합니다. {price - balance}원이 더 필요합니다.")
        else:
            print("커피를 제공합니다 ☕")
            coffee -= 1
            balance -= price
            print(f"남은 커피: {coffee}개, 잔액: {balance}원")

    # ----------------------------
    # 거스름돈 반환
    # ----------------------------
    elif choice == "3":
        if balance > 0:
            print(f"거스름돈 {balance}원을 반환합니다.")
            balance = 0
        else:
            print("반환할 금액이 없습니다.")

    # ----------------------------
    # 잘못된 입력 처리
    # ----------------------------
    else:
        print("잘못된 입력입니다. 다시 선택해주세요.")
