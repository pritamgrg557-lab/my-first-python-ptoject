import math
import time
from turtle import *

def heart1(k):
    return 15 * math.sin(k)**3

def heart2(k):
    return (12 * math.cos(k) - 5 * math.cos(2*k)
            - 2 * math.cos(3*k) - math.cos(4*k))

tracer(0)
bgcolor("black")
color("#f73487")
penup()
hideturtle()

hearts = [(20, 30), (13, 20), (6, 9)]
total_time = 20   # seconds
total_words = sum(count for size, count in hearts) + 1
delay = total_time / total_words

for size, count in hearts:
    for i in range(count):
        k = 2 * math.pi * i / count
        goto(heart1(k) * size, heart2(k) * size)
        write("I love you", align="center", font=("Arial", 10, "bold"))
        update()
        time.sleep(delay)

goto(0, -15)
color("white")
write("I Love You", align="center", font=("Arial", 14, "bold"))
update()
time.sleep(delay)

done()