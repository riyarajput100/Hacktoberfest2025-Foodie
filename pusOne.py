class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # Convert digits list to a string
        summ = "".join(str(d) for d in digits)
        
        # Convert string to integer, add 1, and convert it back to string
        summ = str(int(summ) + 1)
        
        # Convert the incremented number string back to a list of integers
        result = [int(d) for d in summ]
        
        return result
