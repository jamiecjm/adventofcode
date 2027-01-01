import os

__location__ = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__)))


class Solution:
    def readFile(self, file):
        with open(os.path.join(__location__, file), "r") as f:
                    list = f.read().splitlines() 
        return list

    def solve(self, file):
        pass

    def solve2(self, file):
        pass


if __name__ == "__main__":
    s = Solution()
    print("Part 1")
    print(f"- Example: {s.solve('example.txt')}")
    print(f"- Actual: {s.solve('input.txt')}")

    print("Part 2")
    print(f"- Example: {s.solve2('example.txt')}")
    print(f"- Actual: {s.solve2('input.txt')}")
