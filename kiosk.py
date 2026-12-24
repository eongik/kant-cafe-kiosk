# 카페 키오스크 만들기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 README.md에 있습니다.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []  # 주문 내역을 담을 리스트

print("=== 카페 키오스크 ===")

# TODO 1. for문으로 menus를 돌면서 메뉴판을 출력하세요.
for menu in menus:
    print(f"{menu["id"]}. {menu["name"]} - {menu["price"]}원")
print("0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))

    # TODO 2. choice가 0이면 반복문을 종료하세요.
    if choice == 0:
        break

    # TODO 3. for문과 if문으로 choice와 id가 같은 메뉴를 찾아 selected에 저장하세요.
    selected_id = None
    for menu in menus:
        if choice == menu["id"]:
            selected_id = menu["id"]
            selected_menu = menu["name"]
            selected_price = menu["price"]
            print(menus[selected_id-1]["name"])

    # TODO 4. 메뉴를 찾지 못했다면 "없는 메뉴입니다. 다시 선택해주세요."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요. (힌트: continue)
  
    if selected_id == None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue

    # TODO 5. 수량을 입력받으세요.
    #         1보다 작으면 "수량은 1개 이상이어야 합니다."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요.
    count_input = int(input("수량 입력 : "))
    if count_input < 1:
            print("수량은 1개 이상이어야 합니다.")
            continue

    # TODO 6. 메뉴 이름, 가격, 수량을 딕셔너리로 만들어 cart에 추가하세요.
    #         (힌트: cart.append({"name": ..., "price": ..., "count": ...}))

    else:
        cart.append({"name":selected_menu, "price":selected_price, "count":count_input})



# TODO 7. cart가 비어 있으면 "주문 내역이 없습니다."를 출력하세요.
#         비어 있지 않으면 for문으로 영수증을 출력하면서 합계를 계산하세요.
if cart == None:
    print("주문 내역이 없습니다.")
    
else:
    total= 0
    for list in cart:
        total += list["price"]*list["count"]
        print(f"{list["name"]}, {list["price"]*list["count"]}원, {list["count"]}개")
        



# TODO 8. 합계가 10,000원 이상이면 10% 할인한 뒤 결제 금액을 출력하세요.
    if total >= 10000:
        discount = total*0.9
        covered_int = int(discount)
        print(f"결제금액 : {covered_int}원")
    else:
        print(f"결제금액 : {total}원")