class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # bfs
        rows = len(grid)
        cols = len(grid[0])

        queue = collections.deque() # (row, col, minutes)
        visited = set()

        fresh_count = 0
        # add all rotten to the queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                    # add to visited to avoid double checking
                    visited.add((r, c))  
                elif grid[r][c] == 1:
                    fresh_count += 1

        directions = [[-1,0], [0, 1], [0, -1], [1, 0]]
        
        # while rotten fruits in the queue
        minutes = 0
        while queue:
            row_curr, col_curr, mins = queue.popleft() 

            for row_inc, col_inc in directions:
                new_row = row_curr + row_inc
                new_col = col_curr + col_inc

                # oob or visited 
                if new_row < 0 or new_col < 0 or new_row >= rows or new_col >= cols or (new_row, new_col) in visited:
                    continue
                else:       # in bounds + not visted
                    if grid[new_row][new_col] == 1:
                        grid[new_row][new_col] = 2 # rot fruit
                        fresh_count -= 1
                        minutes = mins + 1
                        queue.append((new_row, new_col, mins + 1))
                    else:
                        visited.add((new_row, new_col))

        if fresh_count > 0:
            return -1
        else:
            return minutes