from fractions import Fraction

class Solution:
    def isRationalEqual(self, s: str, t: str) -> bool:

        def convert(num):
            if '(' not in num:
                return Fraction(num)

            integer, decimal = num.split('.')
            non_repeat, repeat = decimal.split('(')
            repeat = repeat[:-1]

            a = int(integer + non_repeat)
            x = len(non_repeat)
            y = len(repeat)

            result = Fraction(a, 10 ** x)
            result += Fraction(int(repeat), 10 ** x * (10 ** y - 1))

            return result

        return convert(s) == convert(t)