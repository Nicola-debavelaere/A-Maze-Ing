First you have to download module using :
    with wheel
        - pip install dist/mazegen-1.0.0-py3-none-any.whl

To use the main program, you have to set a
MazeGenerator with his attributes
examples:
>>> my_maze = MazeGenerator(
    int(min value : 2), # the lenght
    int(min value : 2), # the width
    bool(True or False) #flag to make an imperfect maze when is True
    tuple(int, int), #START the coordinate must be in the maze (y, x)
    tuple(int, int), #EXIT the coordinate must be in the maze (y, x)
    str(<example.txt>), #name outputfile
    int | None(use a seed if you want the same maze) # seed optionnal
                                )
Now you have a simply maze that is full for wall
After you create your maze object
You method you can use on
examples:
>>> my_maze.random_maze() # generate a real maze randomly depend on
    seed and if you pass perfect or not
        [[cell({'N': True, 'E': True, ...}), cell(...)], ....]
>>> my_maze.bfs() # A solver algo you can use to
    get the path in the attributs path of the
    object or in the output file
        [(0, 0), (0, 1), ...]
>>> hexa_maze(my_maze)
    create an output file with an hexa render adn the solution if exec
Here a simple main you can copy past for examples :
if __name__ == "__main__":
    try:
        test = MazeGenerator(30, 10, None, (0, 0), (9, 29), "maze.txt", 42)
        test.random_maze()
        test.bfs()
        hexa_maze(test)
    except Exception as e:
        print(e)
Notice that we don't have any print ascii rendering.
You may have to create your own if needed