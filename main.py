import pygame

pygame.init()

blue=(0,0,255)

scr=pygame.display.set_mode((800,600))
pygame.display.set_caption("games")

bg=pygame.image.load('images.jpg')
bg=pygame.transform.scale(bg,(800,600))

font=pygame.font.Font(None,100)
text=font.render("the game", True, blue)
text2=font.render("unlock the truth", True, blue)


running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    scr.blit(bg, (0,0))
    scr.blit(text, (200,100))
    scr.blit(text2, (150,300))
    pygame.display.flip()