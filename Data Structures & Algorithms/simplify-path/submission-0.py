class Solution:
    def simplifyPath(self, path: str) -> str:
        res = []

        for path_part in path.split('/'):
            if not path_part:
                continue
            if path_part == ".":
                continue

            if path_part == "..":
                if res:
                    res.pop()
            else:
                res.append(path_part)

        return "/" + "/".join(res)