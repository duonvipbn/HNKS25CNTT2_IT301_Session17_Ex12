"""Công cụ đo số phép so sánh của ba thuật toán sắp xếp cho nhóm hạ tầng Lazada."""
import random

KINDS = ["xáo trộn", "gần xếp xong", "đã xếp", "xếp ngược"]
NAMES = {"selection": "Selection", "bubble": "Bubble", "insertion": "Insertion"}


def make_data(kind, n, seed=15):
    """List n giá thuộc loại kind, luôn giống nhau với cùng (kind, n, seed); loại sai thì ValueError."""
    if kind not in KINDS:
        raise ValueError(f"Loại dữ liệu không hợp lệ: {kind}")

    rng = random.Random(seed)
    base = rng.sample(range(max(1000, 10 * n)), n)

    if kind == "xáo trộn":
        return base

    ordered = base[:]
    for i in range(len(ordered)):
        min_index = i
        for j in range(i + 1, len(ordered)):
            if ordered[j] < ordered[min_index]:
                min_index = j
        ordered[i], ordered[min_index] = ordered[min_index], ordered[i]

    if kind == "đã xếp":
        return ordered
    if kind == "xếp ngược":
        return ordered[::-1]

    near = ordered[:]
    swap_rng = random.Random(seed + 1)
    for _ in range(5):
        if len(near) < 2:
            break
        k = swap_rng.randrange(len(near) - 1)
        near[k], near[k + 1] = near[k + 1], near[k]
    return near



def count(algorithm, data):
    """Số phép so sánh hai phần tử khi xếp một BẢN CHÉP của data; tên sai thì ValueError."""
    if algorithm not in NAMES:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")

    values = data[:]
    comparisons = 0

    if algorithm == "selection":
        for i in range(len(values)):
            min_index = i
            for j in range(i + 1, len(values)):
                comparisons += 1
                if values[j] < values[min_index]:
                    min_index = j
            values[i], values[min_index] = values[min_index], values[i]
        return comparisons

    if algorithm == "bubble":
        for i in range(len(values) - 1):
            changed = False
            for j in range(len(values) - i - 1):
                comparisons += 1
                if values[j] > values[j + 1]:
                    values[j], values[j + 1] = values[j + 1], values[j]
                    changed = True
            if not changed:
                break
        return comparisons

    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if values[j] <= key:
                break
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key
    return comparisons


def growth(algorithm, kind, n):
    """Dòng "4950 -> 19900 (×4.02)": số đếm với n và 2n; n < 2 thì "Không đủ dữ liệu"."""
    if algorithm not in NAMES:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")
    if n < 2:
        return "Không đủ dữ liệu"

    small = count(algorithm, make_data(kind, n))
    large = count(algorithm, make_data(kind, 2 * n))
    ratio = large / small if small != 0 else 0
    return f"{small} -> {large} (×{ratio:.2f})"


def recommend(n):
    """Mỗi loại dữ liệu một dòng: loại, ba số đếm, thuật toán nên dùng."""
    lines = []
    for kind in KINDS:
        data = make_data(kind, n)
        selection_count = count("selection", data)
        bubble_count = count("bubble", data)
        insertion_count = count("insertion", data)
        counts = [
            ("Selection", selection_count),
            ("Bubble", bubble_count),
            ("Insertion", insertion_count),
        ]
        minimum = min(value for _, value in counts)
        winners = [name for name, value in counts if value == minimum]
        if len(winners) == len(counts):
            recommendation = "như nhau"
        else:
            recommendation = " hoặc ".join(winners)
        lines.append(
            f"{kind}: {selection_count} / {bubble_count} / {insertion_count} -> {recommendation}"
        )
    return lines


if __name__ == "__main__":
    print("\n".join(recommend(100)))
    print("Insertion, gần xếp xong:", growth("insertion", "gần xếp xong", 100))
    print("Selection, đã xếp:", growth("selection", "đã xếp", 100))
    print("n = 1:", growth("bubble", "xáo trộn", 1))
    data = make_data("xáo trộn", 5)
    print(data, count("bubble", data), data)
    for bad in (("heap", data), ("insertion", None)):
        try:
            print(count(*bad) if bad[1] is not None else make_data("ngẫu nhiên", 5))
        except ValueError as error:
            print(error)
