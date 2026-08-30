from typing import List


def two_sum_ii(numbers: List[int], target: int) -> List[int]:

    left = 0
    right = len(numbers) - 1

    while left < right:
        left_num = numbers[left]
        right_num = numbers[right]

        curr_sum = left_num + right_num

        if curr_sum < target:
            left += 1
        elif curr_sum > target:
            right -= 1
        else:
            return [left + 1, right + 1]

    return []


def main():
    test_numbers_1 = [2, 3, 4, 5, 10, 16, 19]
    test_target_1 = 19

    result = two_sum_ii(test_numbers_1, test_target_1)
    print(result)


if __name__ == "__main__":
    main()
