from sys import argv


class Solution:
    def countSquares(self, input):
        count = 0

        lines = []
        with open(input, "r") as input_file:
            lines = [line.strip() for line in input_file]

        for i in range(len(lines)):
            for j in range(len(lines[i])):
                if lines[i][j] == '.':
                    continue
                for k in range(1, len(lines[i]) - max(i, j)):
                    if lines[i + k][j] == '.' or lines[i][j + k] == '.' or lines[i + k][j + k] == '.':
                        continue

                    count += 1

        return count


if __name__ == "__main__":
    sol = Solution()
    print(sol.countSquares(argv[1]))
