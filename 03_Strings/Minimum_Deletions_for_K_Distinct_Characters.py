import heapq


def min_deletions_heap(s, k):
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    heap = list(freq.values())
    heapq.heapify(heap)

    deletions = 0

    while len(heap) > k:
        deletions += heapq.heappop(heap)

    return deletions


def min_deletions_frequency_array(s, k):
    freq = [0] * 26

    for ch in s:
        freq[ord(ch) - ord('a')] += 1

    frequencies = sorted(count for count in freq if count > 0)

    if len(frequencies) <= k:
        return 0

    extra = len(frequencies) - k
    return sum(frequencies[:extra])


if __name__ == "__main__":
    s = "yyyzz"
    k = 1

    print(min_deletions_heap(s, k))
    print(min_deletions_frequency_array(s, k))
