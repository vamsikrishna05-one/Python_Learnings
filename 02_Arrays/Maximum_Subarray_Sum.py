"""Return the largest sum of any non-empty contiguous subarray."""


def max_subarray_sum(nums):
    if not nums:
        raise ValueError("nums must contain at least one value")

    current = best = nums[0]
    for number in nums[1:]:
        current = max(number, current + number)
        best = max(best, current)

    return best


if __name__ == "__main__":
    print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
