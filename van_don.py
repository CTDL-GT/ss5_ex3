
def clean(text):
    """Làm sạch mã vận đơn bằng đệ quy."""
    if text == "":
        return ""

    char = text[0]

    if char.isspace() or char == "-":
        return clean(text[1:])

    return char.upper() + clean(text[1:])


def luhn_sum(digits, double=False):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double:
        digit *= 2
        if digit > 9:
            digit -= 9

    return digit + luhn_sum(digits[:-1], not double)


def is_valid_format(code):
    """Kiểm tra mã có đúng dạng JT và 10 chữ số hay không."""
    if len(code) != 12 or code[:2] != "JT":
        return False

    return _is_digits(code[2:])


def _is_digits(text):
    """Kiểm tra toàn bộ chuỗi có phải chữ số ASCII hay không."""
    if text == "":
        return True

    if not ("0" <= text[0] <= "9"):
        return False

    return _is_digits(text[1:])


def is_valid_code(code):
    """Kiểm tra định dạng và chữ số kiểm tra của mã vận đơn."""
    normalized = clean(code)

    if not is_valid_format(normalized):
        return False

    return luhn_sum(normalized[2:], False) % 10 == 0


def calculate_check_digit(first_nine):
    """Tính chữ số kiểm tra từ 9 chữ số đầu."""
    digits = clean(first_nine)

    if len(digits) != 9 or not _is_digits(digits):
        return None

    total = luhn_sum(digits, True)
    return str((10 - total % 10) % 10)


def invalid_codes(codes):
    """Lọc các mã vận đơn sai bằng đệ quy, giữ nguyên thứ tự."""
    if not codes:
        return []

    current_code = clean(codes[0])
    remaining_invalid = invalid_codes(codes[1:])

    if current_code == "":
        return remaining_invalid

    if not is_valid_code(current_code):
        return [current_code] + remaining_invalid

    return remaining_invalid


def make_parcels():
    """Tạo danh sách ba đơn hàng đã được nhận."""
    return [
        {
            "code": "JT8402193752",
            "recipient": "Nguyễn Văn An"
        },
        {
            "code": "JT1234567897",
            "recipient": "Trần Thị Bình"
        },
        {
            "code": "JT9876543217",
            "recipient": "Lê Văn Cường"
        }
    ]


def receive(parcels, code, recipient):
    """
    Nhận đơn vận chuyển.

    Trả về thông báo:
    - Lỗi: Mã vận đơn phải gồm JT và 10 chữ số
    - Mã vận đơn sai chữ số kiểm tra
    - Mã vận đơn đã tồn tại
    - Lỗi: Người nhận không được để trống
    - Nhận đơn thành công
    """
    normalized = clean(code)

    if not is_valid_format(normalized):
        return "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"

    if not is_valid_code(normalized):
        return "Mã vận đơn sai chữ số kiểm tra"

    if recipient.strip() == "":
        return "Lỗi: Người nhận không được để trống"

    if _contains_code(parcels, normalized):
        return "Mã vận đơn đã tồn tại"

    parcels.append({
        "code": normalized,
        "recipient": recipient.strip()
    })

    return "Nhận đơn thành công"


def _contains_code(parcels, code, index=0):
    """Kiểm tra mã đã tồn tại trong danh sách đơn hay chưa."""
    if index >= len(parcels):
        return False

    if parcels[index]["code"] == code:
        return True

    return _contains_code(parcels, code, index + 1)
