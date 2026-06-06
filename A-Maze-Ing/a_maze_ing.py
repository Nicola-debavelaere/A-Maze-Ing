from src.solver import bfs
from src.generator import MazeGenerator
from src.model import MazeState
from src.output import hexa_maze
from src.print_maze import MazeView
from src.utils import clear_screen, load_config
import time
import sys


def choice(
        maze_state: MazeState,
        maze_view: MazeView,
        maze_gen: MazeGenerator,
        choosen: int) -> None:
    """
    execute script depends on user input

    :param maze_state: main attributes
    :type maze_state: MazeState
    :param maze_view: animation and rendering class
    :type maze_view: MazeView
    :param maze_gen: generate maze
    :type maze_gen: MazeGenerator
    :param choosen: input of the user
    :type choosen: str
    """
    try:
        try:
            nbr = int(choosen)
        except TypeError:
            clear_screen()
            print("Error")
            quit()
        if nbr < 1 or nbr > 4:
            clear_screen()
            raise ValueError("input must be an integer beetwen 1 and 4")
        elif nbr == 1:
            clear_screen()
            maze_state._pathway = False
            maze_gen.random_maze()
            bfs(maze_state)
            hexa_maze(maze_state)
            maze_view.print_maze()
        elif nbr == 2:
            clear_screen()
            bfs(maze_state)
            try:
                hide_show = int(input(
                    "1. Find the exit\n2. "
                    "Keep the secret\n"
                    "3. START THE EASTER EGG\n"
                    "Choice: "))
            except ValueError:
                raise ValueError("Oops you typed a wrong choice")
            if hide_show < 1 or hide_show > 3:
                raise ValueError("Must be an integer beetwen 1 and 3")
            if hide_show == 1:
                maze_state._pathway = True
            elif hide_show == 2:
                maze_state._pathway = False
            elif hide_show == 3:
                maze_state._pathway = True
                maze_view.pacman_animation()
                maze_state._pacman = False
        elif nbr == 3:
            clear_screen()
            try:
                ft_or_wall = int(input(
                    "1. Change wall color\n2. "
                    "Change 42 color\nChoice: "))
            except ValueError:
                clear_screen()
                raise ValueError("Must be an integer beetwen 1 and 2")
            clear_screen()
            if ft_or_wall < 1 or ft_or_wall > 2:
                raise ValueError("Must be 1 or 2")
            if ft_or_wall == 1:
                print(
                    "Choose your color!\n\n"
                    "BLACK 30\n"
                    "RED 31\n"
                    "GREEN 32\n"
                    "YELLOW 33\n"
                    "BLUE 34\n"
                    "MAGENTA 35\n"
                    "CYAN 36\n"
                    "WHITE 37\n"
                    "BRIGHT_BLACK 90\n"
                    "BRIGHT_RED 91\n"
                    "BRIGHT_GREEN 92\n"
                    "BRIGHT_YELLOW 93\n"
                    "BRIGHT_BLUE 94\n"
                    "BRIGHT_MAGENTA 95\n"
                    "BRIGHT_CYAN 96\n"
                    "BRIGHT_WHITE 97\n"
                    "RESET 0\n")
                try:
                    maze_view._color_wall = int(input(
                        "What color do you choose?: "))
                except ValueError:
                    clear_screen()
                    raise ValueError("You typed wrong color")
                if (
                    maze_view._color_wall == 0
                    or (30 <= maze_view._color_wall <= 37)
                    or (90 <= maze_view._color_wall <= 97)
                ):
                    maze_view.print_maze()
                else:
                    raise ValueError(
                        "Oops you type wrong"
                        " color please contact staff")
            elif ft_or_wall == 2:
                print(
                    "Choose your color!\n\n"
                    "BLACK 30\n"
                    "RED 31\n"
                    "GREEN 32\n"
                    "YELLOW 33\n"
                    "BLUE 34\n"
                    "MAGENTA 35\n"
                    "CYAN 36\n"
                    "WHITE 37\n"
                    "BRIGHT_BLACK 90\n"
                    "BRIGHT_RED 91\n"
                    "BRIGHT_GREEN 92\n"
                    "BRIGHT_YELLOW 93\n"
                    "BRIGHT_BLUE 94\n"
                    "BRIGHT_MAGENTA 95\n"
                    "BRIGHT_CYAN 96\n"
                    "BRIGHT_WHITE 97\n"
                    "RESET 0\n")
                try:
                    maze_view._color_ft = int(input(
                        "What color do you choose?: "))
                except ValueError:
                    clear_screen()
                    raise ValueError("You typed a wrong color")
                if (
                    maze_view._color_ft == 0
                    or (30 <= maze_view._color_ft <= 37)
                    or (90 <= maze_view._color_ft <= 97)
                ):
                    maze_view.print_maze()
                else:
                    raise ValueError(
                        "Oops you type wrong"
                        " color please contact staff")
        elif nbr == 4:
            quit()
        ask_choice(maze_view, maze_state, maze_gen)
    except ValueError as e:
        print(f"Error : {e}")
    except Exception as e:
        print(f"Oops an error occured. please retry again... : {e}")


def ask_choice(
        maze_view: MazeView,
        maze_state: MazeState,
        maze_gen: MazeGenerator) -> None:
    """
    Ask a choice to the user
    :param maze_view: animation and rendering class
    :type maze_view: MazeView
    :param maze_state: main attributes
    :type maze_state: MazeState
    :param maze_gen: generate a maze
    :type maze_gen: MazeGenerator
    """
    try:
        all_possible_choice = [
                "Re-generate a new maze",
                "Show/Hide path from entry to exit",
                "Rotate maze colors",
                "Quit"
                ]
        maze_view.print_maze()
        print("\n=== The A-Maze-Ing Amazing ===\n")
        for i in range(len(all_possible_choice)):
            print(f"{i + 1}. {all_possible_choice[i]}")
        choice(maze_state, maze_view, maze_gen, int(input("Choice? (1-4): ")))
    except ValueError:
        clear_screen()
        print("Oops you typed wrong number")
        quit()


def main() -> None:
    """
    Use our methods to create maze find the path,
    beetwen start and exit, and ask choice to the user
    """
    try:
        if len(sys.argv) == 2:
            data = load_config(sys.argv[1])
        else:
            raise TypeError("You need to put a config"
                            " file with :\nHEIGHT=?\nWIDTH=?\n"
                            "ENTRY=?\nEXIT=?\nOUTPUT_FILE=?\nPERFECT=?")
        # data contient: height, width, entry, end, output_file, perfect, seed
        base_maze = MazeState(
            data[0], data[1], data[2], data[3], data[4], data[5], data[6])
        maze_view = MazeView(base_maze)
        create_maze = MazeGenerator(base_maze, maze_view)
        # Initial generation
        create_maze.random_maze()
        bfs(base_maze)
        maze_view.print_maze()
        hexa_maze(base_maze)
        # Lancer la boucle du menu avec tous les objets nécessaires
        ask_choice(maze_view, base_maze, create_maze)
    except (KeyboardInterrupt, EOFError):
        try:
            clear_screen()
            for e in ("Exiting the program"):
                print(e, end="", flush=True)
                time.sleep(0.05)
            for e in ("..."):
                print(e, end="", flush=True)
                time.sleep(0.55)
        except KeyboardInterrupt:
            clear_screen()
            print("SERIOUSLY ? ", end="")
            quit()
    except ValueError as e:
        print(f"Oops you typed: {e} ")
    except FileNotFoundError:
        print("File config not found")
    except PermissionError:
        print("No permission for read")
    except Exception as e:
        print(f"Error : {e}")


if __name__ == "__main__":
    main()
