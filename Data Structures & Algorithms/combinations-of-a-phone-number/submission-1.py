class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits: return []

        res = []
        digit_to_char = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        def backtrack(i, substr):
            if len(substr) == len(digits):
                res.append(substr)
                return
            
            for c in digit_to_char[digits[i]]:
                backtrack(i + 1, substr + c)

        backtrack(0, '')
        return res