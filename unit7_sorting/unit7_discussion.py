"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

JAB INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

from random import Random


# Author: JAB
# Optional key functions select comparable values from records.
# Optional stats dictionaries accumulate pairwise key comparisons only.
# Start with {"comparisons": 0} for a new count; recursive calls share it.
def bubble_sort(lst, *, key=None, stats=None):
    """
    TODO (JAB):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    result = lst.copy()
    key_value = (lambda item: item) if key is None else key
    if stats is not None:
        stats.setdefault("comparisons", 0)

    # Each pass leaves the largest remaining value at the right boundary.
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for position in range(end):
            if stats is not None:
                stats["comparisons"] += 1
            # Equal keys stay in their original order because only > swaps.
            if key_value(result[position]) > key_value(result[position + 1]):
                result[position], result[position + 1] = (
                    result[position + 1], result[position]
                )
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(lst, *, key=None, stats=None):
    """
    TODO (JAB):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    if stats is not None:
        stats.setdefault("comparisons", 0)
    # A new list is returned even when no comparisons are necessary.
    if len(lst) <= 1:
        return lst.copy()

    midpoint = len(lst) // 2
    left = merge_sort(lst[:midpoint], key=key, stats=stats)
    right = merge_sort(lst[midpoint:], key=key, stats=stats)
    return merge(left, right, key=key, stats=stats)


def merge(left, right, *, key=None, stats=None):
    """
    TODO (JAB):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.

    Both input lists must already be sorted by the same key.
    """
    result = []
    left_position = 0
    right_position = 0
    key_value = (lambda item: item) if key is None else key
    if stats is not None:
        stats.setdefault("comparisons", 0)

    while left_position < len(left) and right_position < len(right):
        if stats is not None:
            stats["comparisons"] += 1
        # Taking the left record on ties preserves the original tie order.
        if key_value(left[left_position]) <= key_value(right[right_position]):
            result.append(left[left_position])
            left_position += 1
        else:
            result.append(right[right_position])
            right_position += 1

    # Only one half can still have values; both extensions also handle empties.
    result.extend(left[left_position:])
    result.extend(right[right_position:])
    return result


def require(condition, message):
    """Keep verification active even when Python runs with -O."""
    if not condition:
        raise AssertionError(message)


def checked_results(values, *, key=None):
    """Verify both algorithms independently and return their results/counts."""
    original = values.copy()
    # The built-in sort is an independent check, never an implementation step.
    expected = sorted(values, key=key)
    results = {}
    for name, algorithm in (("Bubble sort", bubble_sort), ("Merge sort", merge_sort)):
        stats = {"comparisons": 0}
        result = algorithm(values, key=key, stats=stats)
        require(result == expected, f"{name} returned an incorrect order.")
        require(values == original, f"{name} changed the original list.")
        require(result is not values, f"{name} did not return a new list.")
        results[name] = (result, stats["comparisons"])
    return results


def show_dataset(values):
    """Display a numeric dataset and the two verified sorting results."""
    print(f"Original: {values}")
    for name, (result, comparisons) in checked_results(values).items():
        print(f"{name}: {result}; comparisons: {comparisons}")
    print("PASS: Both results matched the expected order; original unchanged.")


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (JAB): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")
    # These arrival-order IDs continue the Unit 5 save-state example.
    save_ids = [1050, 1025, 1075, 1001, 1035, 1060, 1090]
    show_dataset(save_ids)

    # ===============================
    # TODO (JAB): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")
    # Playtime minutes include a tie and a final value that needs moving.
    playtimes = [10, 20, 20, 30, 45, 60, 25]
    show_dataset(playtimes)

    # ===============================
    # TODO (JAB): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")
    edge_cases = [
        ("Empty", [], "Both algorithms return a new empty list."),
        ("Single element", [1060], "One value needs no comparisons."),
        ("Already sorted", [10, 20, 30, 40], "Bubble sort stops after one pass."),
        ("Reverse sorted", [40, 30, 20, 10], "Both algorithms reorder every value."),
        ("Duplicates", [30, 10, 30, 20, 10], "All duplicate values are retained."),
    ]
    for name, values, explanation in edge_cases:
        print(f"\n{name}: {explanation}")
        show_dataset(values)

    print("\n=== EMULATOR SAVE-STATE MENU ===")
    # These records model metadata only; no emulator save files are changed.
    saves = [
        {"id": 1060, "description": "Final stage checkpoint", "minutes": 90},
        {"id": 1001, "description": "Opening checkpoint", "minutes": 10},
        {"id": 1032, "description": "Castle courtyard", "minutes": 90},
        {"id": 1084, "description": "Final stage complete", "minutes": 120},
        {"id": 1015, "description": "Forest entrance", "minutes": 30},
    ]
    original_records = [save.copy() for save in saves]
    print(f"Original save IDs: {[save['id'] for save in saves]}")
    for name, (result, comparisons) in checked_results(
        saves, key=lambda save: save["minutes"]
    ).items():
        ids = [save["id"] for save in result]
        tied_ids = [save["id"] for save in result if save["minutes"] == 90]
        require(ids == [1001, 1015, 1060, 1032, 1084], "Incorrect save-menu order.")
        require(tied_ids == [1060, 1032], "Equal-playtime saves changed order.")
        print(f"{name}: IDs {ids}; comparisons: {comparisons}")
        print(f"90-minute tie order: {tied_ids}")
    require(saves == original_records, "The original save records changed.")
    print("PASS: Both menus retained the original order of equal-playtime saves.")

    print("\n=== COMPARISON COUNTS ===")
    print("Case | n | Bubble sort comparisons | Merge sort comparisons")
    # A fixed seed gives repeatable inputs; both algorithms receive the same list.
    random_values = Random(315)
    for size in (100, 200):
        values = list(range(size))
        random_values.shuffle(values)
        results = checked_results(values)
        print(f"Shuffled | {size} | {results['Bubble sort'][1]} | {results['Merge sort'][1]}")
    results = checked_results(list(range(200)))
    print(f"Already sorted | 200 | {results['Bubble sort'][1]} | {results['Merge sort'][1]}")
    print("Counts include key comparisons only, not copying, validation, or printing.")
    print("\nAll dataset, edge-case, stability, and performance checks passed.")


if __name__ == "__main__":
    main()
