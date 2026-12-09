"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

JAB INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (JAB):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if start not in graph:
        return []

    order = []
    visited = {start}
    queue = deque([start])

    # A first-in, first-out queue processes closer saves before deeper ones.
    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                # Mark on enqueue so a shared neighbor enters the queue once.
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, BFS finishes one layer before moving to the next.
    return order


def dfs(graph, start):
    """Return the order from exploring one branch before backtracking."""
    if start not in graph:
        return []

    order = []
    visited = set()

    def visit(current):
        visited.add(current)
        order.append(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (JAB): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # Each node is an example save ID. Edges are two-way links between
    # related checkpoints or alternate save branches, not file operations.
    graph = {
        1060: [1032, 1048],
        1032: [1060, 1016],
        1048: [1060, 1090],
        1016: [1032, 1008],
        1008: [1016, 1090],
        1090: [1048, 1008, 1055],
        1055: [1090],
    }
    for save_id, neighbors in graph.items():
        print(f"{save_id}: {neighbors}")

    # ===============================
    # TODO (JAB): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    start = 1060
    original_bfs = bfs(graph, start)
    original_dfs = dfs(graph, start)
    print(f"BFS from {start}: {original_bfs}")
    print(f"DFS from {start}: {original_dfs}")

    # The new save is one link away, so BFS visits it before any two-link saves.
    graph[1100] = [start]
    graph[start].append(1100)
    print(f"BFS after linking save 1100: {bfs(graph, start)}")
    if original_bfs != [1060, 1032, 1048, 1016, 1090, 1008, 1055]:
        raise AssertionError("Unexpected original BFS order")
    if original_dfs != [1060, 1032, 1016, 1008, 1090, 1048, 1055]:
        raise AssertionError("Unexpected DFS order")
    if bfs(graph, start) != [1060, 1032, 1048, 1100, 1016, 1090, 1008, 1055]:
        raise AssertionError("Unexpected BFS order after adding save 1100")

    # ===============================
    # TODO (JAB): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    isolated = dict(graph)
    isolated[1200] = []
    cases = [
        ("Missing start: no saves visited", graph, 9999, []),
        ("Empty graph: no saves visited", {}, start, []),
        ("Single save: only the starting save is visited", {1200: []}, 1200, [1200]),
        ("Disconnected save: only the isolated start is visited", isolated, 1200, [1200]),
        ("Alternate start: only its connected saves are visited", isolated, 1055,
         [1055, 1090, 1048, 1008, 1060, 1016, 1032, 1100]),
        ("Repeated edges and a self-loop: each save is visited once",
         {1060: [1060, 1032, 1032], 1032: [1060]}, 1060, [1060, 1032]),
    ]
    for label, example, first, expected_bfs in cases:
        level_order = bfs(example, first)
        branch_order = dfs(example, first)
        if (level_order != expected_bfs or
                len(branch_order) != len(expected_bfs) or
                set(branch_order) != set(expected_bfs)):
            raise AssertionError(f"Unexpected traversal for: {label}")
        print(f"{label}. BFS: {level_order}; DFS: {branch_order}")



if __name__ == "__main__":
    main()
