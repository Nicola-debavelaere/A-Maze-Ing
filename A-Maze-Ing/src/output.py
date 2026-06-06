from src.model import MazeState


def hexa_maze(maze_state: MazeState) -> None:
    """
    Print the maze in hexa in .txt file

    :param maze_state: main attributes
    :type maze_state: MazeState
    """""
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
