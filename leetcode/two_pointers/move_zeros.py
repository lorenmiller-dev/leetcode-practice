def move_zeros(nums: list[int]) -> None:
    """
        given an int array, move all 0 to end while maintaining relative order
        doing so without making a copy of the array
    """

    write_index = 0  # slow pointer : Position where the next non-zero element should be placed

    # Scan through the array with read_index
    for read_index in range(len(nums)):
        if nums[read_index] != 0:

            # only swap if pointers have diverged
            if write_index != read_index:

                # Swap non-zero element to the front (into write_index position)
                nums[write_index], nums[read_index] = nums[read_index], nums[write_index]

            # increment write_index to move slow pointer
            write_index += 1


def main():
    test_nums = [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 9]
    move_zeros(test_nums)
    print("result: ", test_nums)

    test_nums_2 = [1, 2, 3, 0, 4, 5, 6, 0, 7, 8, 0, 9, 10, 0, 11]
    move_zeros(test_nums_2)
    print("result: ", test_nums_2)


if __name__ == "__main__":
    main()
