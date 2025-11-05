# Problem: Move All Zeroes to the End (In-Place)

##  Problem Statement
Given an array of integers, move all zeros to the end of the array **while maintaining the relative order of non-zero elements**.  
The operation must be done **in-place**, meaning you should not create a new array.

### Example:
**Input:**  
`[0, 1, 0, 3, 12]`  

**Output:**  
`[1, 3, 12, 0, 0]`  

---

##  Approach

We use the **Two-Pointer Technique**:

1. Maintain a pointer `non_zero_index` — it tracks the position where the next non-zero element should go.
2. Iterate through the array using index `i`:
   - If the current element is non-zero, swap it with the element at `non_zero_index`.
   - Increment `non_zero_index`.
3. By the end of the iteration, all non-zero elements will be compacted to the front, and zeros will shift naturally to the end.

This ensures all changes happen **in-place** without using extra lists.

---

##  Example Walkthrough

**Input:** `[0, 1, 0, 3, 12]`  
**Step-by-step Execution:**

| Step | i | array[i] | Action | Array State | non_zero_index |
|------|---|-----------|---------|--------------|----------------|
| 1 | 0 | 0 | zero → skip | [0, 1, 0, 3, 12] | 0 |
| 2 | 1 | 1 | swap(0,1) | [1, 0, 0, 3, 12] | 1 |
| 3 | 2 | 0 | zero → skip | [1, 0, 0, 3, 12] | 1 |
| 4 | 3 | 3 | swap(1,3) | [1, 3, 0, 0, 12] | 2 |
| 5 | 4 | 12 | swap(2,4) | [1, 3, 12, 0, 0] | 3 |

**Final Output:** `[1, 3, 12, 0, 0]`

---

##  Code Implementation

```python
def move_zeros_inplace(array):
    if len(array) < 2:
        return array

    non_zero_index = 0  # Tracks where next non-zero should go

    for i in range(len(array)):
        if array[i] != 0:
            array[non_zero_index], array[i] = array[i], array[non_zero_index]
            non_zero_index += 1
    return array

```

### Test Cases

---

print(move_zeros_inplace([0, 1, 0, 3, 12]))   # [1, 3, 12, 0, 0]
print(move_zeros_inplace([1, 2, 0, 0, 5, 0])) # [1, 2, 5, 0, 0, 0]
print(move_zeros_inplace([0, 0, 0]))          # [0, 0, 0]
print(move_zeros_inplace([1, 2, 3]))          # [1, 2, 3]
print(move_zeros_inplace([]))                 # []

---

---

###  Time & Space Complexity
- **Time Complexity:** O(n) → single pass through the array
- **Space Complexity:** O(1) → in-place modification (no extra array)

---