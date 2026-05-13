import matplotlib.pyplot as plt
from turtle import*
def qrafik(a,b):
    penup()
    goto(-100, 0)
    pendown()
    goto(100, 0)
    goto(90, 10)
    goto(100, 0)
    goto(90, -10)
    penup()
    goto(0, -100)
    pendown()
    goto(0, 100)
    goto(-10, 90)
    goto(0, 100)
    goto(10, 90)
    penup()
    goto(-40, a * (-40) +b)
    pendown()
    for i in range(41):
        goto(-40 + i, a * (-40 + i) + b)
    penup()
    goto(0, 0)
    pendown()
    for i in range(41):
        goto(i, a * (i) + b)

    exitonclick()
def plot_numbers(numbers):
    plt.plot(numbers)
    plt.title("Qrafik")
    plt.show()