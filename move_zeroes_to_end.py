# Problem: Move All Zeroes to the End of the Array

def move_zeros_array_end(array):
    if len(array)<2:
        return array
    
    non_zero_idx = 0
    for idx in range(0, len(array)):
        if array[idx] != 0:
            array[idx], array[non_zero_idx] = array[non_zero_idx], array[idx]
            non_zero_idx+=1
    return array


array_data_1 = [0, 1, 0, 3, 12]
array_data_2 = [1, 2, 0, 0, 5, 0, 3]
array_data_3 = [1, 2, 5, 3, 5, 2, 3]
array_data_4 = [0, 0, 0, 0, 0, 0, 0]
array_data_5 = []
array_data_6 = [1]
array_data_7 = [0]

print("Case1: Move Zeros end of array: ", move_zeros_array_end(array_data_1))
print("Case2: Move Zeros end of array: ", move_zeros_array_end(array_data_2))
print("Case3: Move Zeros end of array: ", move_zeros_array_end(array_data_3))
print("Case4: Move Zeros end of array: ", move_zeros_array_end(array_data_4))
print("Case5: Move Zeros end of array: ", move_zeros_array_end(array_data_5))
print("Case6: Move Zeros end of array: ", move_zeros_array_end(array_data_6))
print("Case7: Move Zeros end of array: ", move_zeros_array_end(array_data_7))

# Time Complexity: O(n)
# Space Complexity: O(1)