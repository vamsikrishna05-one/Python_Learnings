from typing import List
from collections import deque


class Solution:
    def minCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        inf = 10**30
        dp_prev = [inf] * (n + 1)
        dp_prev[0] = 0

        for groups in range(1, n + 1):
            dp_cur = [inf] * (n + 1)
            hull = deque()

            for r in range(groups - 1, n):
                if dp_prev[r] != inf:
                    m = -prefix_cost[r]
                    b = dp_prev[r]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = prefix_nums[r + 1] + k * groups

                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m2 * x + b2 <= m1 * x + b1:
                        hull.popleft()
                    else:
                        break

                m, b = hull[0]
                dp_cur[r + 1] = x * prefix_cost[r + 1] + m * x + b

            dp_prev = dp_cur

        return dp_prev[n]
