"""
LeetCode 412 - Fizz Buzz
Difficulty: Easy
Pattern: Loops / Conditionals

Problem:
Given an integer n, return a list of strings from 1 to n.

- Multiples of 3 -> "Fizz"
- Multiples of 5 -> "Buzz"
- Multiples of both -> "FizzBuzz"
- Otherwise -> the number as a string
"""


# ============================================================
# MY FIRST ATTEMPT
# ============================================================

class Solution(object):

    def fizzBuzz(self, n):

        answer = []
        i = 0

        while i < n:

            if i % 3 == 0 and i != 0:
                answer.append("Fizz")

            elif i % 5 == 0 and i != 0:
                answer.append("Buzz")

            elif i % 15 == 0 and i != 0:
                answer.append("FizzBuzz")

            else:
                answer.append(str(i + 1))

            i += 1

        return answer


# ============================================================
# CORRECT / CLEAN SOLUTION
# ============================================================

class Solution(object):

    def fizzBuzz(self, n):

        answer = []

        for i in range(1, n + 1):

            if i % 15 == 0:
                answer.append("FizzBuzz")

            elif i % 3 == 0:
                answer.append("Fizz")

            elif i % 5 == 0:
                answer.append("Buzz")

            else:
                answer.append(str(i))

        return answer


# ============================================================
# NOTES
# ============================================================

"""
What I learned:

1. An empty list cannot be assigned using an index.

   Wrong:
       answer[i] = value

   Correct:
       answer.append(value)

2. "i" and i are different.

   "i"  -> literal string containing the character i
   i    -> value stored inside the variable

3. Check the condition for multiples of BOTH numbers first.

   15 % 3 == 0
   15 % 5 == 0

   Therefore FizzBuzz must be checked before Fizz and Buzz.

4. range(1, n + 1) gives numbers from 1 through n.

Complexity:
Time: O(n)
Auxiliary Space: O(1)
Output Space: O(n)
Total Space: O(n)
"""