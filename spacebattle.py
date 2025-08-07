import pgzrun,pyautogui,random
WIDTH,HEIGHT=pyautogui.size()
TITLE="space battle"
enemies=[]
ship=Actor("ship")
ship.pos=WIDTH/2,HEIGHT-100
direction=1
bullets=[]

def draw():
    screen.clear()
    ship.draw()
    for i in enemies:
        i.draw()
    for i in bullets:
        i.draw()

def update():
    global direction
    print(len(bullets),len(enemies))
    if keyboard.left:
        ship.x-=10
    if keyboard.right:
        ship.x+=10
    if ship.x<0:
       ship.x=WIDTH
    if ship.x>WIDTH:
        ship.x=0

    for i in enemies:
        i.y+=0.5
        i.x+=direction
        if i.x<20 or i.x>WIDTH-20:
            direction*=-1
        if i.y>HEIGHT:
            enemies.remove(i)
    for i in bullets:
        i.y-=1
        if i.y<0:
            bullets.remove(i)
        for e in enemies:
            if i.colliderect(e):
                bullets.remove(i)
                enemies.remove(e)

           
def on_key_down(key):
    global bullets
    if key==keys.SPACE:
        bullet=Actor("image")
        bullet.pos=ship.x,ship.y-50
        bullets.append(bullet)



    

def create_enemies():
    global enemies
    enemie=Actor("alien")
    enemie.pos=random.randint(20,WIDTH-20),-50
    enemies.append(enemie)


clock.schedule_interval(create_enemies,5.0)















pgzrun.go()
