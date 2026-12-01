
import time


def loyal_customers(buyers, min_orders):
    normalized = [b.strip().upper() for b in buyers]
    result = []

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    normalized = sorted(b.strip().upper() for b in buyers)
    result = []

    i = 0
    n = len(normalized)

    while i < n:
        j = i + 1

        while j < n and normalized[j] == normalized[i]:
            j += 1

        if j - i >= min_orders:
            result.append(normalized[i])

        i = j

    return result


if __name__ == "__main__":
    test_cases = [
        {
            "name": "Khách có đúng 2 đơn",
            "buyers": ["KH01", "KH01"],
            "min_orders": 2,
            "expected": ["KH01"]
        },
        {
            "name": "Khác chữ hoa và chữ thường",
            "buyers": ["KH03", "kh03 "],
            "min_orders": 2,
            "expected": ["KH03"]
        },
        {
            "name": "Kiểm tra thứ tự tăng dần",
            "buyers": ["KH09", "KH02", "KH09", "KH02"],
            "min_orders": 2,
            "expected": ["KH02", "KH09"]
        },
        {
            "name": "Thừa khoảng trắng",
            "buyers": [" kh01", "KH01"],
            "min_orders": 2,
            "expected": ["KH01"]
        },
        {
            "name": "Dữ liệu nghiệp vụ thực tế",
            "buyers": ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"],
            "min_orders": 2,
            "expected": ["KH01", "KH03"]
        },
        {
            "name": "Không có khách đủ ngưỡng",
            "buyers": ["KH01", "KH02", "KH03"],
            "min_orders": 2,
            "expected": []
        },
        {
            "name": "Danh sách rỗng",
            "buyers": [],
            "min_orders": 2,
            "expected": []
        }
    ]

    print("KIỂM TRA CÁC BỘ DỮ LIỆU")

    for case in test_cases:
        buyers = case["buyers"]
        min_orders = case["min_orders"]
        expected = case["expected"]

        result_old = loyal_customers(buyers, min_orders)
        result_fast = loyal_customers_fast(buyers, min_orders)

        print("\n", case["name"])
        print("Dữ liệu:", buyers)
        print("Kết quả đúng:", expected)
        print("Hàm count():", result_old)
        print("Hàm fast:", result_fast)
        print("Sau khi sửa:", result_old == expected and result_fast == expected)

    print("\nKIỂM TRA KHÔNG THAY ĐỔI LIST GỐC")

    original = ["KH03", "kh03 ", "KH01"]
    backup = original.copy()

    loyal_customers(original, 2)
    loyal_customers_fast(original, 2)

    print("List ban đầu:", backup)
    print("List sau khi chạy:", original)
    print("Không bị thay đổi:", original == backup)

    print("\nĐO THỜI GIAN VỚI 50.000 ĐƠN")

    large_buyers = []

    for i in range(25000):
        customer = f"KH{i:05d}"
        large_buyers.append(customer)
        large_buyers.append(customer)

    start = time.perf_counter()
    result_fast = loyal_customers_fast(large_buyers, 2)
    fast_time = time.perf_counter() - start

    print("Số đơn:", len(large_buyers))
    print("Số khách thân thiết:", len(result_fast))
    print("Thời gian hàm fast:", round(fast_time, 4), "giây")

    start = time.perf_counter()
    result_count = loyal_customers(large_buyers, 2)
    count_time = time.perf_counter() - start

    print("Thời gian hàm count:", round(count_time, 4), "giây")
    print("Hai kết quả giống nhau:", result_fast == result_count)
