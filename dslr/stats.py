import math

NAN = float("nan")


def clean(values: list[float]) -> list[float]:
    return [float(value) for value in values if not math.isnan(value)]


def count(values: list[float]) -> int:
    n = 0
    for _ in values:
        n += 1
    return n


def mean(values: list[float]) -> float:
    n = count(values)
    if n == 0:
        return NAN
    total = 0
    for value in values:
        total += value

    return total / count(values)


def std(values: list[float]) -> float:
    nb = count(values)
    if nb < 2:
        return NAN
    sq = 0.0
    me = mean(values)

    for value in values:
        sq += (value - me) ** 2

    return math.sqrt(sq / (nb - 1))


def minimum(values: list[float]) -> float:
    if count(values) == 0:
        return NAN
    mini = values[0]
    for value in values:
        if value < mini:
            mini = value

    return mini


def maximum(values: list[float]) -> float:
    if count(values) == 0:
        return NAN
    maxi = values[0]
    for value in values:
        if value > maxi:
            maxi = value

    return maxi


def percentile(values: list[float], p: float) -> float:
    n = count(values)
    if n == 0:
        return NAN

    s = sorted(values)
    pos = p * (n - 1)

    left_index = int(pos)
    fraction = pos - left_index

    right_index = left_index + 1
    if right_index >= n:
        right_index = n - 1

    left_value = s[left_index]
    right_value = s[right_index]

    return left_value + (right_value - left_value) * fraction


def describe(values: list[float]) -> dict[str, float]:
    v = clean(values)
    return {
        "Count": float(count(v)),
        "Mean": mean(v),
        "Std": std(v),
        "Min": minimum(v),
        "25%": percentile(v, 0.25),
        "50%": percentile(v, 0.50),
        "75%": percentile(v, 0.75),
        "Max": maximum(v),
    }


# if __name__ == "__main__":
#     print(std([2, 4, 4, 4, 5, 5, 7, 9]))
#     print(describe([2, 4, 4, 4, 5, 5, 7, 9]))
