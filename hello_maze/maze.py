from dataclasses import dataclass
from enum import StrEnum
from random import random

class CellState(StrEnum):
    START = "S"
    END = "E"
    EMPTY = " "
    WALL = "█"
    PATH = "◉"


@dataclass
class MazePosition:
    row: int
    col: int


class Node:
    def __init__(self, parent: "Node | None", pos: MazePosition, state: CellState):
        self.parent = parent
        self.pos = pos
        self.state = state


class Maze:
    def __init__(self, size: tuple[int, int], start: MazePosition, end: MazePosition):
        self.size = size

        self.start = start
        self.end = end

        self.grid = [[CellState.EMPTY for m in range(size[1])] for n in range(size[0])]

        self.generate_walls(p=0.2)
        self.grid[start.row][start.col] = CellState.START
        self.grid[end.row][end.col] = CellState.END

    def generate_walls(self, p: float = 0.5):
        for row in range(self.size[0]):
            for col in range(self.size[1]):
                self.grid[row][col] = (
                    CellState.EMPTY if random() > p else CellState.WALL
                )

    def get_neighbors_position(self, pos: MazePosition) -> list[MazePosition]:
        result = []

        # Up
        if pos.row - 1 >= 0 and self.grid[pos.row - 1][pos.col] != CellState.WALL:
            result.append(MazePosition(pos.row - 1, pos.col))

        # Down
        if (
            pos.row + 1 < self.size[0]
            and self.grid[pos.row + 1][pos.col] != CellState.WALL
        ):
            result.append(MazePosition(pos.row + 1, pos.col))

        # Left
        if pos.col - 1 >= 0 and self.grid[pos.row][pos.col - 1] != CellState.WALL:
            result.append(MazePosition(pos.row, pos.col - 1))

        # Right
        if (
            pos.col + 1 < self.size[1]
            and self.grid[pos.row][pos.col + 1] != CellState.WALL
        ):
            result.append(MazePosition(pos.row, pos.col + 1))

        return result

    def is_end(self, pos: MazePosition) -> bool:
        return pos == self.end

    def get_state(self, pos: MazePosition) -> CellState:
        return self.grid[pos.row][pos.col]

    def solve(self) -> Node | None:
        first_node = Node(None, self.start, self.get_state(self.start))

        stack = [first_node]
        visited = [first_node.pos]

        while len(stack) > 0:
            current_node = stack.pop()
            if self.is_end(current_node.pos):
                return current_node

            neighbors_position = self.get_neighbors_position(current_node.pos)
            for neighbor_pos in neighbors_position:
                if neighbor_pos in visited:
                    continue

                neighbor_node = Node(
                    current_node, neighbor_pos, self.get_state(neighbor_pos)
                )
                visited.append(neighbor_node.pos)
                stack.append(neighbor_node)

        return

    def draw_path(self, finish_node: Node):
        current_node = finish_node
        if not current_node:
            return

        while current_node.parent:
            if current_node.state != CellState.END:
                self.grid[current_node.pos.row][current_node.pos.col] = CellState.PATH
            current_node = current_node.parent
        self.render()

    def render(self):
        print("┌" + "─" * (self.size[1] + 2) + "┐")
        for row in self.grid:
            print("│ " + ("".join(row)) + " │")
        print("└" + "─" * (self.size[1] + 2) + "┘")

    def render_2(self):
        out = [] 
        for row in range(self.size[0]):
            l = []
            for col in range(self.size[1]):
                l.append(str(self.grid[row][col]))
            out.append(l)
        return out


if __name__ == "__main__":
    m = Maze(size=(10, 20), start=MazePosition(0, 0), end=MazePosition(9, 19))
    print("Maze:")
    m.render()
 

    n = m.solve()
    if n:
        print("Solved:")
        m.draw_path(n)
    else:
        print("No exit")
