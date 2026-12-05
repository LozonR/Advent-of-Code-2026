from functools import reduce
from sys import argv


# roygbv
class Solution:
    def count_barcode_generators(self, input) -> int:
        barcodes = []
        with open(input, "r") as input_file:
            barcodes = [barcode.strip() for barcode in input_file]

        return reduce(lambda result, current: result + self.find_barcode_generator(current), barcodes, 0)

    def find_barcode_generator(self, barcode: str) -> int:
        barcode_generator = []
        for i in range(1, len(barcode) + 1):
            works = True

            # build
            stack = list(barcode[:i])

            copy_stack = stack
            for char in barcode[i:]:
                if len(copy_stack) == 0:
                    copy_stack = stack

                if copy_stack[0] == '?':
                    copy_stack[0] = char
                    stack[-len(copy_stack)] = copy_stack[0]

                if char != copy_stack[0] and char != '?':
                    works = False
                    break

                copy_stack = copy_stack[1:]

            if not works:
                continue

            return i




if __name__ == "__main__":
    sol = Solution()
    print(sol.count_barcode_generators(argv[1]))
