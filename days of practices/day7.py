#Find the Town Judge

def findJudge(n, trust):
    trusted = [0] * (n + 1)
    trusts = [0] * (n + 1)

    for a, b in trust:
        trusts[a] += 1
        trusted[b] += 1

    for i in range(1, n + 1):
        if trusted[i] == n - 1 and trusts[i] == 0:
            return i

    return -1
n = 3
trust = [[1, 3], [2, 3]]
print("Judge:", findJudge(n, trust))

#Ransome Note

def canConstruct(ransomNote, magazine):
    for ch in ransomNote:
        if ch not in magazine:
            return False
        magazine = magazine.replace(ch, "", 1)
    return True
ransomNote = "aa"
magazine = "aab"

print("Ransom Note:", ransomNote)
print("Magazine:", magazine)
print("Can Construct:", canConstruct(ransomNote, magazine))

#Number of Islands

def numIslands(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
            return

        grid[r][c] = "0"   # Mark as visited

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)

    return count
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]

print("Number of Islands:", numIslands(grid))