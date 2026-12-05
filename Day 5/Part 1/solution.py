from functools import reduce
from itertools import chain
from sys import argv


class Solution:
    def sum_possible(self, input):
        with open(input, "r") as input_file:
            buttons = [button.strip() for button in input_file.readline().split(" ")]

        buttons.append("[*1]")
        result = [0]
        for i in range(3):
            result += list(chain.from_iterable([[self.calc_button(val, button) for val in result] for button in buttons]))

        return reduce(lambda a, b: a + b, set(result), 0)


    def calc_button(self, current, button) -> int:
        if button == "[oct]":
            return int(oct(current)[2:])
        if button == "[bksp]":
            if len(str(current)) <= 1:
                return 0
            return int(str(current)[:-1])
        if "->" in button:
            return int(str(current).replace(button[1], button[4]))
        if "/" in button:
            return current // int(button[2])
        if "*" in button:
            return current * int(button[2])
        return int(str(current) + button[1])


if __name__ == "__main__":
    sol = Solution()
    print(sol.sum_possible(argv[1]))
