with open("input.txt", "r") as f:
    grid = [line.strip() for line in f if line.strip()]
    m = len(grid)
    n = len(grid[0])
    ans=0
    print(m,n)
    for i in range(m):
        for j in range(n):
            if grid[i][j]!='#':
                continue
            for k in range(1, min(n - i, m - j)):
                if (grid[i][j + k] == '#' and grid[i + k][j] == '#' and grid[i + k][j + k] == '#'):
                    ans += 1
    print(ans)