# Back Tracking

Backtracking explores candidate solutions incrementally and removes the latest choice when it cannot lead to a valid result.

| Problem | Core logic |
|---|---|
| Generate Parentheses | Add `(` while openings remain; add `)` only when it does not exceed openings. Record a string only when both counts reach `n`. |
| Restore IP Addresses | Partition the string at three positions. Every segment must be 1-3 digits, have no leading zero, and be at most 255. |
| SudokuSolver | Try digits 1-9 in the next empty cell. A digit is valid only if it is absent from its row, column, and 3x3 box. |
| BinaryTrees | For `n` nodes, an even node count is impossible. Recurse through every possible left subtree size and pair it with the remaining right-subtree size. |
| Combination Sum II | Sort the candidates and recurse by index. Skip equal values at the same decision level so duplicate combinations are not generated. |
| Distinct Subsets | For each element, explore include and exclude branches. A set or duplicate skip can be used to avoid repeated subsets. |
| ExpressionAddOperators | Split the number into operands and try `+`, `-`, and `*` while tracking the previous term to preserve multiplication precedence. |
| M-Coloring Problem | Assign a color to each vertex, checking all adjacent vertices. Backtrack when no available color is valid. |
| Matchsticks to Square | First require four equal sides. Try each stick in each side's bucket and backtrack when the bucket limit is exceeded. |
| MinStepByKnightBFS | Use BFS from the knight's current position because each board move costs one step. The first target reached is the minimum distance. |
| MinStepsbyKnightBFS | Search all eight knight moves level by level with a visited board, stopping at the target with the shortest path. |
| Mobile Number | Map each digit to letters, then append one letter from the next digit to every partial combination. |
| N-Queens II | Place one queen per column and track blocked rows and diagonals. Count successful complete boards rather than storing them. |
| N-Queen | Place one queen per column and reject positions attacked in the same row or diagonals. Store every valid completed board. |
| NqueensS2 | Use row and diagonal arrays to make each queen placement O(1) to validate, then count all complete arrangements. |
| Number of Islands | Start DFS/BFS at every unvisited `1`. Mark the full connected component before counting the next island. |
| Palindrome Partitioning | Generate every cut in the string and recurse only when the current substring is a palindrome. |
| Partition to K Equal Sum Subsets | Reject invalid totals, sort descending, and fill buckets to the target sum using one reusable state per element. |
| PathWithMaxGold | Start DFS from every gold cell, explore four directions, and update the maximum amount collected across all paths. |
| Permutation II | Swap choices in the current position and recurse. Skip duplicate values at a decision level to generate unique permutations. |
| Permutations | Fix each element at the current index and recurse on the remaining positions, swapping choices back after each branch. |
| Rat in Maze | Move in the fixed valid direction order and only enter open, unvisited cells. Add a path when the destination is reached. |
| Swapping List | Generate permutations by swapping characters for each position and recurse on the remaining suffix. |
| Unique Paths III | Count remaining walkable cells and DFS to the destination. Add one only when all non-obstacle cells were visited. |
| Word Break | At each string position, try every dictionary word that matches next. Record a path only when the entire string is consumed. |
| Word Search II | Build all words in a trie, then DFS from each board cell. Pruning against trie prefixes avoids searching irrelevant strings. |
| Word Search | Start DFS at matching cells and explore four directions. Mark the current cell visited and undo it before the next branch. |
| Combination Sum | Reuse the same index for unlimited choices. Add a candidate, recurse with the remaining target, and stop on a non-positive target. |
| Last Stone Weight | Represent the stones as a heap and repeatedly remove the two largest. Push back their difference until at most one remains. |
| Subset | Recurse at each index and branch between including and excluding the current element. |
