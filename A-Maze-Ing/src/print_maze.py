import time
from typing import List, Dict
from src.model import MazeState
from src.utils import clear_screen


class MazeView:
    """
    A class that print the maze
    """
    def __init__(self, maze_state: MazeState) -> None:
        """
        Initialize parameters

        :param self: access to the class attribute
        :param maze_state: main attributes
        :type maze_state: MazeState
        """
        self._color_wall = 0
        self._color_ft = 0
        self.__annotations__char_pacman = "ᗧ"
        self.state = maze_state

    def print_maze(self) -> List[List[Dict[str, bool]]]:
        """
        Print_maze in terminal

        :param self: access to class attribute
        :return: a maze
        :rtype: List[List[Dict[str, bool]]]
        """""
        try:
            clear_screen()

            def wall(s: str) -> str:
                return f"\033[{self._color_wall}m{s}\033[0m"

            def floor(s: str) -> str:
                return f"\033[{self._color_ft}m{s}\033[0m"

            line = wall("╔")
            for x in range(self.state._length - 1):
                line += wall("═══")
                if not self.state._maze[0][x]["E"]:
                    line += wall("═")
                else:
                    line += wall("╦")
            line += wall("═══╗")
            print(line)

            for y in range(self.state._width):
                line = wall("║")
                for x in range(self.state._length):
                    pos_pacman = (self.state._pos_pacman[0],
                                  self.state._pos_pacman[1])
                    if (
                        (y, x) == (pos_pacman)
                        and not (pos_pacman) == self.state._start
                        and self.state._pacman
                    ):
                        line += floor(f" {self.__annotations__char_pacman} ")
                    elif (y, x) == self.state._start:
                        if self.state._maze[y][x]["42"]:
                            clear_screen()
                            raise ValueError("The start is in the 42")
                        line += floor(" S ")
                    elif (y, x) == self.state._end:
                        if self.state._maze[y][x]["42"]:
                            clear_screen()
                            raise ValueError("The end is in the 42")
                        line += floor(" E ")
                    elif self.state._maze[y][x].get("42", False):
                        line += floor("███")
                    elif (
                        (y, x) in self.state._path
                        and self.state._pathway is True
                    ):
                        line += floor(" ● ")
                    else:
                        line += "   "
                    line += wall("║") if self.state._maze[y][x]["E"] else " "
                print(line)
                if y < self.state._width - 1:
                    if not self.state._maze[y][0]['S']:
                        line = wall("║")
                    else:
                        line = wall("╠")
                    for x in range(self.state._length):
                        if self.state._maze[y][x]["S"]:
                            line += wall("═══")
                        else:
                            line += "   "
                        if x < self.state._length - 1:
                            if (
                                not self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("◯")
                            elif (
                                not self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╦")
                            elif (
                                self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╬")
                            elif (
                                self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╩")
                            elif (
                                not self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╔")
                            elif (
                                not self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and not self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╗")
                            elif (
                                self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╠")
                            elif (
                                self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and not self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("║")
                            elif (
                                not self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("═")
                            elif (
                                self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and not self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╝")
                            elif (
                                self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╚")
                            elif (
                                self.state._maze[y][x]["E"]
                                and self.state._maze[y][x]["S"]
                                and self.state._maze[y + 1][x]["E"]
                                and not self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall("╣")
                            elif (
                                not self.state._maze[y][x]["E"]
                                and not self.state._maze[y][x]["S"]
                                and not self.state._maze[y + 1][x]["E"]
                                and not self.state._maze[y][x + 1]["S"]
                            ):
                                line += wall(" ")
                            else:
                                line += wall("◯")
                        else:
                            if not self.state._maze[y][x]["S"]:
                                line += wall("║")
                            else:
                                line += wall("╣")
                    print(line)
                else:
                    line = wall("╚")
                    for x in range(self.state._length - 1):
                        line += (
                            wall("═══")
                            if self.state._maze[y][x]["S"]
                            else "   ")
                        if not self.state._maze[y][x]["E"]:
                            line += wall("═")
                        else:
                            line += wall("╩")
                    line += wall("═══╝")
                    print(line)
            if self.state._length < 9 or self.state._width < 6:
                print("Not enough place for 42")
            return self.state._maze
        except ValueError as e:
            clear_screen()
            print(f"Error: {e}")
            quit()

    def pacman_animation(self) -> None:
        self.state._pacman = True
        if not self.state._path:
            return
        while self.state._path:
            py, px = self.state._path[0]
            clear_screen()
            self.state._pos_pacman = [py, px]
            if len(self.state._path) > 1:
                if self.state._path[1] == (py - 1, px):
                    self.__annotations__char_pacman = "ᗢ"
                elif self.state._path[1] == (py, px + 1):
                    self.__annotations__char_pacman = "ᗧ"
                elif self.state._path[1] == (py + 1, px):
                    self.__annotations__char_pacman = "ᗣ"
                elif self.state._path[1] == (py, px - 1):
                    self.__annotations__char_pacman = "ᗤ"
            self.print_maze()
            time.sleep(0.1)
            self.__annotations__char_pacman = "◯"
            self.print_maze()
            time.sleep(0.1)
            self.state._path.pop(0)
