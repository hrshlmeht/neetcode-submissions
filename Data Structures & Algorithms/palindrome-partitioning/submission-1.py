class Solution:
    def is_palindrome(self, sl: list[str]) -> bool:
        return all(
            sl[i] == sl[j]
            for i, j in zip(range(len(sl) // 2), range(len(sl) - 1, len(sl) // 2 - 1, -1))
        )

    def partition(self, s: str) -> List[List[str]]:
        ret = []

        def bt(splits: list[list[str]], l: int):
            if l == len(s):
                ret.append(splits[:])
            else:
                chunk = []
                for j in range(l, len(s)):
                    chunk.append(s[j])
                    if self.is_palindrome(chunk):
                        splits.append(chunk[:])
                        bt(splits, l + len(chunk))
                        splits.pop()

        bt([], 0)
        return [["".join(split) for split in splits] for splits in ret]