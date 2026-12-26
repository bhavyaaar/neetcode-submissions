class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #sliding window
        #use a set to check for duplicate characters in that window
        # two pointers where the right moves everytime, 
        # left only moves when that character is in the set 
        # and then we take away that character from the set


        seen = set()
        l = 0
        longest = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            longest = max(longest, r - l + 1)
        return longest




         

       
        



        
        