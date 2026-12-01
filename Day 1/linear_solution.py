from collections import Counter
from itertools import accumulate
from math import prod
from sys import argv


class Solution:
    def threeMostCommon(self, input):
        count = Counter()
        with open(input, "r") as input_file:
            for line in input_file:
                count[int(line.strip())] += 1


        ids = [(id, freq) for id, freq in count.items()]

        three_largest = sorted(ids[0:3], key=lambda id: id[1], reverse=True)

        for id in ids[3:]:
            for i, comp in enumerate(three_largest[::-1]):
                if id[1] <= comp[1]:
                    three_largest.insert(3 - i, id)
                    break

                if i == 2 and len(three_largest) == 3:
                    three_largest.insert(0, id)

            three_largest.pop(-1)

        return prod([id[0] for id in three_largest])

    def threeLeastCommon(self, input):
        count = Counter()
        with open(input, "r") as input_file:
            for line in input_file:
                count[int(line.strip())] += 1


        ids = [(id, freq) for id, freq in count.items()]

        three_smallest = sorted(ids[0:3], key=lambda id: id[1])

        for id in ids[3:]:
            for i, comp in enumerate(three_smallest[::-1]):
                if id[1] >= comp[1]:
                    three_smallest.insert(3 - i, id)
                    break

                if i == 2 and len(three_smallest) == 3:
                    three_smallest.insert(0, id)

            three_smallest.pop(-1)

        return prod([id[0] for id in three_smallest])




if __name__ == "__main__":
    sol = Solution()
    print(sol.threeMostCommon(argv[1]))
    print(sol.threeLeastCommon(argv[1]))
