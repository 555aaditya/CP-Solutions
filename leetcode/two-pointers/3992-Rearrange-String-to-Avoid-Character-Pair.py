class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        cnt = Counter(s)
        ans = []

        if y in cnt:
            ans.append(y*cnt[y])

        for ch in "abcdefghijklmnopqrstuvwxyz":
            if ch != x and ch != y and ch in cnt:
                ans.append(ch * cnt[ch])

        if x in cnt:
            ans.append(x * cnt[x])

        return "".join(ans)