import heapq
import os
from collections import defaultdict

__location__ = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__)))


class Solution:
    def readFile(self, file):
        with open(os.path.join(__location__, file), "r") as f:
            list = f.read().splitlines()
        return list

    def solve(self, file):
        count = defaultdict(int)

        list = self.readFile(file)
        for n in list:
            count[n] += 1

        ids = [(count[key], int(key)) for key in count]

        heapq.heapify_max(ids)

        res = 0
        for i in range(3):
            _, id = heapq.heappop_max(ids)
            if i == 0:
                res = id
            else:
                res *= id

        return res

    def solve2(self, file):
        count = defaultdict(int)

        list = self.readFile(file)
        for n in list:
            count[n] += 1

        ids = [(count[key], int(key)) for key in count]

        heapq.heapify(ids)

        res = 0
        for i in range(3):
            _, id = heapq.heappop(ids)
            if i == 0:
                res = id
            else:
                res *= id

        return res


if __name__ == "__main__":
    s = Solution()
    print("Part 1")
    print(f"- Example: {s.solve('example.txt')}")
    print(f"- Actual: {s.solve('input.txt')}")

    print("Part 2")
    print(f"- Example: {s.solve2('example.txt')}")
    print(f"- Actual: {s.solve2('input.txt')}")
