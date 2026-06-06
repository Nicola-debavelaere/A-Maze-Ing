from typing import Tuple, Optional, List
from src.utils import clear_screen


class MazeState:
    """
    A classe used to transfer data to other classes
    """
    def __init__(
            self,
            length: int,
            width: int,
            start: Tuple[int, int],
            end: Tuple[int, int],
            output_file: str,
            perfect: bool,
            seed: Optional[int] = None
            ):
        """
        Initialize Maze with valid parameters.

        :param self: access to class attribute
        :param length: maze lenght
        :type length: int
        :param width: maze width
        :type width: int
        :param start: coordinate of the start
        :type start: Tuple[int, int]
        :param end: coordinate of the end
        :type end: Tuple[int, int]
        :param output_file: file where we write the maze in hexadecimal
        :type output_file: str
        :param perfect: perfect if True False if it s not
        :type perfect: bool
        :param seed: int or None used to block random
        :type seed: Optional[int]
        """
        try:
            if not isinstance(length, int):
                raise TypeError(
                    f"Length must be an integer, got {type(length).__name__}")
            if length <= 0:
                raise ValueError(
                    f"Length must be positive, got {length}")
            self._length = length

            if not isinstance(width, int):
                raise TypeError(
                    f"Width must be an integer, got {type(width).__name__}")
            if width <= 0:
                raise ValueError(f"Width must be positive, got {width}")
            self._width = width

            if not isinstance(start, tuple):
                raise TypeError(
                    f"Start must be a tuple, got {type(start).__name__}")
            if len(start) != 2:
                raise ValueError(
                    f"Start must have 2 coordinates, got {len(start)}")
            if not all(isinstance(x, int) for x in start):
                raise TypeError("Start coordinates must be integers")
            if start[0] < 0 or start[0] >= width:
                raise ValueError(
                    f"Start Y coordinate {start[0]} is out [0, {width-1}]")
            if start[1] < 0 or start[1] >= length:
                raise ValueError(
                    f"Start X coordinate {start[1]} is out [0, {length-1}]")
            self._start = start

            if not isinstance(end, tuple):
                raise TypeError(
                    f"End must be a tuple, got {type(end).__name__}")
            if len(end) != 2:
                raise ValueError(
                    f"End must have 2 coordinates, got {len(end)}")
            if not all(isinstance(x, int) for x in end):
                raise TypeError("End coordinates must be integers")
            if end[0] < 0 or end[0] >= width:
                raise ValueError(
                    f"End Y coordinate {end[0]} is out [0, {width-1}]")
            if end[1] < 0 or end[1] >= length:
                raise ValueError(
                    f"End X coordinate {end[1]} is out [0, {length-1}]")
            if start == end:
                raise ValueError(f"Start and end cannot be the same: {start}")
            self._end = end

            if seed is not None:
                if not isinstance(seed, int):
                    raise TypeError(
                        "Seed must be an integer or None, "
                        f"got {type(seed).__name__}")
                if seed < 0:
                    raise ValueError(f"Seed can't be negative, got {seed}")
            self._seed = seed

            self._path: List[Tuple[int, int]] = []

            self._pathway = False

            self._pacman = False

            self._perfect = perfect

            if not isinstance(output_file, str):
                raise TypeError("Warning the output file must be a str")
            if not (".txt" in output_file) or not output_file.endswith(".txt"):
                raise TypeError("The file must be a .txt")
            self._output_file = output_file

            self._pos_pacman = [start[0], start[1]]

            self._maze = [[
                {"N": True, "E": True, "S": True, "W": True, "42": False}
                for y in range(length)]
                for x in range(width)]

        except Exception as e:
            clear_screen()
            print(f"Error: {e}")
            quit()
