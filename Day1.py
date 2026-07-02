#Two Sum

class Solution:
    def twoSum(self, nums, target):

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):

                if nums[i] + nums[j] == target:
                    return [i, j]
                
                
#palindrome Numbers

class Solution:
    def isPalindrome(self, x):

        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:

            digit = x % 10
            reverse = reverse * 10 + digit
            x = x // 10

        return original == reverse
    print()
    
#longest substring without repeating characters

class Solution:
    def lengthOfLongestSubstring(self, s):

        seen = set()

        left = 0
        max_length = 0

        for right in range(len(s)):

            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            max_length = max(max_length, right - left + 1)

        return max_length