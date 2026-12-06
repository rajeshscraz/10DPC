import random
import turtle

screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

snake = turtle.Turtle()
snake.shape("square")
snake.color("lime")
snake.penup()
snake.direction = "stop"

food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(100, 0)

segments = []
score = 0
game_over = False

score_display = turtle.Turtle()
score_display.hideturtle()
score_display.color("white")
score_display.penup()
score_display.goto(0, 260)
score_display.write("Score: 0", align="center", font=("Arial", 18, "normal"))

message = turtle.Turtle()
message.hideturtle()
message.color("white")
message.penup()


def go_up():
    if snake.direction != "down":
        snake.direction = "up"


def go_down():
    if snake.direction != "up":
        snake.direction = "down"


def go_left():
    if snake.direction != "right":
        snake.direction = "left"


def go_right():
    if snake.direction != "left":
        snake.direction = "right"


def move_snake():
    if snake.direction == "up":
        snake.sety(snake.ycor() + 20)
    elif snake.direction == "down":
        snake.sety(snake.ycor() - 20)
    elif snake.direction == "left":
        snake.setx(snake.xcor() - 20)
    elif snake.direction == "right":
        snake.setx(snake.xcor() + 20)


def restart():
    global score, game_over

    if not game_over:
        return

    for segment in segments:
        segment.hideturtle()
    segments.clear()

    snake.goto(0, 0)
    snake.direction = "stop"
    food.goto(random.randrange(-280, 281, 20), random.randrange(-280, 281, 20))

    score = 0
    game_over = False
    score_display.clear()
    score_display.write("Score: 0", align="center", font=("Arial", 18, "normal"))
    message.clear()
    screen.ontimer(game_loop, 100)


def game_loop():
    global score, game_over

    if game_over:
        return

    # Move the body segments from the tail toward the head.
    for index in range(len(segments) - 1, 0, -1):
        segments[index].goto(segments[index - 1].pos())

    if segments:
        segments[0].goto(snake.pos())

    move_snake()

    # Eat the food and grow.
    if snake.distance(food) < 20:
        food.goto(random.randrange(-280, 281, 20), random.randrange(-280, 281, 20))

        segment = turtle.Turtle()
        segment.shape("square")
        segment.color("green")
        segment.penup()
        segments.append(segment)

        score += 10
        score_display.clear()
        score_display.write(
            f"Score: {score}", align="center", font=("Arial", 18, "normal")
        )

    # Check for wall or self collisions.
    if abs(snake.xcor()) > 280 or abs(snake.ycor()) > 280:
        game_over = True
    else:
        for segment in segments:
            if snake.distance(segment) < 10:
                game_over = True
                break

    if game_over:
        message.goto(0, 0)
        message.write(
            "Game Over! Press R to restart",
            align="center",
            font=("Arial", 16, "normal"),
        )
        return

    screen.update()
    screen.ontimer(game_loop, 100)


screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")
screen.onkeypress(restart, "r")

game_loop()
screen.mainloop()