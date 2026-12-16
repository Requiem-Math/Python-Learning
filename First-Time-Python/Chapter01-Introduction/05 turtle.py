#重复用turtle.circle()
import turtle

turtle.pensize(2)

turtle.circle(10)
turtle.circle(20)
turtle.circle(40)

turtle.done()


#用for循环
import turtle

turtle.pensize(3)

for r in [20, 40, 60, 80, 100]:
    turtle.circle(r)

turtle.done()