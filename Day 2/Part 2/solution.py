from sys import argv


class Solution:
    def distanceTravelled(self, input):
        program: list[str] = []
        with open(input, "r") as input_file:
            program = [colour for colour in input_file.readline().strip()]

        values = [1] + [['r', 'o', 'y', 'g', 'b', 'v'].index(colour) + 1 for colour in program]

        values.sort(key=lambda value: 6 if value == 1 else value - 1, reverse=True)

        sum = 0
        for i in range(len(values) - 1):
            if values[i + 1] == values[i]:
                sum += 6
                continue

            sum += (values[i + 1] - values[i]) % 6

        return sum

if __name__ == "__main__":
    sol = Solution()
    print(sol.distanceTravelled(argv[1]))
