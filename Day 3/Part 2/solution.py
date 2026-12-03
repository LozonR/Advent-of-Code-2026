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

                for dif_i in range(1, len(lines) - i):
                    for dif_j in range(len(lines[i + dif_i]) - j):
                        if i + dif_i + dif_j >= len(lines) or j - dif_i < 0:
                            continue



                        if lines[i + dif_i][j + dif_j] == '#' and lines[i + dif_j][j - dif_i] == '#' and lines[i + dif_i + dif_j][j - dif_i + dif_j] == '#':
                            count += 1


        return count


if __name__ == "__main__":
    sol = Solution()
    print(sol.countSquares(argv[1]))
