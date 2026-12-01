from collections import defaultdict


class Solution:
    def threeMostCommon(self, input):
        ids = defaultdict(int)
        with open(input, "r") as input_file:
            for id in input_file:
                ids[int(id.strip())] += 1

        sorted_ids = sorted(ids, key=lambda id: ids[id])

        return sorted_ids[-1] * sorted_ids[-2] * sorted_ids[-3]

    def threeLeastCommon(self, input):
        ids = defaultdict(int)
        with open(input, "r") as input_file:
            for id in input_file:
                ids[int(id.strip())] += 1

        sorted_ids = sorted(ids, key=lambda id: ids[id])

        return sorted_ids[0] * sorted_ids[1] * sorted_ids[2]


if __name__ == "__main__":
    sol = Solution()
    print(sol.threeMostCommon("input.txt"))
    print(sol.threeLeastCommon("input.txt"))
