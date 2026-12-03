"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def find_customer(customers, code):
    """Tìm hộ theo mã không phân biệt hoa thường."""
    clean_code = code.strip().upper()
    for customer in customers:
        if customer[0].upper() == clean_code:
            return customer
    return None


def print_breakdown_rows(rows):
    """In từng bậc tiền điện theo đệ quy."""
    if not rows:
        return
    level, kwh, amount = rows[0]
    print(f"Bậc {level}: {kwh} kWh = {money(amount)}")
    print_breakdown_rows(rows[1:])


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    sub_choice = input("Chọn cách xem: ").strip()
    match sub_choice:
        case "1":
            if not customers:
                print("Chưa có hộ khách hàng nào.")
                return
            for customer in customers:
                used_kwh = usage(customer)
                amount = bill(used_kwh, TIERS)
                print(f"{customer[0]} | {customer[1]} | {used_kwh} kWh | {money(amount)}")
        case "2":
            raw_code = input("Mã khách hàng: ")
            clean_code = raw_code.strip().upper()
            customer = find_customer(customers, clean_code)
            if customer is None:
                print(f"Lỗi: Không có khách hàng {clean_code}")
                return
            used_kwh = usage(customer)
            if used_kwh == 0:
                print("Tháng này không dùng điện.")
                return
            rows = breakdown(used_kwh, TIERS)
            print_breakdown_rows(rows)
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                view_menu(customers)
            case "2":
                raw_code = input("Mã khách hàng: ")
                raw_reading = input("Chỉ số mới: ")
                try:
                    updated = update_reading(customers, raw_code, raw_reading)
                    used_kwh = usage(updated)
                    amount = bill(used_kwh, TIERS)
                    print(f"Đã ghi {updated[0]}: {used_kwh} kWh, {money(amount)}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                total_amount = total_bill(customers, TIERS)
                print(f"Tổng tiền điện cả tổ: {money(total_amount)}")
            case "4":
                highest_customer = top_user(customers)
                if highest_customer is None:
                    print("Chưa có hộ khách hàng nào.")
                else:
                    print(f"Dùng nhiều nhất: {highest_customer[0]} - {highest_customer[1]} ({usage(highest_customer)} kWh)")
            case "5":
                print("Đã chốt sổ ghi điện. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()