"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """Bãi đỗ rows hàng x cols cột, mỗi ô là None (trống); mỗi hàng là một list riêng. rows, cols phải là số nguyên dương, nếu không báo ValueError("Kích thước bãi không hợp lệ")."""
    if type(rows) != int or type(cols) != int or rows <= 0 or cols <= 0:
        raise ValueError("Kích thước bãi không hợp lệ")

    lot = []
    for r in range(rows):
        row_list = []
        for c in range(cols):
            row_list.append(None)
        lot.append(row_list)
    return lot


def find(lot, code):
    """Bộ (hàng, cột) của xe có mã code; không có trả None."""
    for r in range(len(lot)):
        for c in range(len(lot[r])):
            if lot[r][c] == code:
                return r, c
    return None


def park(lot, code):
    """Đỗ xe vào ô trống đầu tiên theo thứ tự hàng 0 trái sang phải, rồi hàng 1...; trả (hàng, cột). Xe đã có trong bãi hoặc bãi đầy trả None."""
    if find(lot, code) is not None:
        return None

    for r in range(len(lot)):
        for c in range(len(lot[r])):
            if lot[r][c] is None:
                lot[r][c] = code
                return r, c
    return None


def leave(lot, code):
    """Xe rời bãi: ô của xe trở về None; trả True nếu có xe đó."""
    pos = find(lot, code)
    if pos is None:
        return False
    lot[pos[0]][pos[1]] = None
    return True


def slot_number(lot, row, col):
    """Số thứ tự ô (đếm từ 1) in trên vạch sơn: đánh số theo từng hàng, trái sang phải."""
    if len(lot) == 0 or row < 0 or row >= len(lot) or col < 0 or col >= len(lot[0]):
        raise IndexError("Ô ngoài bãi")
    cols = len(lot[0])
    return row * cols + col + 1


def occupancy(lot):
    """List số xe đang đỗ ở từng hàng."""
    result = []
    for r in range(len(lot)):
        count = 0
        for c in range(len(lot[r])):
            if lot[r][c] is not None:
                count = count + 1
        result.append(count)
    return result


if __name__ == "__main__":
    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
