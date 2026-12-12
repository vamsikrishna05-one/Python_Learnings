"""Answer multiple inclusive range-sum queries using prefix sums."""


def prefix_sums(nums):
    prefix = [0]
    for number in nums:
        prefix.append(prefix[-1] + number)
    return prefix


def ranged_sum(nums, queries):
    prefix = prefix_sums(nums)
    answers = []

    for start, end in queries:
        answers.append(prefix[end + 1] - prefix[start])

    return answers


if __name__ == "__main__":
    numbers = [2, 4, 1, 3, 5]
    queries = [[0, 2], [1, 4]]
    print(ranged_sum(numbers, queries))  # [7, 13]
