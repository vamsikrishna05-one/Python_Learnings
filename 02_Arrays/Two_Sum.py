"""Find indices of two values whose sum equals the target."""


def two_sum(nums, target):
    seen = {}

    for index, number in enumerate(nums):
        needed = target - number
        if needed in seen:
            return [seen[needed], index]
        seen[number] = index

    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
