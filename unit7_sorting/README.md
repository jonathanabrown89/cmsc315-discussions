# Unit 7 Discussion: Sorting Algorithms

Author: JAB

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

## Implementation and results

I continued the emulator save-state example from Units 5 and 6. The Unit 6 dictionary supported looking up a known save ID. In this unit, I sorted a separate list to model how a player could browse an ordered save collection. The demonstration used metadata only and did not create or load emulator save files.

I completed the three sorting functions and kept the original one-argument calls working. I added optional sorting keys for save records and an optional counter for element comparisons. Both sorting functions returned new lists and left the original order unchanged.

Bubble sort copied its input, compared adjacent values, and swapped only when the left value was greater. Its inner range became shorter after each pass because the largest remaining value had moved into place. A pass without swaps ended the algorithm early.

Merge sort handled empty and single-element lists before splitting larger lists into halves. It recursively sorted each half and passed them to the merge helper. The helper tracked separate positions, selected the left item when sorting keys were equal, and appended any values remaining after one half was exhausted.

### Required datasets

I ran both algorithms on each original dataset and checked both results against Python's `sorted()`. The built-in sort served only as a verification reference; it did not implement either custom sorting algorithm.

| Dataset | Original values | Sorted result from both algorithms |
| --- | --- | --- |
| Save IDs, using the Unit 5 arrival order | `[1050, 1025, 1075, 1001, 1035, 1060, 1090]` | `[1001, 1025, 1035, 1050, 1060, 1075, 1090]` |
| Partially sorted playtime values, in minutes | `[10, 20, 20, 30, 45, 60, 25]` | `[10, 20, 20, 25, 30, 45, 60]` |

### Save-menu ordering and stability

I sorted identifiable save records by recorded playtime. Both algorithms returned IDs `[1001, 1015, 1060, 1032, 1084]`. IDs 1060 and 1032 each had 90 minutes of playtime and remained in that order. I placed ID 1060 before ID 1032 in the input so checking their order also distinguished a stable playtime sort from an unintended ID tie-breaker. I compared only the selected sorting key.

This illustrated the same requirement as keeping equally rated streaming titles in their earlier order. Independent chunks could also be sorted separately and merged, with additional communication and merge costs in a distributed implementation. This program ran sequentially.

## Performance and memory

I counted only comparisons between two sorting keys. The counter excluded loop conditions, list copying, key extraction, dataset generation, output, and verification. I used a single `Random(315)` generator to shuffle the 100-item dataset and then the 200-item dataset, and gave both algorithms the same input for each comparison. I did not measure elapsed timings. The optional `stats` dictionary accumulated comparisons across calls; I started with `{"comparisons": 0}` for each new measurement and shared that counter across recursive calls.

These counts came from running the completed program:

| Dataset | Elements | Bubble sort comparisons | Merge sort comparisons |
| --- | ---: | ---: | ---: |
| Unsorted save IDs | 7 | 18 | 13 |
| Partially sorted playtimes | 7 | 18 | 10 |
| Shuffled values | 100 | 4,940 | 540 |
| Shuffled values | 200 | 19,834 | 1,286 |
| Already sorted values | 200 | 199 | 732 |

Doubling the shuffled input size increased bubble sort's comparisons by about four times in these runs. The merge sort count grew by about 2.38 times. These were measured comparison counts for the chosen inputs, not exact runtime predictions from Big O.

| Algorithm | Already sorted input | Average and worst case | Additional space in this implementation |
| --- | --- | --- | --- |
| Bubble sort with early exit | O(n) | O(n²) | O(n), including the required input copy |
| Standard recursive merge sort | O(n log n) | O(n log n) | O(n) peak additional space, with an O(log n) recursion stack included in that bound |

These bounds assumed constant-time comparison and key extraction, as with the numeric IDs and playtimes in the example. Bubble sort's swapping step needed O(1) working space, but the complete function still needed O(n) space for its copy. Merge sort needed temporary lists while splitting and merging.

Bubble sort's early exit helped on already sorted input. I did not treat every nearly sorted list as a linear-time case, since a displaced value could still require many passes. For a large or unpredictably ordered save archive, I favored merge sort's O(n log n) growth while accounting for the temporary storage.

## Edge cases and verification

I demonstrated empty, single-element, already sorted, reverse-sorted, and duplicate-value lists. Each case explained the expected behavior, verified both algorithms against `sorted()`, and checked that the input remained unchanged. I checked identifiable equal-playtime records separately because duplicated numbers alone could not show whether equal records had changed relative order.

The checks used explicit failures for unexpected results rather than relying on removable `assert` statements. The sorting functions expected values, or selected keys, with a consistent ordering. Their list copies were shallow; the algorithms reordered references without modifying the records themselves.

## Run

I ran the program with Python 3.12.16 and no third-party packages. From the repository root, I used:

```text
python unit7_sorting/unit7_discussion.py
```

From the Unit 7 folder, I used `python unit7_discussion.py`.

I retained the six original TODO sections, their requirement text, existing comments, and the printed TODO prompts. I used JAB for the author and instruction labels and added explanatory comments.

## Discussion draft

I prepared the initial post in [DISCUSSION_DRAFT.md](DISCUSSION_DRAFT.md), including the repository link, scalability explanation, emulator use case, and a reflection within the required 150–200-word range.
