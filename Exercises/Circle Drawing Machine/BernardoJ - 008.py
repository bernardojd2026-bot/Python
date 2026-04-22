import math
from turtle import Turtle

def drawCircle(t, x, y, radius):
    """Draws a circle with the given center point and radius."""
    # Move the turtle to the start position (center of the circle)
    t.penup()
    t.goto(x, y - radius)  # Start from the bottom of the circle
    t.pendown()
    
    # Calculate the distance to move on each step
    step_distance = 2.0 * math.pi * radius / 120.0
    
    # Draw the circle by moving and turning the turtle
    for _ in range(120):
        t.forward(step_distance)
        t.left(3)  # Turn 3 degrees at each step

def main():
    x = 50
    y = 75
    radius = 100
    drawCircle(Turtle(), x, y, radius)

if __name__ == "__main__":
    main()
