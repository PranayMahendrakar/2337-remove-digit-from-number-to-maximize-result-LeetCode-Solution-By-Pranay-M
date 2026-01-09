class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        max_result = ""
        for i in range(len(number)):
            if number[i] == digit:
                result = number[:i] + number[i+1:]
                if result > max_result:
                    max_result = result
        return max_result