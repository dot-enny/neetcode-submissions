class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        relations = { i : 0 for i in range(1, n + 1) }

        for p1, p2 in trust:
            relations[p1] -= 1
            relations[p2] += 1

        for k, v in relations.items():
            if v == n - 1:
                return k
        
        return -1
        

        