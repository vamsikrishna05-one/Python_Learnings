
def prefix_sums(num):
    n = 0
    nums = [0]

    while n < len(num):
        nums.append(nums[n] + num[n])
        n += 1

    return nums


def range_sum(nums, l, r):
    prefix = prefix_sums(nums)
    return prefix[r + 1] - prefix[l]


arr = [3, 1, 4, 2, 5]

print("Prefix sums:", prefix_sums(arr))
print("Range sum:", range_sum(arr, 1, 4))
