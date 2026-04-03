class Solution:
    def isAnagram(self, S: str, T: str) -> bool:
        if len(S) != len(T):
            return False
        
        countS, countT = {}, {}

        for i in range(len(S)):
            countS[S[i]] = 1 + countS.get(S[i], 0)
            countT[T[i]] = 1 + countT.get(T[i], 0)

        for c in countS:
            if countS[c] != countT.get(c, 0):  # Fixing the comparison
                return False

        return True  # Fixing the return statement
