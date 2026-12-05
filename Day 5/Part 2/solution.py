from functools import reduce
from itertools import chain
from sys import argv


class Solution:
    def sum_possible(self, input):
        with open(input, "r") as input_file:
            buttons = [button.strip() for button in input_file.readline().split(" ")]

        buttons.append("[*1]")
        result = {0}
        i = 0
        while True:
            old_result = result.copy()
            result = result.union(set(chain.from_iterable([[self.calc_button(val, button) for val in result] for button in buttons])))
            if i != 0 and result == old_result:
                break
            i += 1

        return reduce(lambda a, b: a + b, result, 0)


    def calc_button(self, current, button) -> int:
        if button == "[oct]":
            result = int(oct(current)[2:])
        elif button == "[bksp]":
            if len(str(current)) <= 1:
                return 0
            result = int(str(current)[:-1])
        elif "->" in button:
            result = int(str(current).replace(button[1], button[4]))
        elif "/" in button:
            result = current // int(button[2])
        elif "*" in button:
            result = current * int(button[2])
        else:
            result = int(str(current) + button[1])

        if len(str(result)) > 4:
            return 0
        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.sum_possible(argv[1]))
