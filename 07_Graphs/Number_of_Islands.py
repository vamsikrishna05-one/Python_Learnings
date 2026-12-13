from collections import deque


def num_islands(grid):
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                grid[r][c] = "0"
                queue = deque([(r, c)])

                while queue:
                    x, y = queue.popleft()

                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx = x + dx
                        ny = y + dy

                        if (
                            0 <= nx < rows
                            and 0 <= ny < cols
                            and grid[nx][ny] == "1"
                        ):
                            grid[nx][ny] = "0"
                            queue.append((nx, ny))

    return count


if __name__ == "__main__":
    sample_grid = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
        ["0", "0", "0", "0"],
    ]

    print(num_islands(sample_grid))  # Expected output: 2
