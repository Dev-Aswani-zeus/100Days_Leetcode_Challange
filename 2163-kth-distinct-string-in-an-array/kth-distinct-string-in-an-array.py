class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        count = 0
        for i in range(len(arr)):
            unique = True
            for j in range(len(arr)):
                if i != j and arr[i] == arr[j]:
                    unique = False
                    break
            if unique:
                count += 1
                if count == k:
                    return arr[i]
        return ""