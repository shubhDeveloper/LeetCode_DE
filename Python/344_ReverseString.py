'''
Write a function that reverses a string. The input string is given as an array of characters s.

You must do this by modifying the input array in-place with O(1) extra memory.

Example 1:

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
Example 2:

Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
'''

from typing import List

class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        temp = len(s)-1
        for i in range(len(s)):
            if temp >= i:
                s[i],s[temp] = s[temp],s[i]
                temp -= 1
        return s
    
obj = Solution()

result = obj.reverseString(["h","e","l","l","o"])

print(result)