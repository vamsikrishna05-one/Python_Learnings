"""Find the fewest swaps needed to group all 1s together in a binary list."""


def minimum_moves_to_group_ones(nums):
    if any(number not in (0, 1) for number in nums):
        raise ValueError("nums must contain only 0 and 1")

    window_size = sum(nums)
    if window_size <= 1:
        return 0

    zeros = sum(number == 0 for number in nums[:window_size])
    minimum = zeros

    for right in range(window_size, len(nums)):
        if nums[right] == 0:
            zeros += 1
        if nums[right - window_size] == 0:
            zeros -= 1
        minimum = min(minimum, zeros)

    return minimum


if __name__ == "__main__":
    print(minimum_moves_to_group_ones([1, 0, 1, 0, 1]))
