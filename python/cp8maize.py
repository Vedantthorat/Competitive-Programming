maze = [ 
    [1, 0, 0, 0], 
    [1, 1, 0, 1], 
    [0, 1, 0, 0], 
    [1, 1, 1, 1] 
] 

# Solution matrix
sol = [[0]*4 for _ in range(4)] 

def solve(x, y):
    # If reached bottom-right corner and it's open
    if x == 3 and y == 3 and maze[x][y] == 1:
        sol[x][y] = 1
        return True

    # Check if current cell is valid
    if 0 <= x < 4 and 0 <= y < 4 and maze[x][y] == 1:
        sol[x][y] = 1  # Mark cell as part of the path

        # Move right
        if solve(x, y + 1):
            return True
        # Move down
        if solve(x + 1, y):
            return True

        # Backtrack
        sol[x][y] = 0
        return False

    return False

# Solve maze starting from top-left
if solve(0, 0):
    print("Path found:")
    for row in sol:
        print(row)
else:
    print("No path exists")
