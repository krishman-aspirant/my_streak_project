def longest_positive_streak(nums: list[int]) -> int:
    """
    Return the length of the longest run of consecutive values strictly greater than 0.

    Rules:
      - An empty list -> 0
      - Values > 0 extend the current streak
      - 0 or negative values break/reset the streak
      - Deterministic & pure (no prints, no randomness, no global state)
    """
    max_streak = 0
    current = 0

    for n in nums:
        # strictly greater than 0 continues the streak
        if n > 0:
            current += 1
            if current > max_streak:
                max_streak = current
        else:
            # break streak on 0 or negatives
            current = 0

    return max_streak
