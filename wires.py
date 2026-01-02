from typing import List

WIRE_CHARACTERS = {"|", "-"}
INPUT_CHARACTERS = ("A", "B")
GATE_CHARACTER = "G"
OUTPUT_CHARACTER = "X"
GATE_EXECUTION = "|G|"


class Board:
    board: List[List[str]]

    def __init__(self, board: List[List[str]]):
        self.board = board

    @property
    def max_row_length(self):
        return max(*[len(row) for row in self.board])

    def read_col(self, col: int):
        if col >= self.max_row_length:
            raise Exception(
                f"out of bounds for {col} on max row length {self.max_row_length}"
            )
        column = []
        for row in self.board:
            if col < len(row):
                column.append(row[col])
        return column


def nand_count(column: list[str]):
    """
    parses the column for a successive | G | consecutive numbers, adds 1 to the NAND count
    """
    count = 0
    for i in range(0, len(column) - 2):
        string = "".join(column[i : i + 3])
        if string == GATE_EXECUTION:
            count += 1
    return count


class DoubleSidedQueue:
    queue = []

    # def __init__():
    def queue_at_end(self, b: bool):
        self.queue.append(b)

    def queue_at_beginning(self, b: bool):
        self.queue.insert(0, b)

    def dequeue(self) -> bool:
        return self.queue.pop(0)

    @property
    def size(self) -> int:
        return len(self.queue)


def flatten(xss):
    return [x for xs in xss for x in xs]


def readfile(path: str):
    with open(path, "r") as file:
        return file.read()


def gridify_board(board: str) -> List[List[str]]:
    # Return 2D char array representation of board

    return list(list(line) for line in board.split("\n"))


def evaluate_function(board: str, *inputs: bool) -> bool:
    # Given a board string, evaluate the boolean function with the
    # given inputs

    circuit = Board(gridify_board(board))
    branches_queue = DoubleSidedQueue()

    # 1. enqueue the bools
    for b in inputs:
        branches_queue.queue_at_end(b)

    for col in range(1, circuit.max_row_length):
        column = circuit.read_col(col)
        # print(col, column)

        # got NANDS to execute, man
        num_nands = nand_count(column)
        if 2 * num_nands > branches_queue.size:
            branches_queue.queue = flatten([[x, x] for x in branches_queue.queue])
        while num_nands > 0:
            A, B = branches_queue.dequeue(), branches_queue.dequeue()
            if A is None or B is None:
                raise Exception("This is not supposed to happen at all.")
            # print("a", A, "b", B)
            result = not (A * B)
            # print("NAND result", result)

            branches_queue.queue_at_end(result)

            # print("branches queue", branches_queue.queue)

            num_nands = num_nands - 1

    return branches_queue.dequeue()


# raise NotImplementedError()


"""
NAND gate: NAND(A, B) = NOT(A*B)
AND gate: AND(A, B) = A*B, or in NAND terms, = NAND[ NAND(A, B), NAND(A, B) ] -> NOT
        =  NAND(A, B) * NAND(A, B) 
OR gate: OR(A, B) = A + B
"""

# if __name__ == "__main__":
#     nand_circuit = readfile("circuits/nand.txt")
#     print(nand_circuit)
#     [print(x) for x in gridify_board(nand_circuit)]

#     print("\n", "--" * 49, "\n")

#     and_circuit = readfile("circuits/and.txt")
#     print(and_circuit)
#     [print(x) for x in gridify_board(and_circuit)]
