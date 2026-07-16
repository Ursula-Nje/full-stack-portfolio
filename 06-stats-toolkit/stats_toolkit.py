"""
Stats Toolkit
Core descriptive statistics and simple linear regression, implemented
from first principles (no numpy/scipy).
"""

from collections import Counter


def mean(data):
    return sum(data) / len(data)


def median(data):
    s = sorted(data)
    n = len(s)
    mid = n // 2
    if n % 2 == 0:
        return (s[mid - 1] + s[mid]) / 2
    return s[mid]


def mode(data):
    counts = Counter(data)
    max_count = max(counts.values())
    modes = [k for k, v in counts.items() if v == max_count]
    return modes


def variance(data, sample=True):
    m = mean(data)
    n = len(data)
    denom = (n - 1) if sample and n > 1 else n
    return sum((x - m) ** 2 for x in data) / denom


def std_dev(data, sample=True):
    return variance(data, sample) ** 0.5


def linear_regression(x, y):
    """Least-squares fit: returns (slope, intercept, r_squared)."""
    n = len(x)
    mx, my = mean(x), mean(y)
    num = sum((x[i] - mx) * (y[i] - my) for i in range(n))
    den = sum((x[i] - mx) ** 2 for i in range(n))
    slope = num / den
    intercept = my - slope * mx

    predicted = [slope * xi + intercept for xi in x]
    ss_res = sum((y[i] - predicted[i]) ** 2 for i in range(n))
    ss_tot = sum((yi - my) ** 2 for yi in y)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 1

    return slope, intercept, r_squared


if __name__ == "__main__":
    sample_data = [12, 15, 12, 18, 20, 15, 22, 15]
    print("Data:", sample_data)
    print("Mean:", mean(sample_data))
    print("Median:", median(sample_data))
    print("Mode:", mode(sample_data))
    print("Sample variance:", round(variance(sample_data), 3))
    print("Sample std dev:", round(std_dev(sample_data), 3))

    print()
    x = [1, 2, 3, 4, 5]
    y = [2.1, 4.0, 5.9, 8.2, 9.8]
    slope, intercept, r2 = linear_regression(x, y)
    print(f"Linear regression: y = {slope:.3f}x + {intercept:.3f}, R^2 = {r2:.4f}")
