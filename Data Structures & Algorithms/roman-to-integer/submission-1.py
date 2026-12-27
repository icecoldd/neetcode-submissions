class Solution:
    def romanToInt(self, s: str) -> int:
        numerals = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000, 'IV':4, 'IX':9, 'XL':40, 
        'XC':90, 'CD':400, 'CM':900}
        result = 0
        last_num = None

        for num in s:
            if last_num:
                if numerals.get(last_num + num) != None:
                    result += numerals[last_num + num] - numerals[last_num]
                    continue
            result += numerals[num]
            last_num = num
                
        return result

