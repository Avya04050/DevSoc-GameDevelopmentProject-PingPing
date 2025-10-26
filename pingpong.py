import pygame, sys, random;


pygame.init()
clock = pygame.time.Clock()

screen_w = 1280
screen_h = 650
screen = pygame.display.set_mode((screen_w, screen_h))
pygame.display.set_caption('Ping Pong')


ball = pygame.Rect(screen_w/2 - 15, screen_h/2 - 15, 30, 30)
player = pygame.Rect(screen_w - 30, screen_h/2 - 70, 20, 140)
opponent = pygame.Rect(10, screen_h/2 - 70, 20, 140)

bg_clr = pygame.Color('azure2')
players_color = pygame.Color('deeppink4')
ball_color = pygame.Color('darkgoldenrod1')
light_grey = pygame.Color('darkgray')


player_score = 0
opponent_score = 0
basic_font = pygame.font.Font('Bodoni 72 Smallcaps Book.ttf', 32)



ball_speed_x = 7*random.choice((-1, 1))
ball_speed_y= 7*random.choice((-1, 1))
player_speed = 0
opponent_speed = 0


def ball_start():
    global ball_speed_x, ball_speed_y
    ball.center = (screen_w/2, screen_h/2)
    ball_speed_y *= random.choice((1,-1))
    ball_speed_x *= random.choice((1,-1))


def ball_animation():
    global ball_speed_x, ball_speed_y
    global opponent_score, player_score
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.left <= 0: 
        ball_start()
        player_score += 1

	# Opponent Score
    if ball.right >= screen_w:
        ball_start()
        opponent_score += 1	

    
    if ball.y <=0 or ball.y>=screen_h:
        ball_speed_y*=-1


    if ball.colliderect(player) or ball.colliderect(opponent):
        ball_speed_x*=-1


def player_animation():
    player.y += player_speed
    if player.top < 0:
        player.top = 0
    if player.bottom>screen_h:
        player.bottom = screen_h

def opponent_animation():
    opponent.y += opponent_speed
    if opponent.top < 0:
        opponent.top = 0
    if opponent.bottom > screen_h:
        opponent.bottom = screen_h










while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                player_speed += 7
            if event.key == pygame.K_UP:
                player_speed -= 7

            if event.key == pygame.K_s:
                opponent_speed += 7
            if event.key == pygame.K_w:
                opponent_speed -= 7


        if event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                player_speed -= 7
            if event.key == pygame.K_UP:
                player_speed += 7

            if event.key == pygame.K_s:
                opponent_speed -= 7
            if event.key == pygame.K_w:
                opponent_speed += 7

   

    
    ball_animation()
    player_animation()
    opponent_animation()

    screen.fill(bg_clr)
    pygame.draw.rect(screen, players_color, player)
    pygame.draw.rect(screen, players_color, opponent)
    pygame.draw.ellipse(screen, ball_color, ball)
    pygame.draw.aaline(screen, light_grey, (screen_w/2, 0), (screen_w/2, screen_h))

    player_text = basic_font.render(f'{player_score}',False,light_grey)
    screen.blit(player_text,(660,325))

    opponent_text = basic_font.render(f'{opponent_score}',False,light_grey)
    screen.blit(opponent_text,(600,325))

    pygame.display.flip()
    clock.tick(60)
    


