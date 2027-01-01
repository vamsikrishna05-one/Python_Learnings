# Python Learnings

Small Python solutions from my DSA practice. Each file keeps one problem's function and a runnable example.

## Solutions

| Topic | Problem | Approach | Time | Extra space | File |
|---|---|---|---:|---:|---|
| Arrays | Best Time to Buy and Sell Stock | Track the lowest price seen and best profit | O(n) | O(1) | [Best_Time_to_Buy_and_Sell_Stock.py](02_Arrays/Best_Time_to_Buy_and_Sell_Stock.py) |
| Arrays | Contains Duplicate | Check each value against a set | O(n) average | O(n) | [Contains_Duplicate.py](02_Arrays/Contains_Duplicate.py) |
| Arrays | Pivot Index | Compare running left sum with the remaining right sum | O(n) | O(1) | [Pivot_Index.py](02_Arrays/Pivot_Index.py) |
| Arrays | Range Sum Queries | Build prefix sums once, then answer each inclusive range by subtraction | O(n + q) | O(n + q) including output | [Range_Sum_Query.py](02_Arrays/Range_Sum_Query.py) |
| Arrays | Two Sum | Store earlier values and indices in a dictionary | O(n) average | O(n) | [Two_Sum.py](02_Arrays/Two_Sum.py) |
| Arrays | Maximum Subarray Sum | Extend the current sum or start a new subarray at each value (Kadane's algorithm) | O(n) | O(1) | [Maximum_Subarray_Sum.py](02_Arrays/Maximum_Subarray_Sum.py) |
| Arrays | Two Sum in a Sorted Array | Move two pointers inward based on the current pair sum | O(n) | O(1) | [Two_Pointer_Two_Sum.py](02_Arrays/Two_Pointer_Two_Sum.py) |
| Arrays | Minimum Moves to Group Ones | Slide a window the size of the number of ones; count zeros inside it | O(n) | O(1) | [Minimum_Moves_Zero_One.py](02_Arrays/Minimum_Moves_Zero_One.py) |
| Arrays | Trailing Window Averages | Recompute the sum of up to the last k values at each index | O(nk) | O(n) including output | [Sliding_Window_Averages.py](02_Arrays/Sliding_Window_Averages.py) |
| Arrays | Maximum Sum, Fixed Window | Update the window sum by adding the new value and removing the old one | O(n) | O(1) | [Maximum_Sum_Fixed_Window.py](02_Arrays/Maximum_Sum_Fixed_Window.py) |
| Strings | Anagram Check and Grouping | Compare frequency dictionaries; group by sorted-character signatures | O(n + m) check / O(wk log k) grouping | O(u) check / O(wk) grouping | [Anagram.py](03_Strings/Anagram.py) |
| Strings | Palindrome | Compare characters from both ends | O(n) | O(1) | [Palindrome.py](03_Strings/Palindrome.py) |
| Strings | First Unique Character | Count characters, then scan for the first count of one | O(n) | O(u) | [First_Unique_Character.py](03_Strings/First_Unique_Character.py) |
| Strings | Most Frequent Character | Count frequencies; optionally sort distinct characters by count | O(n) for one / O(n + u log u) for ordered list | O(u) | [Most_Frequent_Character.py](03_Strings/Most_Frequent_Character.py) |
| Strings | Minimum Deletions for K Distinct Characters | Count frequencies and remove the least frequent characters using a min heap or a 26-letter frequency array | O(n + d log d) heap / O(n) array | O(d) heap / O(1) array | [Minimum_Deletions_for_K_Distinct_Characters.py](03_Strings/Minimum_Deletions_for_K_Distinct_Characters.py) |
| Strings | Longest Substring Without Repeating Characters | Grow a window and remove left-side characters on duplicates | O(n) average | O(u) | [Longest_Substring_Without_Repeating_Characters.py](03_Strings/Longest_Substring_Without_Repeating_Characters.py) |
| Stack | Balanced Brackets | Push openers and match each closer with the stack top | O(n) | O(n) | [Balanced_Brackets.py](04_Stack/Balanced_Brackets.py) |
| Stack | Postfix Evaluation | Push numbers and apply each operator to the top two values | O(n) | O(n) | [Postfix_Expression_Evaluation.py](04_Stack/Postfix_Expression_Evaluation.py) |
| Stack | Remove Adjacent Duplicates | Pop a matching adjacent character; otherwise push it | O(n) | O(n) | [Remove_Adjacent_Duplicates.py](04_Stack/Remove_Adjacent_Duplicates.py) |
| Stack | Daily Temperatures | Use a monotonic stack of unresolved day indices | O(n) | O(n) | [Daily_Temperatures.py](04_Stack/Daily_Temperatures.py) |
| Queue | Recent Counter | Keep timestamps in a deque and remove entries outside the last 3000 units | O(n) total | O(n) | [Recent_Counter.py](05_Queues/Recent_Counter.py) |
| Search | Binary Search | Halve the interval on each comparison | O(log n) | O(1) | [Binary_Search.py](06_Binary_Search/Binary_Search.py) |
| Graphs | Number of Islands | Use BFS with a queue to explore and mark each connected group of land | O(R × C) | O(R × C) | [Number_of_Islands.py](07_Graphs/Number_of_Islands.py) |
| Graphs | Find All Groups of Farmland | Identify each rectangle's top-left cell, then scan right and down for its boundaries | O(R × C) | O(k) output; O(1) auxiliary | [Find_All_Groups_of_Farmland.py](07_Graphs/Find_All_Groups_of_Farmland.py) |
| Greedy | Maximize Deployment Reliability | Greedily build the answer from the highest bit down; use the cheapest required upgrades to test each bit | O(B × n log n) | O(n) | [Maximize_Deployment_Reliability.py](08_Greedy/Maximize_Deployment_Reliability.py) |
| Dictionaries | Contact Book | Add, update, format, rename, search, and count contacts by group using nested dictionaries | Varies by operation | O(n) for search and group counts | [Contact_Book.py](09_Dictionaries/Contact_Book.py) |
| Tuples | Release Version Checker | Compare semantic versions and create major, minor, and patch releases using tuples | O(n log n) for sorting releases | O(n) | [Release_Version_Checker.py](10_Tuples/Release_Version_Checker.py) |

Here, R and C are the number of rows and columns, k is the number of farmland groups, n is the input size for one-dimensional problems, m is the second string's length, u is the number of distinct characters, w is the number of words, and B is the number of bits considered.

The two-pointer two-sum solution requires the input list to be sorted in ascending order and returns indices in that sorted list. The fixed-size window maximum-sum problem above is different from Kadane's maximum subarray sum. Here, “Minimum Moves (Zeros/Ones)” means the minimum number of swaps to group all 1s together; it does not count adjacent-only moves.

The Number of Islands solution treats only horizontal and vertical neighbours as connected. It marks visited land by changing "1" to "0", so the input grid is modified.

The farmland solution relies on the problem guarantee that each group is rectangular and that different groups are not four-directionally adjacent. It leaves the input matrix unchanged.

## Running a solution

Run an individual file with Python 3, for example:

```text
python 03_Strings/Anagram.py
```

New solutions guard their sample output with `if __name__ == "__main__":` so importing them does not print. Some earlier files retain their original top-level examples.
