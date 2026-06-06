import random
import secrets
from typing import Optional, List, Tuple, Dict
import os


class MazeGenerator:
    """
    A class used, to generate new maze with differents methods
    """
    def __init__(
        self,
        length: int,
        width: int,
        perfect: bool,
        start: tuple[int, int],
        end: tuple[int, int],
        output_file: str,
        seed: Optional[int] = None
    ) -> None:
        """
        Initialize Maze with valid parameters.

        :param self: accesss to class attribute
        :param length: maze lenght
        :type length: int
        :param width: maze width
        :type width: int
        :param perfect: perfect if True False if it s not
        :type perfect: bool
        :param start: coordinate of the start
        :type start: tuple[int, int]
        :param end: coordinate of end
        :type end: tuple[int, int]
        :param output_file: file where we write the maze in hexadecimal
        :type output_file: str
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

            if seed is not None:
                if not isinstance(seed, int):
                    raise TypeError(
                        "Seed must be an integer or None, "
                        f"got {type(seed).__name__}")
                if seed < 0:
                    raise ValueError(f"Seed can't be negative, got {seed}")
            self._seed = seed

            self._path: List[Tuple[int, int]] = []

            self._perfect = perfect

            if not isinstance(output_file, str):
                raise TypeError("Warning the output file must be a str")
            if not (".txt" in output_file) or not output_file.endswith(".txt"):
                raise TypeError("The file must be a .txt")
            self._output_file = output_file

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

            self._maze = [[
                {"N": True, "E": True, "S": True, "W": True, "42": False}
                for y in range(length)]
                for x in range(width)]
            self._pathway = False
        except Exception as e:
            clear_screen()
            print(f"Error: {e}")
            quit()

    def init_seed(self, seed: Optional[int] = None) -> int:
        """
        Block seed if user gave one, or randomly gave if no one entered.

        :param self: access to class atribute
        :param seed: int or None used, to block random
        :type seed: Optional[int]
        :return: return the seed
        :rtype: int
        """
        if seed is None:
            seed = secrets.randbits(32)

        random.seed(seed)
        return int(seed)

    def four(self, y: int, x: int, mid_y: int, mid_x: int) -> bool:
        """
        Put value True to all cells which belong to the "2" of the"42" logo

        :param self: access to class attibute
        :param y: ligne value
        :type y: int
        :param x: column value
        :type x: int
        :param mid_y: mid of width
        :type mid_y: int
        :param mid_x: mid of height
        :type mid_x: int
        :return: True if the cell belong to the 4 of 42 else if it not
        :rtype: bool
        """""
        if (y, x) == (mid_y - 2, mid_x - 3):
            return True
        if (y, x) == (mid_y - 1, mid_x - 3):
            return True
        if (y, x) == (mid_y, mid_x - 3):
            return True
        if (y, x) == (mid_y, mid_x - 2):
            return True
        if (y, x) == (mid_y, mid_x - 1):
            return True
        if (y, x) == (mid_y + 1, mid_x - 1):
            return True
        if (y, x) == (mid_y + 2, mid_x - 1):
            return True
        return False

    def two(self, y: int, x: int, mid_y: int, mid_x: int) -> bool:
        """
        Put value True to all cells which belong to the "2" of the"42" logo

        :param self: access to class attibute
        :param y: ligne value
        :type y: int
        :param x: column value
        :type x: int
        :param mid_y: mid of width
        :type mid_y: int
        :param mid_x: mid of height
        :type mid_x: int
        :return: True if the cell belong to the 2 of 42 else if it not
        :rtype: bool
        """""
        if (y, x) == (mid_y - 2, mid_x + 1):
            return True
        if (y, x) == (mid_y - 2, mid_x + 2):
            return True
        if (y, x) == (mid_y - 2, mid_x + 3):
            return True
        if (y, x) == (mid_y - 1, mid_x + 3):
            return True
        if (y, x) == (mid_y, mid_x + 3):
            return True
        if (y, x) == (mid_y, mid_x + 2):
            return True
        if (y, x) == (mid_y, mid_x + 1):
            return True
        if (y, x) == (mid_y + 1, mid_x + 1):
            return True
        if (y, x) == (mid_y + 2, mid_x + 1):
            return True
        if (y, x) == (mid_y + 2, mid_x + 2):
            return True
        if (y, x) == (mid_y + 2, mid_x + 3):
            return True
        return False

    def update_maze(
            self
            ) -> tuple[list[list[dict[str, bool]]], list[list[bool]]]:
        """
        Update the maze to have a maze with 42 flag when we are in 42 cell
        and visited list of list that represents cells
        and make it True when we are in 42 cell
        :param self: access to class atribute
        :return: Update maze and the 42 cells that are True
        :rtype: tuple[list[list[dict[str, bool]]], list[list[bool]]]
        """""
        mid_x = self._length // 2
        mid_y = self._width // 2
        visited = [[
            False for _ in range(self._length)
            ] for _ in range(self._width)]
        for y in range(self._width):
            for x in range(self._length):
                if self._length >= 9 and self._width >= 6:
                    if (
                        self.four(y, x, mid_y, mid_x)
                        or self.two(y, x, mid_y, mid_x)
                    ):
                        self._maze[y][x]["42"] = True
                        visited[y][x] = True
        return self._maze, visited

    def random_maze(self) -> list[list[dict[str, bool]]]:
        """
        Create a new random maze stuck the seed if
        and call algo dfs on all non-visited cells
        :param self: access to class attribute
        :return: A randomn Maze
        :rtype: list[list[dict[str, bool]]]
        """""
        self._maze = [
            [
                {"N": True, "E": True, "S": True, "W": True, "42": False}
                for x in range(self._length)
            ]
            for y in range(self._width)
        ]
        self._maze, visited = self.update_maze()
        random.seed(self._seed)
        direction = [
            ("N", -1, 0, "S"),
            ("E", 0, 1, "W"),
            ("S", 1, 0, "N"),
            ("W", 0, -1, "E")
        ]

        def algo_dfs(y: int, x: int) -> None:
            """
            Breaks cells walls and her opposite cell wall randomly,
            and put their value to False.
            :param y: ligne value
            :type y: int
            :param x: column value
            :type x: int
            """
            visited[y][x] = True
            local_direction = direction.copy()
            random.shuffle(local_direction)
            for di, dy, dx, opposite in local_direction:
                new_y = y + dy
                new_x = x + dx
                if (
                    0 <= new_y < self._width
                    and 0 <= new_x < self._length
                    and not visited[new_y][new_x]
                    and not self._maze[new_y][new_x]["42"]
                ):
                    self._maze[y][x][di] = False
                    self._maze[new_y][new_x][opposite] = False
                    algo_dfs(new_y, new_x)
        for y in range(self._width):
            for x in range(self._length):
                if not self._maze[y][x]["42"] and not visited[y][x]:
                    algo_dfs(y, x)
        if not self._perfect:
            self.__make_imperfect()
        return self._maze

    def __make_imperfect(self) -> None:
        """
        Break walls to create new paths
        :param self: access to class attribute
        """
        numb_wall_break = int(self._length * self._width * 0.1)
        opposite = {"N": "S", "S": "N", "E": "W", "W": "E"}
        for i in range(numb_wall_break):
            y = random.randint(0, self._width - 1)
            x = random.randint(0, self._length - 1)
            if (
                self._maze[y][x]["42"]
            ):
                continue
            walls = [
                w for w in ["N", "E", "S", "W"] if self._maze[y][x][w]]
            if not walls:
                continue
            wall = random.choice(walls)

            if wall == "N":
                new_y = y - 1
                new_x = x
            elif wall == "E":
                new_y = y
                new_x = x + 1
            elif wall == "S":
                new_y = y + 1
                new_x = x
            elif wall == "W":
                new_y = y
                new_x = x - 1
            if not (0 <= new_y < self._width
                    and 0 <= new_x < self._length):
                continue
            if (
                self._maze[y][x]["42"]
                or self._maze[new_y][new_x]["42"]
            ):
                continue
            # TOP
            if (
                y - 1 >= 0
                and (
                    self._maze[y - 1][x]["E"]
                    or self._maze[y - 1][x]["W"])
                and not self._maze[y - 1][x]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # TOP LEFT
            elif (
                y - 1 >= 0
                and x - 1 >= 0
                and (
                    self._maze[y - 1][x - 1]["S"]
                    or self._maze[y - 1][x - 1]["E"])
                and not self._maze[y - 1][x - 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # TOP RIGHT
            elif (
                y - 1 >= 0
                and x + 1 <= self._length - 1
                and (
                    self._maze[y - 1][x + 1]["S"]
                    or self._maze[y - 1][x + 1]["W"])
                and not self._maze[y - 1][x + 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # LEFT
            elif (
                x - 1 >= 0
                and (
                    self._maze[y][x - 1]["N"]
                    or self._maze[y][x - 1]["S"])
                and not self._maze[y][x - 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # RIGHT
            elif (
                x + 1 <= self._length - 1
                and (
                    self._maze[y][x + 1]["N"]
                    or self._maze[y][x + 1]["S"])
                and not self._maze[y][x + 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM
            elif (
                y + 1 <= self._width - 1
                and (
                    self._maze[y + 1][x]["E"]
                    or self._maze[y + 1][x]["W"])
                and not self._maze[y + 1][x]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM LEFT
            elif (
                y + 1 <= self._width - 1
                and x - 1 >= 0
                and (
                    self._maze[y + 1][x - 1]["N"]
                    or self._maze[y + 1][x - 1]["E"])
                and not self._maze[y + 1][x - 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM RIGHT
            elif (
                y + 1 <= self._width - 1
                and x + 1 <= self._length - 1
                and (
                    self._maze[y + 1][x + 1]["N"]
                    or self._maze[y + 1][x + 1]["W"])
                and not self._maze[y + 1][x + 1]["42"]
            ):
                self._maze[y][x][wall] = False
                self._maze[new_y][new_x][opposite[wall]] = False

    def bfs(self) -> List[List[Dict[str, bool]]]:
        """
        Find the shortest path between start and exit
        :param self: access to class attribute
        :return: the maze
        :rtype: List[List[Dict[str, bool]]]
        """
        visited = [
            [False for _ in range(self._length)]
            for _ in range(self._width)]
        queue = []
        parent: Dict[Tuple[int, int], Tuple[int, int]] = {}
        path = []
        queue.append((self._start[0], self._start[1]))
        while queue:
            y, x = queue.pop(0)
            if y == self._end[0] and x == self._end[1]:
                while (y, x) != self._start:
                    path.append((y, x))
                    y, x = parent[(y, x)]
                path.append((self._start[0], self._start[1]))
                path.reverse()
                break
            if not visited[y][x]:
                visited[y][x] = True
                for wall in self._maze[y][x]:
                    if "42" in wall:
                        continue
                    elif not self._maze[y][x][wall]:
                        if wall == "N" and y > 0:
                            if not visited[y - 1][x]:
                                queue.append((y - 1, x))
                                parent[(y - 1, x)] = (y, x)
                        elif wall == "E":
                            if not visited[y][x + 1]:
                                queue.append((y, x + 1))
                                parent[(y, x + 1)] = (y, x)
                        elif wall == "S":
                            if not visited[y + 1][x]:
                                queue.append((y + 1, x))
                                parent[(y + 1, x)] = (y, x)
                        elif wall == "W":
                            if not visited[y][x - 1]:
                                queue.append((y, x - 1))
                                parent[(y, x - 1)] = (y, x)
        self._path = path
        return self._maze


def clear_screen() -> None:
    """
    Clear the terminal
    """
    os.system("clear")


def hexa_maze(maze_state: MazeGenerator) -> None:
    """
    Print the maze in hexa in .txt file
    :param maze_state: main attributes
    :type maze_state: MazeGenerator
    """
    cell_value = 0
    try:
        with open(maze_state._output_file, "w") as f:
            for line in maze_state._maze:
                for cell in line:
                    if cell["N"]:
                        cell_value += 1
                    if cell["E"]:
                        cell_value += 2
                    if cell["S"]:
                        cell_value += 4
                    if cell["W"]:
                        cell_value += 8
                    cell_value_hexa = format(cell_value, "X")
                    f.write(cell_value_hexa)
                    cell_value = 0
                f.write("\n")
            f.write("\n")
            f.write(f"{maze_state._start[0]},{maze_state._start[1]}")
            f.write("\n")
            f.write(f"{maze_state._end[0]},{maze_state._end[1]}")
            f.write("\n")
            if len(maze_state._path) > 0:
                y, x = maze_state._path[0]
                visited = [[
                    False for _ in range(maze_state._length)
                    ] for _ in range(maze_state._width)]
                visited[y][x] = True
                while (y, x) != maze_state._end:
                    if (y, x) in maze_state._path:
                        if (
                            y - 1 >= 0
                            and (y - 1, x) in maze_state._path
                            and not maze_state._maze[y][x]["N"]
                            and not visited[y - 1][x]
                        ):
                            f.write("N")
                            y = y - 1
                            visited[y][x] = True
                        elif (
                            x + 1 < maze_state._length
                            and (y, x + 1) in maze_state._path
                            and not maze_state._maze[y][x]["E"]
                            and not visited[y][x + 1]
                        ):
                            f.write("E")
                            x = x + 1
                            visited[y][x] = True
                        elif (
                            y + 1 < maze_state._width
                            and (y + 1, x) in maze_state._path
                            and not maze_state._maze[y][x]["S"]
                            and not visited[y + 1][x]
                        ):
                            f.write("S")
                            y = y + 1
                            visited[y][x] = True
                        elif (
                            x - 1 >= 0
                            and (y, x - 1) in maze_state._path
                            and not maze_state._maze[y][x]["W"]
                            and not visited[y][x - 1]
                        ):
                            f.write("W")
                            x = x - 1
                            visited[y][x] = True
    except PermissionError:
        print("No permission for output file")
        quit
    except Exception as e:
        print(e)


if __name__ == "__main__":
    try:
        test = MazeGenerator(30, 10, True, (0, 0), (9, 29), "maze.txt", 42)
        test.random_maze()
        test.bfs()
        hexa_maze(test)
    except Exception as e:
        print(e)
