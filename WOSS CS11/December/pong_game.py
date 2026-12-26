import pygame
import random

# Start pygame and set up the window
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

# Colors used throughout the game
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 80, 80)
BLUE = (80, 140, 220)

# Font for the score and end screen
font = pygame.font.Font(None, 64)
small_font = pygame.font.Font(None, 36)

# Paddle settings
paddle_width = 15
paddle_height = 100
paddle_speed = 8

# Create the left and right paddles
left_paddle = pygame.Rect(30, HEIGHT // 2 - paddle_height // 2,
                          paddle_width, paddle_height)
right_paddle = pygame.Rect(WIDTH - 30 - paddle_width,
                           HEIGHT // 2 - paddle_height // 2,
                           paddle_width, paddle_height)

# Ball settings
ball_size = 15
ball = pygame.Rect(WIDTH // 2 - ball_size // 2,
                   HEIGHT // 2 - ball_size // 2,
                   ball_size, ball_size)

# Give the ball a random starting direction
ball_speed_x = random.choice((-6, 6))
ball_speed_y = random.choice((-5, -4, 4, 5))

# Player scores
left_score = 0
right_score = 0
winning_score = 7

# Game state
running = True
game_over = False


def reset_ball():
    """Move the ball to the center and launch it randomly."""
    # Put the ball in the middle
    ball.center = (WIDTH // 2, HEIGHT // 2)

    # Alternate the start direction a little for variety
    global ball_speed_x, ball_speed_y
    ball_speed_x = random.choice((-6, 6))
    ball_speed_y = random.choice((-5, -4, 4, 5))


def reset_game():
    """Reset the scores and paddles for a new match."""
    global left_score, right_score, game_over

    # Both players start at zero
    left_score = 0
    right_score = 0

    # Put the paddles back in the center
    left_paddle.y = HEIGHT // 2 - paddle_height // 2
    right_paddle.y = HEIGHT // 2 - paddle_height // 2

    # Start a fresh round
    reset_ball()
    game_over = False


# Main game loop
while running:
    # Look for quit and keyboard events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Press R after the match to play again
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    # Make sure the window stays responsive even after a score
    keys = pygame.key.get_pressed()

    if not game_over:
        # Player 1 uses W and S
        if keys[pygame.K_w] and left_paddle.top > 0:
            left_paddle.y -= paddle_speed
        if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
            left_paddle.y += paddle_speed

        # Player 2 uses the up and down arrow keys
        if keys[pygame.K_UP] and right_paddle.top > 0:
            right_paddle.y -= paddle_speed
        if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
            right_paddle.y += paddle_speed

        # Move the ball
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Bounce off the top and bottom walls
        if ball.top <= 0:
            ball.top = 0
            ball_speed_y = -ball_speed_y
        if ball.bottom >= HEIGHT:
            ball.bottom = HEIGHT
            ball_speed_y = -ball_speed_y

        # Bounce off the left paddle
        if ball.colliderect(left_paddle) and ball_speed_x < 0:
            ball.left = left_paddle.right
            ball_speed_x = -ball_speed_x

            # Add a small angle based on where the ball hits
            offset = (ball.centery - left_paddle.centery) / (paddle_height / 2)
            ball_speed_y = int(offset * 7)

        # Bounce off the right paddle
        if ball.colliderect(right_paddle) and ball_speed_x > 0:
            ball.right = right_paddle.left
            ball_speed_x = -ball_speed_x

            # Hitting near the edge gives the ball a sharper angle
            offset = (ball.centery - right_paddle.centery) / (paddle_height / 2)
            ball_speed_y = int(offset * 7)

        # The ball passed the left side, so player 2 scores
        if ball.right < 0:
            right_score += 1
            if right_score >= winning_score:
                game_over = True
            else:
                reset_ball()

        # The ball passed the right side, so player 1 scores
        if ball.left > WIDTH:
            left_score += 1
            if left_score >= winning_score:
                game_over = True
            else:
                reset_ball()

    # Draw a solid black background
    screen.fill(BLACK)

    # Draw the middle dashed line
    for y in range(15, HEIGHT, 30):
        pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 2, y, 4, 15))

    # Draw both paddles and the ball
    pygame.draw.rect(screen, RED, left_paddle)
    pygame.draw.rect(screen, BLUE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball)

    # Display the current score
    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (WIDTH // 4, 30))
    screen.blit(right_text, (WIDTH * 3 // 4, 30))

    # Show the winner and instructions after the match
    if game_over:
        if left_score > right_score:
            winner_text = font.render("Red Wins!", True, RED)
        else:
            winner_text = font.render("Blue Wins!", True, BLUE)

        restart_text = small_font.render("Press R to play again", True, WHITE)
        screen.blit(winner_text,
                    (WIDTH // 2 - winner_text.get_width() // 2,
                     HEIGHT // 2 - 80))
        screen.blit(restart_text,
                    (WIDTH // 2 - restart_text.get_width() // 2,
                     HEIGHT // 2))

    # Update everything on screen
    pygame.display.flip()

    # Run at roughly 60 frames per second
    clock.tick(60)

# Close pygame when the game loop ends
pygame.quit()
