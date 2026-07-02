#Two Sum

nums = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print("Indices:", [i, j])
            exit()

print("No solution found")

#palindrome Numbers

n = int(input("Enter a number: "))

original = n
rev = 0

while n != 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print("Reversed number:", rev)

if original == rev:
    print("Palindrome")
else:
    print("Not a palindrome")
    
#longest substring without repeating characters

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = set()
        left = 0
        max_len = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            max_len = max(max_len, right - left + 1)

        return max_len


obj = Solution()
print(obj.lengthOfLongestSubstring("abcabcbb"))