"""Two Sum - DSA practice solution."""


def two_sum(nums, target):
    """Return indices of two numbers that add up to target.

    Uses a hash map for O(n) time and O(n) space.
    Returns an empty list if no pair is found.
    """
    seen = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return []


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
    print(two_sum([3, 2, 4], 6))  # [1, 2]
