from typing import Generator


DIRS = [(0, -1), (-1, 0), (0, 1), (1, 0)]
"""Left, up, right, down in (row, col) format"""
DIRS_DIAG = [(-1, -1), (-1, 1), (1, 1), (1, -1)]
"""Top left, top right, bottom right, bottom left"""
DIRS8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
"""All 8 neighboring directions, also diagonals, in order by row"""


def find_cell(grid, v):
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == v:
                return (r, c)


def print_matrix(m):
    for row in m:
        print(" ".join(row))


class NDMatrix:
    # TODO
    # transpose
    def __init__(self, data):
        self._validate_dimensions(data)
        self.data = data

    def __getitem__(self, key):
        if isinstance(key, tuple):
            element = self.data
            for k in key:
                if not isinstance(element, list):
                    raise IndexError(f"Index shape {key} does not match dimension {self.dim}.")
                element = element[k]
            return element
        else:
            return NDMatrix(self.data[key])

    def __setitem__(self, key, value):
        if isinstance(key, tuple):
            element = self.data
            for k in key[:-1]:
                if not isinstance(element, list):
                    raise IndexError(f"Index shape {key} does not match dimension {self.dim}.")
                element = element[k]
            element[key[-1]] = value
        else:
            self.data[key] = value

    def __repr__(self):
        return repr(self.data)

    def __str__(self):
        def format_list(lst):
            if isinstance(lst, list):
                return "[" + ", ".join(format_list(sub) if isinstance(sub, list) else str(sub) for sub in lst) + "]"
            return str(lst)

        return "[" + "\n ".join(format_list(row) for row in self.data) + "]"

    def _validate_dimensions(self, lst):
        if isinstance(lst, list) and lst and isinstance(lst[0], list):
            first_len = len(lst[0])
            for sublist in lst:
                if not isinstance(sublist, list) or len(sublist) != first_len:
                    raise ValueError(
                        "All sublists at each dimension must have the same size.")
                self._validate_dimensions(sublist)

    def in_bounds(self, *args):
        """Check if the given coordinates are within the bounds of the matrix.

        Args:
            *args: Variable length argument list representing the coordinates.

        Returns:
            bool: True if the coordinates are within bounds, False otherwise.
        """
        if len(args) != len(self.dim):
            raise ValueError("Number of coordinates does not match matrix dimensions.")

        for i, (coord, dim) in enumerate(zip(args, self.dim)):
            if not (0 <= coord < dim):
                return False
        return True

    def direct_neighbours(self, r: int, c: int) -> Generator[tuple[int, int]]:
        """
        Generate directly neighboring cell coordinates (excluding diagonals) for cell (r, c).

        Args:
            r (int): row index
            c (int): column index

        Yields:
            tuple(int, int): neighboring cell coordinates
        """
        if len(self.dim) != 2:
            raise ValueError("Matrix must be exactly 2D to have direct neighbors.")

        yield from self._neighbors(r, c, DIRS)

    def all_neighbours(self, r: int, c: int) -> Generator[tuple[int, int]]:
        """
        Generate all neighboring cell coordinates (including diagonals) for cell (r, c).

        Args:
            r (int): row index
            c (int): column index

        Yields:
            tuple(int, int): neighboring cell coordinates
        """
        if len(self.dim) != 2:
            raise ValueError("Matrix must be exactly 2D to have all neighbors.")

        yield from self._neighbors(r, c, DIRS8)

    def _neighbors(self, r, c, dirs):
        for dr, dc in dirs:
            if self.in_bounds(r+dr, c+dc):
                yield (r+dr, c+dc)

    def find(self, target):
        """
        Find the first occurrence of target and return its coordinates.
        """
        def _find(data, coordinates):
            if isinstance(data, list):
                for index, item in enumerate(data):
                    result = _find(item, coordinates + (index,))
                    if result is not None:
                        return result
            elif data == target:
                return coordinates

        result = _find(self.data, ())
        return result if result is not None else (-1,) * len(self.dim)

    @property
    def dim(self):
        def _dimensions(lst):
            if isinstance(lst, list) and lst:
                return [len(lst)] + _dimensions(lst[0])
            return []

        return tuple(_dimensions(self.data))


if __name__ == "__main__":
    l3d = [[[1, 1], [2, 2]],
           [[3, 3], [4, 4]]]
    m2d = NDMatrix(l3d[0])
    try:
        m2d = NDMatrix(l3d[1])
    except ValueError as e:
        assert True, "Should raise Error"

    try:
        m2d = NDMatrix(l3d[0])
    except ValueError as e:
        assert True, "Should raise Error"
    print(NDMatrix(l3d))
