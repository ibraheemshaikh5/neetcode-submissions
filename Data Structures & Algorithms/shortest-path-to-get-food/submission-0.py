import collections

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        
        queue = collections.deque()
        visited = set()
        # find the starting position
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '*':
                    queue.append((r, c, 0))
                    visited.add((r, c))
                    break
                
        directions = [[-1, 0], [0, -1], [1, 0], [0, 1]]

        while queue:
            curr_row, curr_col, steps = queue.popleft()

            # if you find the solution
            if grid[curr_row][curr_col] == '#':
                return steps
            else:
                # move in each direction
                for row_inc, col_inc in directions:
                    new_row = curr_row + row_inc
                    new_col = curr_col + col_inc

                    # check if in bounds / you can visit
                    if (0 <= new_row < rows) and (0 <= new_col < cols) and grid[new_row][new_col] != 'X':
                        if (new_row, new_col) not in visited:
                            visited.add((new_row, new_col))
                            queue.append((new_row, new_col, steps + 1))


        return -1
