def remove_element(nums: list[int], val: int) -> int:
    slow_pointer = 0

    for fast_pointer in range(len(nums)):
        if nums[fast_pointer] != val:
            nums[slow_pointer] = nums[fast_pointer]
            slow_pointer += 1

    return slow_pointer


def main():
    test_1 = [2, 3, 2, 3]
    test_val1 = 3
    k1 = remove_element(test_1, test_val1)
    print("K: ", k1)
    print("result: ", test_1[:k1])


if __name__ == "__main__":
    main()
