# Search methods

import search

ab = search.GPSProblem('A', 'B'
                       , search.romania)

bfs = search.breadth_first_graph_search(ab)
dfs = search.depth_first_graph_search(ab)
bab = search.branch_and_bound_graph_search(ab)
sbab = search.subestimation_branch_and_bound_graph_search(ab)

print(f"BFS:\nPath: {bfs[0].path()}\nNodes: {bfs[1]}\nCost: {bfs[0].path_cost}\n")
print(f"DFS:\nPath: {dfs[0].path()}\nNodes: {dfs[1]}\nCost: {dfs[0].path_cost}\n")
print(f"Branch And Bound:\nPath: {bab[0].path()}\nNodes: {bab[1]}\nCost: {bab[0].path_cost}\n")
print(f"Subestimation Branch And Bound:\nPath: {sbab[0].path()}\nNodes: {sbab[1]}\nCost: {sbab[0].path_cost}\n")

# Result:
# [<Node B>, <Node P>, <Node R>, <Node S>, <Node A>] : 101 + 97 + 80 + 140 = 418
# [<Node B>, <Node F>, <Node S>, <Node A>] : 211 + 99 + 140 = 450
