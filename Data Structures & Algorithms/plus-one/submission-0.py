class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        nums = int("".join(map(str,digits)))
        result = nums + 1
        return list(map(int,str(result)))
        