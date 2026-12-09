# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Implementation and results

I continued the emulator save-state example by representing seven sample save IDs in an undirected adjacency list. Each edge linked related checkpoints or alternate saves. The program printed the graph, traversed it from 1060, and then added save 1100 as a direct neighbor. The example used save metadata only.

| Traversal | Visit order |
| --- | --- |
| BFS from 1060 | 1060, 1032, 1048, 1016, 1090, 1008, 1055 |
| DFS from 1060 | 1060, 1032, 1016, 1008, 1090, 1048, 1055 |
| BFS after linking 1100 | 1060, 1032, 1048, 1100, 1016, 1090, 1008, 1055 |

BFS used a first-in, first-out queue to visit one layer at a time. It visited the new one-link save before the two-link saves. DFS followed one branch recursively before backtracking. The adjacency lists determined the order among neighbors.

## Edge cases and performance

I checked an empty graph, a missing start, a single save, an isolated save, a different starting point, and a graph with a self-loop and repeated edges. Both searches returned an empty list when the start was absent and visited only the saves reachable from a valid start.

With an adjacency list, both searches took O(V + E) time and O(V) extra space in the worst case. BFS could store a wide layer in its queue; the recursive DFS stack could grow with branch depth. BFS visited saves in order of fewest links in this unweighted graph. DFS did not guarantee that order. The functions returned visit order, not a reconstructed path.

## Reflection

I used a graph to build on the save-state examples from my earlier discussions. Those examples looked up or sorted individual saves. Here, I used an adjacency list to show how the saves were connected. Each save ID was a node, and each edge represented a link between related checkpoints. The graph used sample IDs and did not open or change any save files.

The part I had to account for was that two links could lead back to the same save. In breadth-first search, I marked a save as visited when I put it in the queue so it would not be queued twice. In depth-first search, I marked it before following its neighbors. I checked both approaches with a self-loop and repeated links to make sure each reachable save appeared only once.

I would use BFS if a player wanted the closest related checkpoint by number of links. From 1060, BFS reached 1090 through 1048 in two links, while DFS reached it first through a longer branch. I would use DFS to explore an alternate branch further before backing up.
