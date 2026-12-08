
from quay_thuoc import make_shelf, add_drug, search_drug, sell_drug


def show_shelf(shelf):
    for i, drug in enumerate(shelf.items(), start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")

    print(f"Đang lưu {shelf.size}/{shelf.capacity} ô, đã chép {shelf.copies} lần")


def main():
    shelf = make_shelf()

    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")

    while True:
        print("1. Xem quầy thuốc")
        print("2. Nhập thuốc")
        print("3. Tra cứu thuốc")
        print("4. Bán thuốc")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_shelf(shelf)

        elif choice == "2":
            code = input("Mã thuốc: ")
            name = input("Tên thuốc: ")
            quantity_text = input("Số hộp: ")

            try:
                quantity = int(quantity_text)
                result = add_drug(shelf, code, name, quantity)
                print(result[1])
            except ValueError:
                print("Số hộp phải là số nguyên dương.")

        elif choice == "3":
            code = input("Mã thuốc cần tra cứu: ")
            print(search_drug(shelf, code))

        elif choice == "4":
            code = input("Mã thuốc cần bán: ")
            quantity_text = input("Số hộp cần bán: ")

            try:
                quantity = int(quantity_text)
                result = sell_drug(shelf, code, quantity)
                print(result[1])
            except ValueError:
                print("Số hộp phải là số nguyên dương.")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
