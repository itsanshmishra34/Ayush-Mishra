class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        unique = set(bulbs)
        ans = []

        for x in unique:
            if bulbs.count(x) % 2 == 1:
                ans.append(x)

        return sorted(ans)