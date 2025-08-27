from point import Point
from line import Line


class Cell:
    def __init__(self, win=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.visited = False
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win = win

    def draw(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

        if self.__win is not None:
            # Draw left wall
            if self.has_left_wall:
                line = Line(Point(x1, y1), Point(x1, y2))
                self.__win.draw_line(line)
            else:
                line = Line(Point(x1, y1), Point(x1, y2))
                self.__win.draw_line(line, "white")  # Erase wall

            # Draw top wall
            if self.has_top_wall:
                line = Line(Point(x1, y1), Point(x2, y1))
                self.__win.draw_line(line)
            else:
                line = Line(Point(x1, y1), Point(x2, y1))
                self.__win.draw_line(line, "white")  # Erase wall

            # Draw right wall
            if self.has_right_wall:
                line = Line(Point(x2, y1), Point(x2, y2))
                self.__win.draw_line(line)
            else:
                line = Line(Point(x2, y1), Point(x2, y2))
                self.__win.draw_line(line, "white")  # Erase wall

            # Draw bottom wall
            if self.has_bottom_wall:
                line = Line(Point(x1, y2), Point(x2, y2))
                self.__win.draw_line(line)
            else:
                line = Line(Point(x1, y2), Point(x2, y2))
                self.__win.draw_line(line, "white")  # Erase wall

    def draw_move(self, to_cell, undo=False):
        if self.__win is None:
            return

        # Calculate the center of this cell
        x1_center = (self.__x1 + self.__x2) // 2
        y1_center = (self.__y1 + self.__y2) // 2

        # Calculate the center of the target cell
        x2_center = (to_cell.__x1 + to_cell.__x2) // 2
        y2_center = (to_cell.__y1 + to_cell.__y2) // 2

        # Determine the color based on the undo flag
        color = "gray" if undo else "red"

        # Draw the line connecting the centers
        line = Line(Point(x1_center, y1_center), Point(x2_center, y2_center))
        self.__win.draw_line(line, color)
