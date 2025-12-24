# def lengthOfLastWord():
#     s = 'Hello World'
#     words = s.strip().split()
#     print(len(words[-1]))
# lengthOfLastWord()
from os import remove


# def isPalindrome() -> bool:
#     s = "A man, a plan, a canal: Panama"
#     # s = "race a car"
#     # s = " "
#     a = ''
#     for i in s.lower():
#         if i not in ',.: ':
#             a += i
#     l = a[::-1]d
#     if a == l:
#         print(True)
#     else:
#         return (False)
#
# isPalindrome()

# def deleteDuplicates():
#     s = [1,1,2]
#     s = [1,1,2,3,3]
#     a = []
#     for i in s:
#         if i not in a:
#             a.append(i)
#     return a
#
# print(deleteDuplicates())


class Solution:
    def deleteDuplicates(self, head: list):
        a = []
        for i in head:
            if i not in a:
                a.append(i)
        return a
a1 = Solution
print(a1.deleteDuplicates([1,2,1))