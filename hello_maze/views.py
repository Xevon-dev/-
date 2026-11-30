import json

from django.shortcuts import render
from django.urls import reverse

from . import maze


def new_maze(request, w, h):
    m = maze.Maze((h, w), maze.MazePosition(0, 0), maze.MazePosition(h - 1, w - 1))
    grid = m.render_2()
    return render(request, "hello_maze/maze.html", {
        "grid": grid,
        "grid_json": json.dumps(grid),
        "message": "",
        "solved": False,
        "new_maze_url": reverse("hello_maze_new", args=[w, h]),
    })


def solve(request):
    grid = json.loads(request.GET["grid"])
    start = maze.MazePosition(0, 0)
    end = maze.MazePosition(len(grid) - 1, len(grid[0]) - 1)
    m = maze.Maze((len(grid), len(grid[0])), start, end)
    m.grid = [[maze.CellState(cell) for cell in row] for row in grid]

    finish_node = m.solve()
    if finish_node:
        m.draw_path(finish_node)
        message = "Маршрут знайдено!"
    else:
        message = "Шляху до виходу немає."
    grid = m.render_2()
    return render(request, "hello_maze/maze.html", {
        "grid": grid,
        "grid_json": json.dumps(grid),
        "message": message,
        "solved": True,
        "new_maze_url": reverse("hello_maze_new", args=[len(grid[0]), len(grid)]),
    })
