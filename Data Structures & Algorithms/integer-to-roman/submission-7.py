class Solution:
    def intToRoman(self, num: int) -> str:
        numerals = {1:'I', 5:'V', 10:'X', 50:'L', 100:'C', 500:'D', 1000:'M'}
        digit_place = 1000
        result = ""

        while digit_place != 0:
            digit = int(num // digit_place)

            if digit == 4 or digit == 9:
                minuend = (digit + 1) * digit_place
                result += numerals[digit_place] + numerals[minuend]
            else:
                if digit >= 5:
                    result += numerals[digit_place * 5]
                    digit -= 5
                result += (numerals[digit_place] * digit)
            
            num %= digit_place
            digit_place //= 10

        return result
                
