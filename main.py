
from van_don import (
    clean,
    is_valid_format,
    is_valid_code,
    calculate_check_digit,
    invalid_codes,
    make_parcels,
    receive
)


def non_empty_codes(codes):
    """Lọc các phần tử rỗng trong danh sách mã bằng đệ quy."""
    if not codes:
        return []

    current = clean(codes[0])
    remaining = non_empty_codes(codes[1:])

    if current == "":
        return remaining

    return [current] + remaining


def check_single_code():
    """Kiểm tra một mã hoặc tính chữ số kiểm tra."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        code = clean(input("Mã vận đơn: "))

        if not is_valid_format(code):
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        elif is_valid_code(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")

    elif choice == "2":
        first_nine = input("9 chữ số đầu: ").strip()

        if (
            len(first_nine) != 9
            or not first_nine.isascii()
            or not first_nine.isdigit()
        ):
            print("Lỗi: Phải nhập đúng 9 chữ số.")
            return

        check_digit = calculate_check_digit(first_nine)

        if check_digit is not None:
            print(f"Mã đầy đủ: JT{first_nine}{check_digit}")

    else:
        print("Lựa chọn không hợp lệ.")


def receive_order(parcels):
    """Nhập thông tin và tiếp nhận đơn hàng."""
    code = input("Mã vận đơn: ")
    recipient = input("Người nhận: ")

    print(receive(parcels, code, recipient))


def check_batch_codes():
    """Kiểm tra danh sách mã vận đơn của đối tác."""
    raw_codes = input("Nhập các mã vận đơn, cách nhau bởi dấu phẩy: ")
    codes = non_empty_codes(raw_codes.split(","))

    invalid = invalid_codes(codes)
    total = len(codes)
    valid_count = total - len(invalid)

    print(f"Hợp lệ {valid_count}/{total} mã.")

    if invalid:
        print("Mã sai: " + ", ".join(invalid))


def show_parcels(parcels):
    """Hiển thị danh sách đơn hàng đã nhận."""
    if not parcels:
        print("Chưa có đơn hàng nào.")
        return

    print("===== DANH SÁCH ĐƠN ĐÃ NHẬN =====")

    def display(index):
        if index >= len(parcels):
            return

        parcel = parcels[index]

        print(
            f"{index + 1}. Mã: {parcel['code']} | "
            f"Người nhận: {parcel['recipient']}"
        )

        display(index + 1)

    display(0)


def main():
    """Chương trình quản lý mã vận đơn J&T Express."""
    parcels = make_parcels()

    while True:
        print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
        print("1. Kiểm tra mã vận đơn")
        print("2. Nhận đơn")
        print("3. Kiểm tra lô mã của đối tác")
        print("4. Xem đơn đã nhận")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_single_code()
        elif choice == "2":
            receive_order(parcels)
        elif choice == "3":
            check_batch_codes()
        elif choice == "4":
            show_parcels(parcels)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
