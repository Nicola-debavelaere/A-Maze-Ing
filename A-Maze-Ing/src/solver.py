from typing import List, Dict, Tuple
from src.model import MazeState


def bfs(maze_state: MazeState) -> List[List[Dict[str, bool]]]:
    """
    Find the shortest path between start and exit

    :param maze_state: main attributes
    :type maze_state: MazeState
    :return: the maze
    :rtype: List[List[Dict[str, bool]]]
    """
    visited = [[False for _ in range(maze_state._length)]
               for _ in range(maze_state._width)]
    queue = []
    parent: Dict[Tuple[int, int], Tuple[int, int]] = {}
    path = []
    queue.append((maze_state._start[0], maze_state._start[1]))
    while queue:
        y, x = queue.pop(0)
        if y == maze_state._end[0] and x == maze_state._end[1]:
            while (y, x) != maze_state._start:
                path.append((y, x))
                y, x = parent[(y, x)]
            path.append((maze_state._start[0], maze_state._start[1]))
            path.reverse()
            break
        if not visited[y][x]:
            visited[y][x] = True
            for wall in maze_state._maze[y][x]:
                if "42" in wall:
                    continue
                elif not maze_state._maze[y][x][wall]:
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
    maze_state._path = path
    return maze_state._maze
