import turtle
import time
import random

screen= turtle.Screen()
screen.bgcolor("pink")
screen.title("Catch The Turtle Game")

#*************JACK***********
jack = turtle.Turtle()
jack.shape("turtle")
jack.color("green")
jack.shapesize(1.5,1.5,1.5)
jack.setheading(0)

#***************Tımer*******
timer = turtle.Turtle()
timer.hideturtle()
timer.penup()
timer.setposition(-50, 280)
#****************SCORE********
score=turtle.Turtle()
score.hideturtle()
score.penup()
score.setposition(-50, 250)
score.color("blue")
score_count = 0
game_running = True

def countdown():
    global t ,game_running

    timer.clear()

    if t <= 0:
        timer.write("Time's Up!", font=("Arial", 16, "normal"))
        game_running = False
        return
    else:
        timer.write(f"Time: {t}", font=("Arial", 16, "normal"))
        t -= 1

    screen.ontimer(countdown, 1000)



def jackDetails():
    if game_running :
        x = random.randrange(-300, 300)
        y = random.randrange(-300, 300)
        jack.penup()
        jack.hideturtle()
        jack.goto(x, y)
        jack.showturtle()

        screen.ontimer(jackDetails,1000)


score.write(f"Score: {score_count}", font=("Arial", 16, "normal"))
def click(x,y):
    global score_count

    if game_running :
        score.clear()
        score_count += 1
        score.write(f"Score: {score_count}", font=("Arial", 16, "normal"))


t=10
jack.onclick(click)
jackDetails()
countdown()

turtle.mainloop()