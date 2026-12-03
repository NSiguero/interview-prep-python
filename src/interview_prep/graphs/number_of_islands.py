"""Number of Islands (DFS). Similar to LeetCode #200.

A grid of "1" (land) and "0" (water). An island is a group of land cells connected
horizontally or vertically. Count the islands. The input grid is not modified
and is assumed to be rectangular (every row the same length).

Idea: scan every cell; when an unvisited land cell is found, count one island and
run a DFS that marks every connected land cell as visited. The DFS uses an explicit
stack so a big grid cannot hit Python's recursion limit.

Time O(rows * cols), space O(rows * cols).
"""


def count_islands(grid: list[list[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def sink(start_r: int, start_c: int) -> None:
        visited[start_r][start_c] = True
        stack = [(start_r, start_c)]
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                # Check bounds and mark before pushing, so each cell enters the stack once.
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == "1"
                    and not visited[nr][nc]
                ):
                    visited[nr][nc] = True
                    stack.append((nr, nc))

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and not visited[r][c]:
                islands += 1
                sink(r, c)
    return islands
