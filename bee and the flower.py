import pgzrun
import random
WIDTH=600
HEIGHT=450
score=0
gameover=False
bee=Actor("bee")
bee.pos=100,100
flower=Actor("flower")
flower.pos=200,200
def draw():
    screen.clear()
    screen.blit("garden",(0,0))
    flower.draw()
    bee.draw()
    screen.draw.text(f"score:{score}",center=(50,300),fontsize=35,color="black")
    if gameover:
        screen.fill("red")
        screen.draw.text(f"times up ! final score:{score}",center=(300,300),fontsize=50,color="black")
def place_flower():
    flower.x=random.randint(50,550 )
    flower.y=random.randint(50,400)
def timeup():
    global gameover
    gameover=True
def update():
    global score
    if keyboard.left:
        bee.x=bee.x-2
    if keyboard.right:
        bee.x=bee.x+2
    if keyboard.up:
        bee.y=bee.y-2
    if keyboard.down:
        bee.y=bee.y+2
    flower_collected=bee.colliderect(flower)
    if flower_collected:
        score+=10
        place_flower()
clock.schedule(timeup,10)
pgzrun.go()
