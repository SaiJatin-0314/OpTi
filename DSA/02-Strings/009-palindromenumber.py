"""
LeetCode 9 - Palindrome Number
Difficulty: Easy
Pattern: String / Math / Two Pointers

Problem:
Given an integer x, return True if x is a palindrome.
A palindrome reads the same forward and backward.

Example:
121 -> True
123 -> False
-121 -> False
"""


# ============================================================
# MY FIRST ATTEMPT
# ============================================================

class Solution(object):

    def isPalindrome(self, x):

        if x < 0:
            return False

        num = str(x)

        if num == num[::-1] :
            return True
        else :
            return False


# ============================================================
# MY CORRECTED SOLUTION
# ============================================================

class Solution(object):

    def isPalindrome(self, x):

        if x < 0:
            return False

        num = str(x)

        return num == num[::-1]


# ============================================================
# OPTIMAL SOLUTION
# ============================================================

class Solution(object):

    def isPalindrome(self, x):

        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0

        while x > reversed_half:

            reversed_half = reversed_half * 10 + x % 10

            x //= 10

        return x == reversed_half or x == reversed_half // 10


# ============================================================
# NOTES
# ============================================================

"""
What I learned:

1. = and == are different.

   =  -> assignment
   == -> comparison

   Wrong:
       if num = num[::-1]:

   Correct:
       if num == num[::-1]:

2. [::-1] reverses a string.

   "hello"[::-1] -> "olleh"

3. My string solution is easier to understand, but it creates
   additional strings.

String Solution:
Time: O(d)
Auxiliary Space: O(d)

where d = number of digits.

4. The optimal solution reverses only HALF of the number.
   This avoids creating strings.

Optimal Solution:
Time: O(d)
Auxiliary Space: O(1)

5. Negative numbers cannot be palindromes because of the '-'
   sign.

Important distinction:
Auxiliary Space = extra memory used by the algorithm.
Output Space = memory required to store the answer.

For this problem, the answer is only True/False, so output space
is O(1).
"""