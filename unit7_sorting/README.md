# Unit 7 Discussion: Sorting Algorithms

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
3. Compare and contrast the sorting algorithms based on efficiency differences, trade-offs, and when to use each.

## Implementation and results

I continued my emulator save-state example by implementing bubble sort and recursive merge sort. I tested seven unsorted save IDs and a second list of playtime values. Both algorithms produced the same sorted results without changing the original lists. This example used metadata only; it did not create or load emulator save files.

Bubble sort copied its input, swapped adjacent out-of-order values, and stopped when a pass made no swaps. Merge sort divided the list into halves and merged them using separate positions. I also sorted save records by playtime. IDs 1060 and 1032 each had 90 minutes of playtime and stayed in their original order, with 1060 first.

## Edge cases and performance

I tested empty, single-element, already sorted, reverse-sorted, and duplicate-value lists. I checked both algorithms against Python's `sorted()` and confirmed that the original lists remained unchanged. The built-in sort was used only for verification. Separate checks covered empty merge inputs, leftover values, and comparison-counter accumulation.

I used a fixed random seed and counted pairwise key comparisons on shuffled lists of 100 and 200 values. Bubble sort's counts increased from 4,940 to 19,834, while merge sort's increased from 540 to 1,286. On 200 already sorted values, the counts were 199 and 732. These measurements excluded copying, validation, and output. No elapsed timings were measured.

With constant-time key extraction and comparisons, bubble sort had O(n²) average and worst-case runtime, with O(n) on already sorted input because of its early exit. Standard merge sort had O(n log n) runtime. Both implementations used O(n) additional space because bubble sort copied its input and merge sort built temporary lists. I favored merge sort for a growing save archive while accounting for that memory cost.

## Run and verification

I ran `python unit7_sorting/unit7_discussion.py` from the repository root using Python 3.12.16. The script used no third-party packages. I checked both datasets, all five edge cases, stable save-record ordering, input preservation, and the comparison counts. I also verified that all six TODO sections and original source comments were preserved, with JAB used for the author and instruction labels.

I included the discussion post and its 169-word reflection in [DISCUSSION.md](DISCUSSION.md).

Expected output included:

```text
90-minute tie order: [1060, 1032]
Shuffled | 100 | 4940 | 540
Shuffled | 200 | 19834 | 1286
Already sorted | 200 | 199 | 732
All dataset, edge-case, stability, and performance checks passed.
```
