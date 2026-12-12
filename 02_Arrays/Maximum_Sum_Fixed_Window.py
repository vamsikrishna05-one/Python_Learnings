"""Find the largest sum among all contiguous windows of size k."""


def best_sum(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and the length of nums")

    window_sum = sum(nums[:k])
    best = window_sum

    for index in range(k, len(nums)):
        window_sum += nums[index] - nums[index - k]
        best = max(best, window_sum)

    return best


if __name__ == "__main__":
    print(best_sum([2, 1, 5, 1, 3, 2], 3))
