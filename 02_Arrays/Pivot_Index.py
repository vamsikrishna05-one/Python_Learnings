# Problem: Find the pivot index of an array.
# A pivot index has equal sums on its left and right.
# Time: O(n) | Space: O(1)

def pivot_index(nums):
    total = sum(nums)
    left_sum = 0

    for i in range(len(nums)):
        right_sum = total - left_sum - nums[i]

        if left_sum == right_sum:
            return i

        left_sum += nums[i]

    return -1


print(pivot_index([1, 7, 3, 6, 5, 6]))  # 3
print(pivot_index([1, 2, 3]))          # -1
print(pivot_index([2, 1, -1]))         # 0
