# Maze Solver

This project is a maze generator and solver, visualized using Python's Tkinter library. It generates a random maze using a recursive backtracking algorithm and then solves it using a depth-first search algorithm. The entire process is animated, allowing you to see the maze being created and solved in real-time.

## Features

*   Random maze generation.
*   Animated maze solving.
*   Graphical visualization of the maze and the solving process.
*   Seedable randomness for reproducible mazes.

## How it Works

The project is built around a few key components:

*   **`Window`:** A wrapper around Python's Tkinter library to handle the drawing of the maze.
*   **`Cell`:** Represents a single cell in the maze. It keeps track of its walls and whether it has been visited.
*   **`Maze`:** The main class that orchestrates the maze generation and solving.

### Maze Generation

The maze is generated using a recursive backtracking algorithm. Starting from a given cell, it randomly chooses a neighboring cell that has not been visited yet. It removes the wall between the two cells and then moves to the new cell, repeating the process. If it gets stuck (i.e., there are no unvisited neighbors), it backtracks to the previous cell and tries a different path. This process continues until all cells have been visited, resulting in a perfect maze (a maze with no loops and a single path between any two cells).

### Maze Solving

The maze is solved using a depth-first search (DFS) algorithm. Starting from the entrance (top-left cell), it explores as far as possible along each branch before backtracking. It keeps track of the visited cells to avoid getting into loops. The path is drawn on the screen, and if a dead end is reached, the path is "undrawn" to show the backtracking. The algorithm stops when it reaches the exit (bottom-right cell).

## Requirements

*   Python 3
*   Tkinter: This is the standard GUI library for Python. It is included with most Python installations. If it's not installed, you can usually install it using your system's package manager. For example, on Debian-based systems (like Ubuntu), you can install it with:
    ```bash
    sudo apt-get install python3-tk
    ```
    On other systems, the package may be called `python-tk` or similar.

## How to Run

To run the project, simply execute the `main.py` file:
```bash
python3 main.py
```
A window will appear, and you will see the maze being generated and then solved.

## Project Structure

*   `main.py`: The entry point of the application. It creates the window and the maze.
*   `window.py`: A wrapper around the Tkinter library for drawing on the screen.
*   `cell.py`: Represents a single cell in the maze.
*   `maze.py`: The main class that handles the maze generation and solving logic.
*   `point.py`: A simple class to represent a point in 2D space.
*   `line.py`: A simple class to represent a line between two points.
*   `tests.py`: Unit tests for the project.
*   `.gitignore`: A file to tell Git which files to ignore.
*   `README.md`: This file.
