from typing import List


def container_with_most_water(nums: List[int]) -> int:

    left = 0
    right = len(nums) - 1
    max_volume = 0

    while left < right:
        left_height = nums[left]
        right_height = nums[right]

        length = right - left

        if left_height < right_height:
            curr_volume = left_height * length
            left += 1
        else:
            curr_volume = right_height * length
            right -= 1

        max_volume = max(max_volume, curr_volume)

    return max_volume


def main():

    nums = [1, 3, 8, 3, 2, 4, 6, 7, 9]

    result = container_with_most_water(nums)

    print("maximum: volume", result)


if __name__ == "__main__":
    main()
