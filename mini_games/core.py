from random import *
from turtle import *
from time import *
from webbrowser import *

def info():
    hm ="""
 Welcome to the Random Turtle & Fun Utilities Module 🐢🎲

Here’s a list of all available functions and what they do:
"""
    lol = """
Welcome to the Random Turtle & Fun Utilities Module 🐢🎲

Here’s a full list of all available functions and what they do 👇

1. random_num_betw_nums(num1=0, num2=5)
   → Returns a random number between num1 and num2 (inclusive).

2. draw_house()
   → Draws a cute little house with windows, door, and roof using turtle.

3. hight_possibilities(between_num=5, num_to_guess=5)
   → Randomly generates numbers until it hits your target, showing how many tries it took.

4. guess_the_name()
   → Guess one of several random names until you get it right. (Good luck with “aleqsandre with 999iq” 💀)

5. curve(num=5)
   → Draws a wavy line pattern with multiple small curve segments.

6. flower()
   → Draws a flowery / fan-like shape that loops and spins around. Looks pretty neat ngl.

7. triangle_draw()
   → Draws a repeating triangle spiral — grows bigger each loop.

8. black_hole()
   → Draws an insane spiral that looks like a vortex or black hole. Warning: very trippy ⚠️

9. normal_triangle()
   → Just a normal triangle. Simple and calm.

10. square()
    → Draws a perfect square, classic shape.

11. rectangle()
    → Draws a rectangle (150x100 sides), clean and proportional.

12. star()
    → Draws a 12-pointed star. It was accidental but ended up looking cooler than planned 😭

13. useless_func()
    → does absolutely freaking nothing

Run any function to see it in action.
"""
    for d in hm:
        sleep(0.07)
        print(d, end="", flush=True)
    for i in lol:
        sleep(0.01)
        print(i, end='', flush=True)

def random_num_betw_nums(num1 = 0, num2 = 5):
    print('just prints a random number')
    return randint(num1, num2)

def draw_house():
    print('draws a house')
    #making a house
    width(5)
    speed(10)
    color("purple")
    forward(200)
    left(90)
    forward(200)
    left(90)
    forward(200)
    left(90)
    forward(200)
    penup()
    goto(50,150)
    pendown()
    color("blue")
    #making a window
    forward(25)
    left(90)
    forward(25)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(25)
    left(90)
    forward(25)
    left(90)
    forward(25)
    left(180)
    forward(50)
    left(180)
    forward(25)
    right(90)
    forward(25)
    #making second window
    penup()
    goto(150,150)
    pendown()
    forward(25)
    left(90)
    forward(25)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(50)
    left(90)
    forward(25)
    left(90)
    forward(25)
    left(90)
    forward(25)
    left(180)
    forward(50)
    left(180)
    forward(25)
    right(90)
    forward(25)
    #making a door
    penup()
    goto(75,0)
    pendown()
    left(90)
    left(90)
    color("yellow")
    begin_fill()
    forward(100)
    right(90)
    forward(50)
    right(90)
    forward(100)
    end_fill()
    #making a roof
    penup()
    goto(0,200)
    pendown()
    begin_fill()
    left(150)
    color("red")
    forward(200)
    right(120)
    forward(200)
    end_fill()


    exitonclick()

def hight_possibilities(between_num = 5, num_to_guess = 5):
    print('this function takes two arguments, the first one is an integer which will generate a num between 0 and the first argument')
    print('the second argument takes a number which a random generator must get and after that it just tells you how much tries it took to get that number')
    inp = input('run the program? (y/n)')
    if inp.lower() == 'y':
        count = 0
        while True:
            if num_to_guess > between_num:
                print('the second argument cant be greater than the first (for obviouse reasons)')
                break
            else:
                count += 1
                rand = randint(0,between_num)
                if rand == num_to_guess:
                    print(f'it took {count} tries to get number {num_to_guess}')
                    break
    else:
        print('goobye!')

def guess_the_name():
    print('this program makes you guess a random name')
    print("heres a list of names this function has (they all are random): 'tornike', 'demetre', 'aleqsandre with 999iq', 'barambo', 'barbare', 'elene'")
    names = ['tornike', 'demetre', 'aleqsandre with 999iq', 'barambo', 'barbare', 'elene' ]
    random_name = randint(0,len(names)-1)
    inputs = input('guess the name')
    while inputs != names[random_name]:
        print('wrong, guess again')
        inputs = input('guess the name')
    print('you guessed the correct name, the name was', names[random_name])

def curve(num = 5):
    print('takes one argument, an int and draws curves. for example: 5 = 5 curves')
    count = 0
    for i in range(num):
        left([20, -40, 40][count])
        if count == 2:
            count = 0
        count += 1
        forward(20)
    exitonclick()

def flower():
    print('just draws a flower, or a fan, or a leaf idk :/')
    count = 0
    for i in range(250):
        count += 0.5
        speed(25)
        forward(20)
        left(count)
        if count >= 15.5:
            count = 0
            goto(0,0)
            left(40)
    exitonclick()

def triangle_draw():
    print('it just draws weird looking triangle')
    for i in range(500):
        speed(25)
        forward(i)
        left(120)
    exitonclick()

def black_hole():
    print('idk im just experimenting at this point')
    count = 0
    count2 = 0
    for i in range(10**6):
        speed(2000)
        forward(count2)
        left(count)
        count += 1
        count2 += 0.5
        if count == 250:
            count -= 1
    exitonclick()

def normal_triangle():
    for i in range(3):
        forward(100)
        left(120)
    exitonclick()

def square():
    for i in range(4):
        forward(100)
        left(90)
    exitonclick()

def rectangle():
    for i in range(4):
        forward([150, 100, 150, 100][i])
        left(90)
    exitonclick()

def star():
    for i in range(12):
        left([60,-120][i % 2])
        forward(100)
    exitonclick()

def useless_func():
    open("https://youtu.be/xvFZjo5PgG0")
useless_func()