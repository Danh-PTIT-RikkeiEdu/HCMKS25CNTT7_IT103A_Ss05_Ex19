"""Nghiên cứu so sánh lưu bảng 2D bằng list lồng nhau và list phẳng."""
import sys
import timeit
from bai_xe import make_lot


def main():
    rows = 200
    cols = 50

    lot_nested = make_lot(rows, cols)
    lot_flat = [None] * (rows * cols)

    mem_nested = sys.getsizeof(lot_nested)
    for i in range(len(lot_nested)):
        mem_nested = mem_nested + sys.getsizeof(lot_nested[i])

    mem_flat = sys.getsizeof(lot_flat)

    def read_nested():
        return lot_nested[100][25]

    def read_flat():
        return lot_flat[100 * cols + 25]

    t_nested = timeit.timeit(read_nested, number=1000000)
    t_flat = timeit.timeit(read_flat, number=1000000)

    print("List lồng nhau - Bộ nhớ (byte):", mem_nested, "| 1 triệu lần đọc (giây):", round(t_nested, 4))
    print("List phẳng     - Bộ nhớ (byte):", mem_flat, "| 1 triệu lần đọc (giây):", round(t_flat, 4))


if __name__ == "__main__":
    main()
