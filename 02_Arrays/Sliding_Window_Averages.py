"""Average the available trailing values, up to a maximum window size k."""


def averages(nums, k):
    if k <= 0:
        raise ValueError("k must be positive")

    result = []
    for index in range(len(nums)):
        start = max(0, index - k + 1)
        result.append(sum(nums[start:index + 1]) / (index - start + 1))
    return result


if __name__ == "__main__":
    print(averages([1, 10, 3, 5], 3))
