"""Count recent timestamps in the inclusive 3000-unit window."""

from collections import deque


def count_recent(times):
    queue = deque()
    counts = []

    for timestamp in times:
        queue.append(timestamp)
        while queue and timestamp - queue[0] > 3000:
            queue.popleft()
        counts.append(len(queue))

    return counts


if __name__ == "__main__":
    print(count_recent([1, 100, 3001, 3002]))
