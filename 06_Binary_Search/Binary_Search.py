"""Find a target's index in a sorted list, or return -1 when absent."""


def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        middle = (left + right) // 2
        if target < nums[middle]:
            right = middle - 1
        elif target > nums[middle]:
            left = middle + 1
        else:
            return middle

    return -1


if __name__ == "__main__":
    print(binary_search([1, 2, 3, 4, 5, 6], 3))
