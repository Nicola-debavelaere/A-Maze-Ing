import random
import secrets
from typing import Optional, List, Dict, Tuple
import time
from src.model import MazeState
from src.print_maze import MazeView


class MazeGenerator:
    """
    A class used, to generate new maze with differents methods
    """
    def __init__(self, maze_state: MazeState, maze_view: MazeView) -> None:
        """
        Docstring for __init__
        :param self: accesss to class attribute
        :param maze_state: used to init the main attributes of maze
        :type maze_state: MazeState
        :param maze_view: used to print the maze and print somes animations
        :type maze_view: MazeView
        """
        self.state = maze_state
        self.view = maze_view

    def init_seed(self, seed: Optional[int] = None) -> int:
        """
        Block seed if user gave one, or randomly gave if no one entered.
        :param self: access to class attribute
        :param seed: int or None used, to block random
        :type seed: Optional[int]
        :return: the seed
        :rtype: int
        """
        if seed is None:
            seed = secrets.randbits(32)

        random.seed(seed)
        return int(seed)

    def four(self, y: int, x: int, mid_y: int, mid_x: int) -> bool:
        """
        Put value True to all cells which belong to the "2" of the"42" logo
        :param self: access to class attribute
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
            ) -> Tuple[List[List[Dict[str, bool]]], List[List[bool]]]:
        """
        Update the maze to have a maze with 42 flag when we are in 42 cell
        and visited list of list that represents cells
        and make it True when we are in 42 cell
        :param self: access to class attribute
        :return: Update maze and the 42 cells that are True
        :rtype: tuple[list[list[dict[str, bool]]], list[list[bool]]]
        """""
        mid_x = self.state._length // 2
        mid_y = self.state._width // 2
        visited = [[
            False for _ in range(self.state._length)
            ] for _ in range(self.state._width)]
        for y in range(self.state._width):
            for x in range(self.state._length):
                if self.state._length >= 9 and self.state._width >= 6:
                    if (
                        self.four(y, x, mid_y, mid_x)
                        or self.two(y, x, mid_y, mid_x)
                    ):
                        self.state._maze[y][x]["42"] = True
                        visited[y][x] = True
        return self.state._maze, visited

    def random_maze(self) -> List[List[Dict[str, bool]]]:
        """
        Create a new random maze, stuck the seed if
        gave by user and call algo dfs on all non-visited cells
        :param self: access to class attribute
        :return: A random maze
        :rtype: List[List[Dict[str, bool]]]
        """""
        self.state._maze = [
            [
                {"N": True, "E": True, "S": True, "W": True, "42": False}
                for x in range(self.state._length)
            ]
            for y in range(self.state._width)
        ]
        self.state._maze, visited = self.update_maze()
        random.seed(self.state._seed)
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
            self.view.print_maze()
            time.sleep(0.01)
            visited[y][x] = True
            local_direction = direction.copy()
            random.shuffle(local_direction)
            for di, dy, dx, opposite in local_direction:
                new_y = y + dy
                new_x = x + dx
                if (
                    0 <= new_y < self.state._width
                    and 0 <= new_x < self.state._length
                    and not visited[new_y][new_x]
                    and not self.state._maze[new_y][new_x]["42"]
                ):
                    self.state._maze[y][x][di] = False
                    self.state._maze[new_y][new_x][opposite] = False
                    algo_dfs(new_y, new_x)
        for y in range(self.state._width):
            for x in range(self.state._length):
                if not self.state._maze[y][x]["42"] and not visited[y][x]:
                    algo_dfs(y, x)
        if not self.state._perfect:
            self.__make_imperfect()
        return self.state._maze

    def __make_imperfect(self) -> None:
        """
        Break walls to create new paths
        :param self: access to class attribute
        """
        numb_wall_break = int(self.state._length * self.state._width * 0.1)
        opposite = {"N": "S", "S": "N", "E": "W", "W": "E"}
        for i in range(numb_wall_break):
            y = random.randint(0, self.state._width - 1)
            x = random.randint(0, self.state._length - 1)
            if (
                self.state._maze[y][x]["42"]
            ):
                continue
            walls = [
                w for w in ["N", "E", "S", "W"] if self.state._maze[y][x][w]]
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
            if not (0 <= new_y < self.state._width
                    and 0 <= new_x < self.state._length):
                continue
            if (
                self.state._maze[y][x]["42"]
                or self.state._maze[new_y][new_x]["42"]
            ):
                continue
            # TOP
            if (
                y - 1 >= 0
                and (
                    self.state._maze[y - 1][x]["E"]
                    or self.state._maze[y - 1][x]["W"])
                and not self.state._maze[y - 1][x]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # TOP LEFT
            elif (
                y - 1 >= 0
                and x - 1 >= 0
                and (
                    self.state._maze[y - 1][x - 1]["S"]
                    or self.state._maze[y - 1][x - 1]["E"])
                and not self.state._maze[y - 1][x - 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # TOP RIGHT
            elif (
                y - 1 >= 0
                and x + 1 <= self.state._length - 1
                and (
                    self.state._maze[y - 1][x + 1]["S"]
                    or self.state._maze[y - 1][x + 1]["W"])
                and not self.state._maze[y - 1][x + 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # LEFT
            elif (
                x - 1 >= 0
                and (
                    self.state._maze[y][x - 1]["N"]
                    or self.state._maze[y][x - 1]["S"])
                and not self.state._maze[y][x - 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # RIGHT
            elif (
                x + 1 <= self.state._length - 1
                and (
                    self.state._maze[y][x + 1]["N"]
                    or self.state._maze[y][x + 1]["S"])
                and not self.state._maze[y][x + 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM
            elif (
                y + 1 <= self.state._width - 1
                and (
                    self.state._maze[y + 1][x]["E"]
                    or self.state._maze[y + 1][x]["W"])
                and not self.state._maze[y + 1][x]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM LEFT
            elif (
                y + 1 <= self.state._width - 1
                and x - 1 >= 0
                and (
                    self.state._maze[y + 1][x - 1]["N"]
                    or self.state._maze[y + 1][x - 1]["E"])
                and not self.state._maze[y + 1][x - 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
            # BOTTOM RIGHT
            elif (
                y + 1 <= self.state._width - 1
                and x + 1 <= self.state._length - 1
                and (
                    self.state._maze[y + 1][x + 1]["N"]
                    or self.state._maze[y + 1][x + 1]["W"])
                and not self.state._maze[y + 1][x + 1]["42"]
            ):
                self.state._maze[y][x][wall] = False
                self.state._maze[new_y][new_x][opposite[wall]] = False
