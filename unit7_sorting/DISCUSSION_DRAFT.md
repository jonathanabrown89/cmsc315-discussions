# Unit 7 Discussion: Sorting Emulator Save States

GitHub repository: [cmsc315-discussions — Unit 7](https://github.com/jonathanabrown89/cmsc315-discussions/tree/unit7-sorting-draft/unit7_sorting)

For this discussion, I continued my emulator save-state example by comparing bubble sort and merge sort. Last week's dictionary let me look up a known save ID. This week, I organized saves for browsing. I tested an unsorted list of seven IDs and a second list of playtime values. Both algorithms produced the same sorted results without changing the original lists. I also sorted save records by playtime and checked that saves with matching playtimes kept their original order.

Bubble sort makes repeated passes through neighboring values, so its average and worst-case work grows as O(n²). Merge sort divides the list into halves and merges the sorted results, giving it O(n log n) runtime. When I increased the shuffled dataset from 100 to 200 values, bubble sort's comparisons increased from 4,940 to 19,834. Merge sort's increased from 540 to 1,286. I counted comparisons rather than measuring execution time.

Merge sort would fit a larger emulator save archive because its sorting work grows more slowly as more saves are added. Its stability also fits the streaming example, where equally rated titles should retain their earlier relative order. Separate chunks could be sorted independently and merged afterward, although transferring data and combining the results would still add work. My program ran sequentially.

## Reflection

The main thing I took away from this unit was that producing the same sorted result does not mean two algorithms do the same amount of work. Bubble sort repeatedly checks neighboring values, while merge sort divides the list and combines smaller sorted lists. Counting comparisons helped me connect those steps to their growth rates.

The part I had to think through was the merge step. Each half needed its own position, and any values left after one half was exhausted still needed to be copied. I checked the results against Python's sorted() and tested empty, single-item, sorted, reverse-sorted, and duplicate inputs. I also checked that equal-playtime saves kept their original order.

For a larger save archive, I would choose merge sort because its O(n log n) runtime scales better than bubble sort's O(n²) average and worst cases. Bubble sort was simpler to follow, and its early exit reduced the work on already sorted input. My bubble sort copied its input, so both implementations used O(n) additional space overall.

