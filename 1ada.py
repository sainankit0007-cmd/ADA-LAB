from typing import List


def search(nums: List[int], target: int) -> int:
    left = 0
    right = len(nums) - 1

    # Binary search works on a sorted array
    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def myPow(x: float, n: int) -> float:
    # Handle negative exponent
    if n < 0:
        x = 1 / x
        n = -n

    result = 1.0

    # Fast exponentiation: O(log n)
    while n > 0:
        if n % 2 == 1:
            result *= x

        x *= x
        n //= 2

    return result


# Example
nums = [-1, 0, 3, 5, 9, 12]
print(search(nums, 9))      # 4
print(search(nums, 2))      # -1

print(myPow(2.0, 10))      # 1024.0
print(myPow(2.0, -2))      # 0.25