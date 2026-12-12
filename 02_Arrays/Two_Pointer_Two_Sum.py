"""Find two indices whose values add up to target in a sorted list."""


def two_pointer(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [left, right]
        elif total < target:
            left += 1
        else:
            right -= 1

    return -1


if __name__ == "__main__":
    print(two_pointer([1, 2, 4, 6, 8], 10))  # [1, 4]
    print(two_pointer([1, 3, 5, 7], 20))     # -1
