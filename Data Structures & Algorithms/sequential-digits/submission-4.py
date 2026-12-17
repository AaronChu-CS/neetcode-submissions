class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        dig = "123456789"
        res = []
        x = str(low)
        y = str(high)
        for i in range(len(x), len(y)+1):
            for start in range((10 - i)):
                z = int(dig[start:start+i])
                if low<=z<=high:
                    res.append(z)
        return res

        