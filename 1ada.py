def search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def Pow(x, n):
    if n < 0:
        x = 1 / x
        n = -n

    result = 1

    # Calculate power using repeated squaring
    while n > 0:
        if n % 2 == 1:
            result *= x

        x *= x
        n //= 2

    return result


print(search([1, 2, 3, 4, 5], 4))
print(Pow(2, 5))