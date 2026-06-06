This project has been created as part of the 42 curriculum by erifflar, ndebavel

Description: 
    This project aims to generate a maze with customizable dimensions (width and height).
    It then calculates a path from the starting point to the exit and displays the result.
    The goal is to implement maze generation.

Instructions: 
    To compile the project, use:
    - `Make install` (for dependencies)
    - `Make run` (to run the project)
    - `Make lint` (may use on venv because mypy cannot be installed) (for norm and typing check)
    - `Make lint-strict` (for a strict version of lint)
    - `Make clean` (to clean the cache repository)

    You must have a `config.txt` or `.txt` file with the format in the structure file used with :
    ```
    python3 a_maze_ing.py <example.txt>
    ```
Resources: 
    After hearing about two algorithms from a classmate, we researched maze generation on Wikipedia:
    - https://en.wikipedia.org/wiki/Maze_generation_algorithm

    We then studied the DFS and BFS algorithms using YouTube videos:
    - https://www.youtube.com/watch?v=xlVX7dXLS64
    - https://www.youtube.com/watch?v=PMMc4VsIacU

    For ASCII printing, we found this reference:
    - https://www.lookuptables.com/text/extended-ascii-table

    For string formatting:
    - https://www.datacamp.com/fr/tutorial/python-string-format

    For module information:
    - https://blog.stephane-robert.info/docs/developper/programmation/python/modules/

    For TOML and wheel learning:
    - https://medium.com/@jonathan_b/building-a-python-wheel-with-pyproject-toml-bbab842e989a


Project_struct:
    ```
    .
    ├── mazegen
    │   ├── mazegen.py
    │   └── __init__.py
    ├── src
    │   ├── __init__.py
    │   ├── generator.py
    │   ├── model.py
    │   ├── output.py
    │   ├── print_maze.py
    │   ├── solver.py
    │   └── utils.py
    ├── a_maze_ing.py (main.py)
    ├── .gitignore
    ├── config.txt
    ├── Makefile
    ├── pyproject.toml
    └── README.md
    ```

Config File Format:
    The config file uses KEY=VALUE format:
        - `HEIGHT=int`
        - `WIDTH=int`
        - `ENTRY=(int, int)`
        - `EXIT=(int, int)`
        - `OUTPUT_FILE=<example.txt>`
        - `PERFECT=bool`
        - `SEED=int` (optional - if the SEED key is present, the same configuration will always generate the same maze)

Maze_algorythm_choice: 
    To generate the maze, we used the DFS (Depth-First Search) algorithm, which efficiently traverses all cells and 
    creates a complete maze.
    To find a path from the start to the exit, we used the BFS (Breadth-First Search) algorithm, 
    which explores all possibilities layer by layer and guarantees finding the shortest possible path.

Code_reusability:
    You can use `src` for a maze generator that generate a random maze with ASCII printing of 
    the maze and a function that outputs a file with the hexadecimal representation of the maze, 
    the start, end, and the fastest path solver.

Team_contributions:
    erifflar: visual representation, terminal display, animations, configuration parsing and user interaction
    ndebavel: maze generation logic, and solver implementation
    First we talk about how we can have a base maze that have all directions
    Second we put a maze algo named dfs that generate new maze and after that we start to test some visualisation
    Finally we made a simply bfs solver and a pacman animation
    


Strengths_and_improvements:
    What to improve
        - The structure and deletion of many if-elif-else statements
        - Having a more independent structure
    What is strong
        - The graphic part is strong
        - The algorithms used are clearly the best
        - Good parsing and error handling
Tools_used:
    Python3
    library (random, time, os , mypy)
    terminal

Advanced_features:
    - A pacman animation that look verycool (use bfs before)
