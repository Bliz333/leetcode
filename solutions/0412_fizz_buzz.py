"""LeetCode 412: Fizz Buzz.

https://leetcode.com/problems/fizz-buzz/
"""


class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        result: list[str] = []

        for value in range(1, n + 1):
            current = ""
            if value % 3 == 0:
                current += "Fizz"
            if value % 5 == 0:
                current += "Buzz"
            result.append(current or str(value))

        return result
