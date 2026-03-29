import pygame
pygame.init()
screen=pygame.display.set_mode((800,400))
clock=pygame.time.Clock()
bg=pygame.image.load("background.png")
player=pygame.image.load("player.png")
obstacle=pygame.image.load("obstacle.png")
#set starting position of the players
px,py=100,300
ex,ey=0,300 #enemy position
jump=False #checks if the player is jumping
speed=10 #jump speed
game_over=False
running=True #controls whether to display the window
while running:
    #draw
    screen.blit(bg,(0,0))
    #check if the user is closing the game
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    #check for keyboard input
    keys= pygame.key.get_pressed()
    if not game_over:
        if not jump and keys[pygame.K_UP]:
            jump=True
            if jump:
                #move up
                py-=speed
                #reduce the speed
                speed-=1
                #something....
            #return back to the ground
            if speed<-10:    
                jump=False
                speed=10
                py=300
            ex+=10
            #if the enemy goes off the screen-restart it at the begining
            if ex>800:
                ex=-50
            #collision frames
            player_rect=player.get_rect(topleft=(px,py))
            obstacle_rect=obstacle.get_rect(topleft=(ex,ey))
            if player_rect.colliderect(obstacle_rect):
                game_over=True
    #draw
    screen.blit(player,  (px,py))   
    screen.blit(obstacle,(ex,ey)) 
    #update screen
    pygame.display.update()
    clock.tick(67)
pygame.quit()