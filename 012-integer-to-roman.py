class Solution:
    def intToRoman(self, num: int) -> str:
        res = ""
        x = num // 1000
        num %= 1000
        for i in range(x):
            res += 'M'
        x = num // 100
        num %= 100
        if x == 4:
            res += "CD"
        elif x == 9:
            res += "CM"
        elif x >= 5:
            res += 'D'
            x -= 5
            for i in range(x):
                res += 'C'
        else:
            for i in range(x):
                res += 'C'
        x = num // 10
        num %= 10
        if x == 4:
            res += "XL"
        elif x == 9:
            res += "XC"
        elif x >= 5:
            res += 'L'
            x -= 5
            for i in range(x):
                res += 'X'
        else:
            for i in range(x):
                res += 'X'
        if num == 4:
            res += "IV"
        elif num == 9:
            res += "IX"
        elif num >= 5:
            res += 'V'
            num -= 5
            for i in range(num):
                res += 'I'
        else:
            for i in range(num):
                res += 'I'
        return res
