import pygame
import random
import time
import asyncio


# Initialize pygame
pygame.init()

# Placeholder image names
default_image = pygame.image.load('default.png')  # Default image for unopened boxes
clicked_image = pygame.image.load('clicked.png')  # Image for clicked non-bomb boxes
bomb_image = pygame.image.load('bomb.png')
# Load placeholder image for the final scores screen
final_scores_background_image = pygame.image.load('Final.png')  # Replace with your actual image


# Load placeholder images for the background of Mines and Password games
mines_background_image = pygame.image.load('mines_background.png')  # Replace with your actual image
password_background_image = pygame.image.load("password.png")

# Load placeholder images for the background and the start button
background_image = pygame.image.load("start.png")
start_button_image = pygame.image.load('start_button.png')

last_game_played = None  # Track the last game played

# Set up the display
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 700
ROWS, COLS = 5, 5
CELL_SIZE = 100

# Scaling the images to fit the grid cells
default_image = pygame.transform.scale(default_image, (CELL_SIZE, CELL_SIZE))
clicked_image = pygame.transform.scale(clicked_image, (CELL_SIZE, CELL_SIZE))
bomb_image = pygame.transform.scale(bomb_image, (CELL_SIZE, CELL_SIZE))

# Scale the images to fit the screen
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
start_button_image = pygame.transform.scale(start_button_image, (300, 100))  # Size of the button

# Scale the image to fit the screen
final_scores_background_image = pygame.transform.scale(final_scores_background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Scale the background images to fit the screen
mines_background_image = pygame.transform.scale(mines_background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
password_background_image = pygame.transform.scale(password_background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Size of each cell in the password guessing game
CELL_SIZE_PASSWORD = 60

# Margin between cells in the password guessing game
MARGIN = 10

# Size of each block in the Snake game
SNAKE_BLOCK_SIZE = 20

# Snake speed control in milliseconds (this controls how often the snake moves by one block)
SNAKE_MOVE_DELAY = 50  # The snake moves every 200 milliseconds
last_move_time = pygame.time.get_ticks()  # Get the initial time in milliseconds

# Speed for the Snake game (number of frames per second)
SNAKE_SPEED = 10

# Size of the grid for the Password Guessing Game (number of rows)
GRID_SIZE = 5  # 5 rows (fixed number of columns = 5 in the game)

# Maximum number of attempts for the Password Guessing Game
max_attempts = 5  # Players have 6 guesses to get the correct password
# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GRAY = (100, 100, 100)
LIGHT_GRAY = (220, 220, 220)

DARK_BLUE = (0, 0, 139)  # Dark blue for cleaner font color

# Font
font = pygame.font.Font(None, 50)
large_font = pygame.font.SysFont("Arial", 48)
small_font = pygame.font.SysFont("Arial", 24)

# Game states
MAIN_MENU = "menu"
MINESWEEPER = "minesweeper"
NUMBER_PASSWORD = "number_password"
SNAKE_GAME = "snake_game"
GAME_OVER = "game_over"
BETWEEN_GAMES = "between_games"

# Teams and turns
teams = ["Smuggler", "Law Enforcement", "Counterfeiter"]
team_scores = {"Smuggler": 0, "Law Enforcement": 0, "Counterfeiter": 0}
current_team = 0  # This keeps track of which team's turn it is
round_number = 1  # Tracks the current round

# Dictionary to store mission statements based on the team and game
missions = {
    "Minesweeper": {
        "Smuggler": "You control a hidden web of counterfeit trade routes. Plant 'mines' to lead law enforcement astray.",
        "Law Enforcement": "You are navigating through a network of smuggling routes. Each click represents a location where you think counterfeit goods are being moved.",
        "Counterfeiter": "As the producers of counterfeit goods, your survival depends on keeping your trade routes clear and secure. Work with smugglers to ensure your products are moving smoothly."
    },
    "Number Password": {
        "Smuggler": "Your role is to protect the manufacturers by ensuring the transport of goods remains secure. Communicate with the manufacturers using encrypted messages and help them by providing smuggling routes.",
        "Law Enforcement": "You are trying to crack the encrypted passwords of the manufacturers' secret communication systems.",
        "Counterfeiter": "You are responsible for producing counterfeit goods. Use complex encryption and passwords to protect your operations."
    },
    "Snake Game": {
        "Smuggler": "Your job is to move counterfeit goods through global trade networks while avoiding law enforcement.",
        "Law Enforcement": "You are moving through a complex web of international trade networks, trying to intercept smugglers and manufacturers.",
        "Counterfeiter": "You are responsible for coordinating with smugglers to ensure the smooth transfer of counterfeit goods."
    }
}

# Dictionary to store result descriptions based on the team and game
results = {
    "Minesweeper": {
        "Smuggler": {
            "Good": "Smugglers often use legitimate shipping containers to hide counterfeit goods, making it harder for authorities to spot illegal items in large cargo shipments. Your smuggling team successfully pulled off this tactic, avoiding detection.",
            "Bad": "Smugglers sometimes lose entire shipments due to increased customs inspections or tips from rival organizations. Your team’s latest shipment was seized after customs tightened inspections in your region."
        },
        "Law Enforcement": {
            "Good": "Law enforcement agencies work together across borders to track down and shut down smuggling operations, sharing intelligence and resources. Your team collaborated with international agencies to catch a major smuggling operation.",
            "Bad": "Understaffed law enforcement agencies may struggle to keep up with the growing number of smuggling operations, leading to delays in stopping illegal activities. Your team was understaffed, causing delays in tracking down smuggling routes."
        },
        "Counterfeiter": {
            "Good": "Counterfeiters often produce fake goods in secret factories, using fake branding to create items that look almost identical to the real thing. Your counterfeiting team successfully created a new batch of fake goods that passed as the real brand.",
            "Bad": "Counterfeiters face significant risks when producing fake goods in large quantities, as bigger operations attract more attention from law enforcement. Your team’s large-scale operation attracted the attention of the authorities, and they raided your factory."
        }
    },
    "Snake Game": {
        "Smuggler": {
            "Good": "Many smugglers rely on bribing officials and using less-monitored routes, such as small regional airports or remote ports, to avoid law enforcement scrutiny. Your team cleverly bribed key officials and used a remote port to safely move your goods.",
            "Bad": "Smugglers risk exposure when they operate in well-monitored regions, and high-tech tracking by law enforcement can lead to major losses. Your smuggling team was tracked using new technology, and part of your operation was shut down."
        },
        "Law Enforcement": {
            "Good": "Technology such as surveillance drones and tracking software has significantly improved law enforcement’s ability to monitor and intercept illegal shipments. Your team used cutting-edge tracking technology to seize a large shipment of counterfeit goods.",
            "Bad": "In some cases, law enforcement raids are compromised due to leaks or mistakes, allowing smugglers to escape with their goods. Your team’s raid was leaked, and the smugglers fled before you could catch them."
        },
        "Counterfeiter": {
            "Good": "Many counterfeiters have found ways to infiltrate online marketplaces, selling fake products to unsuspecting customers around the world. Your team managed to set up a successful online store that sold counterfeit goods undetected.",
            "Bad": "When counterfeiters fail to replicate a brand’s logo or quality, their products are quickly identified as fake, leading to decreased sales. Your team’s latest batch of goods was easily identified as fake, and sales plummeted."
        }
    },
    "Number Password": {
        "Smuggler": {
            "Good": "Smuggling networks often operate internationally, taking advantage of weak border enforcement in certain regions to move counterfeit products across borders. Your team took advantage of weak border security in a new region, expanding your operations.",
            "Bad": "When smuggling networks grow too large, it becomes more difficult to avoid detection, often leading to larger raids and arrests. Your team’s network grew too fast, attracting attention, and you suffered a major bust."
        },
        "Law Enforcement": {
            "Good": "Intelligence gathered from undercover agents and informants often leads to successful raids on counterfeit production facilities. Your team used valuable intelligence from an informant to raid a counterfeit factory.",
            "Bad": "Corruption within law enforcement can slow down investigations, as smugglers bribe officials to look the other way. Your team’s investigation was hindered after some officials were bribed to delay your progress."
        },
        "Counterfeiter": {
            "Good": "Counterfeiters frequently change their production sites and methods to stay ahead of law enforcement, making it harder to track their operations. Your team relocated your production facility just in time to avoid being raided.",
            "Bad": "Counterfeit goods are often low-quality, and many customers eventually realize they’ve been tricked, leading to a loss of trust and refunds. Your counterfeit products were returned by angry customers, damaging your reputation."
        }
    }
}

# Threshold score
GOOD_SCORE_THRESHOLD = 10

# Current game state
current_state = MAIN_MENU
game_started = False  # To ensure the game starts only after the menu is clicked

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Games")

clock = pygame.time.Clock()

# Game variables
minesweeper_score = 0
password_score = 0
snake_score = 0
last_game_score = 0
clicked_cells = []
game_over = False
bomb_position = None  # Initialize the bomb position here


# Function to reset the Minesweeper game
# Function to reset the Minesweeper game
def reset_minesweeper():
    global bomb_position, clicked_cells, game_over, minesweeper_score, box_states
    bomb_position = (random.randint(0, ROWS - 1), random.randint(0, COLS - 1))  # Random bomb position
    clicked_cells = []
    game_over = False
    minesweeper_score = 0  # Reset the Minesweeper score for each game
    box_states = {}  # To keep track of box states (clicked or default)

    # Initialize all boxes with the default image state
    for row in range(ROWS):
        for col in range(COLS):
            box_states[(row, col)] = "default"  # All boxes start with the default state

# Reset Password Guessing game
def reset_password_guess():
    global password, guesses, current_guess, guess_feedback, password_score, game_over_password
    password = [random.randint(0, 9) for _ in range(5)]
    guesses = []
    current_guess = []
    guess_feedback = []
    password_score = 0  # Reset Password Guessing score
    game_over_password = False


# Reset Snake game
def reset_snake_game():
    global snake_body, snake_direction, food_position, snake_score
    snake_body = [(300, 300)]
    snake_direction = "STOP"
    food_position = (random.randint(0, SCREEN_WIDTH // SNAKE_BLOCK_SIZE - 1) * SNAKE_BLOCK_SIZE,
                     random.randint(0, SCREEN_HEIGHT // SNAKE_BLOCK_SIZE - 1) * SNAKE_BLOCK_SIZE)
    snake_score = 0  # Reset the Snake score


def start_first_game():
    # Ensure game state is set up correctly for Minesweeper
    global current_team, current_state, game_started

    current_team = 0  # Smugglers go first
    reset_minesweeper()  # Ensure the Minesweeper game is reset properly
    current_state = MINESWEEPER  # Set the state to Minesweeper
    game_started = True  # Mark the game as started

    # Show the turn screen before the game starts
    display_turn_screen()


# Main menu function
# Main menu function to handle the transition to the first game (Minesweeper)
def draw_menu():
    # Draw the background image
    screen.blit(background_image, (0, 0))

    # Draw the start button image (larger size)
    button_x = (SCREEN_WIDTH - 300) // 2  # Adjust for the larger button width
    button_y = (SCREEN_HEIGHT // 2) - 50
    screen.blit(start_button_image, (button_x, button_y))

    pygame.display.flip()

    # Handle the event for clicking the start button
    waiting_for_start = True
    while waiting_for_start:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if button_x <= mouse_x <= button_x + 300 and button_y <= mouse_y <= button_y + 100:  # Larger button area
                    waiting_for_start = False
                    start_first_game()  # Call to start the first game

# Between game screen (displays score and continue button)
def draw_between_games(last_game_score):
    screen.fill(WHITE)

    # Ensure last_game_played is set to a valid game state
    if last_game_played in [MINESWEEPER, SNAKE_GAME, NUMBER_PASSWORD]:
        # Get the current team and game name from last_game_played
        team_name = teams[current_team]
        game_name = last_game_played.replace('_', ' ').title()

        # Get the result type (Good/Bad) based on the score
        result_type = "Good" if last_game_score >= GOOD_SCORE_THRESHOLD else "Bad"
        result_text = results[game_name][team_name][result_type]

        # Center the score text
        score_text = large_font.render(f"{team_name} Score: {last_game_score}", True, BLACK)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        screen.blit(score_text, score_rect)

        # Wrap the result text if it's too long
        wrapped_lines = wrap_text(result_text, small_font, SCREEN_WIDTH - 40)

        # Render each line of the result text, stacked vertically
        for i, line in enumerate(wrapped_lines):
            result_rendered = small_font.render(line, True, BLACK)
            line_rect = result_rendered.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 30))
            screen.blit(result_rendered, line_rect)

    else:
        # This should never happen, but fallback message in case of unexpected state
        fallback_text = large_font.render("No valid game results to display.", True, BLACK)
        fallback_rect = fallback_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(fallback_text, fallback_rect)

    # Draw the continue button, centered horizontally
    button_x = (SCREEN_WIDTH - 150) // 2
    button_y = SCREEN_HEIGHT // 2 + 100 + len(wrapped_lines) * 30  # Adjust button position based on number of lines
    pygame.draw.rect(screen, DARK_GRAY, (button_x, button_y, 150, 50))
    button_text = small_font.render("Continue", True, WHITE)

    # Center the button text within the button
    button_text_rect = button_text.get_rect(center=(button_x + 75, button_y + 25))  # 75 and 25 to center within 150x50 button
    screen.blit(button_text, button_text_rect)

    pygame.display.flip()

    # Handle the click on the Continue button
    waiting_for_continue = True
    while waiting_for_continue:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if button_x <= mouse_x <= button_x + 150 and button_y <= mouse_y <= button_y + 50:
                    waiting_for_continue = False  # Exit loop when continue is clicked
                    proceed_to_next_game()  # Proceed to the next game

# Function to display final score
def display_final_score():
    # Draw the background image for the final scores screen
    screen.blit(final_scores_background_image, (0, 0))

    # Remove the "Final Scores" text
    # final_text = large_font.render("Final Scores", True, BLACK)  # Removed

    # Display the actual scores
    y_offset = SCREEN_HEIGHT // 3
    for team, score in team_scores.items():
        text = font.render(f"{team}: {score}", True, BLACK)
        screen.blit(text, (SCREEN_WIDTH // 4, y_offset))
        y_offset += 60

    pygame.display.flip()


# Transition function between games and rounds
def transition_to_next_game():
    global current_state, last_game_score, current_team, last_game_played

    # Store the last game played before transitioning to BETWEEN_GAMES
    last_game_played = current_state

    # Update team scores
    team_scores[teams[current_team]] += last_game_score

    # Transition to the BETWEEN_GAMES state
    current_state = BETWEEN_GAMES
    time.sleep(1)

    # Show the results for the last game played
    draw_between_games(last_game_score)


def wrap_text(text, font, max_width):
    """Wraps the text into multiple lines so it fits within the max_width."""
    words = text.split(' ')
    lines = []
    current_line = []
    current_width = 0

    for word in words:
        word_surface = font.render(word, True, BLACK)
        word_width = word_surface.get_width()

        # If adding the word exceeds max width, start a new line
        if current_width + word_width > max_width:
            lines.append(' '.join(current_line))
            current_line = [word]
            current_width = word_width
        else:
            current_line.append(word)
            current_width += word_width + font.size(' ')[0]  # Add space width

    # Add the last line
    if current_line:
        lines.append(' '.join(current_line))

    return lines


def display_turn_screen():
    # Fill the screen with a background color
    screen.fill(WHITE)

    # Display which team's turn it is
    team_name = teams[current_team]
    title_text = large_font.render(f"{team_name}'s Turn", True, BLACK)

    # Center the title horizontally
    title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
    screen.blit(title_text, title_rect)

    # Display the mission statement based on the current team and game
    if current_state in [MINESWEEPER, NUMBER_PASSWORD, SNAKE_GAME]:
        game_name = current_state.replace('_', ' ').title()
        mission_text = missions[game_name][team_name]

        # Wrap the mission text to fit within screen width minus some padding
        wrapped_lines = wrap_text(mission_text, small_font, SCREEN_WIDTH - 40)  # Adjust padding as needed

        # Render each line of the mission text, stacked vertically
        for i, line in enumerate(wrapped_lines):
            mission_rendered = small_font.render(line, True, BLACK)
            line_rect = mission_rendered.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 30))  # 30 pixels vertical spacing
            screen.blit(mission_rendered, line_rect)

    # Draw the start button, centered horizontally
    button_x = (SCREEN_WIDTH - 150) // 2
    button_y = SCREEN_HEIGHT // 2 + 100 + len(wrapped_lines) * 30  # Adjust button position based on number of lines
    pygame.draw.rect(screen, DARK_GRAY, (button_x, button_y, 150, 50))
    button_text = small_font.render("Start", True, WHITE)

    # Center the button text within the button
    button_text_rect = button_text.get_rect(
        center=(button_x + 75, button_y + 25))  # 75 and 25 to center within 150x50 button
    screen.blit(button_text, button_text_rect)

    pygame.display.flip()

    # Handle the click on the Start button
    waiting_for_start = True
    while waiting_for_start:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if button_x <= mouse_x <= button_x + 150 and button_y <= mouse_y <= button_y + 50:
                    waiting_for_start = False


def proceed_to_next_game():
    global current_state, current_team, round_number

    # Move to the next team
    current_team += 1
    if current_team >= 3:  # If all teams have played, reset and move to the next round
        current_team = 0
        round_number += 1

    # All teams have played 3 rounds, end the game
    if round_number > 3:
        current_state = GAME_OVER
    else:
        # Determine which game the current team should play and reset the game state
        if round_number == 1:
            if current_team == 0:
                reset_minesweeper()
                current_state = MINESWEEPER
            elif current_team == 1:
                reset_password_guess()
                current_state = NUMBER_PASSWORD
            else:
                reset_snake_game()
                current_state = SNAKE_GAME
        elif round_number == 2:
            if current_team == 0:
                reset_snake_game()
                current_state = SNAKE_GAME
            elif current_team == 1:
                reset_minesweeper()
                current_state = MINESWEEPER
            else:
                reset_password_guess()
                current_state = NUMBER_PASSWORD
        elif round_number == 3:
            if current_team == 0:
                reset_password_guess()
                current_state = NUMBER_PASSWORD
            elif current_team == 1:
                reset_snake_game()
                current_state = SNAKE_GAME
            else:
                reset_minesweeper()
                current_state = MINESWEEPER

        # Display the next team's turn
        if current_state in [MINESWEEPER, NUMBER_PASSWORD, SNAKE_GAME]:
            display_turn_screen()  # Show turn screen before the next game starts

# Function to draw the Minesweeper grid with images
# Function to draw the Minesweeper grid with images, centered on the screen
# Function to draw the Minesweeper grid with images, centered on the screen
def draw_minesweeper_grid():
    # Draw the background image for the Mines game
    screen.blit(mines_background_image, (0, 0))

    # Calculate the top-left corner of the grid to center it
    grid_width = COLS * CELL_SIZE
    grid_height = ROWS * CELL_SIZE
    top_left_x = (SCREEN_WIDTH - grid_width) // 2
    top_left_y = (SCREEN_HEIGHT - grid_height) // 2

    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(top_left_x + col * CELL_SIZE, top_left_y + row * CELL_SIZE, CELL_SIZE, CELL_SIZE)

            # Check if the cell is clicked and display the corresponding image
            if (row, col) in clicked_cells:
                if (row, col) == bomb_position:
                    # Draw the bomb image if the bomb was clicked
                    screen.blit(bomb_image, rect)
                else:
                    # Draw the clicked image for safe cells
                    screen.blit(clicked_image, rect)
            else:
                # Draw the default image for unopened cells
                screen.blit(default_image, rect)

# Snake game grid drawing function
def draw_grid_snake():
    for x in range(0, SCREEN_WIDTH, SNAKE_BLOCK_SIZE):
        pygame.draw.line(screen, DARK_GRAY, (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, SNAKE_BLOCK_SIZE):
        pygame.draw.line(screen, DARK_GRAY, (0, y), (SCREEN_WIDTH, y))


# Snake game movement
def move_snake():
    global food_position, snake_score
    head_x, head_y = snake_body[0]

    if snake_direction == "UP":
        head_y -= SNAKE_BLOCK_SIZE
    elif snake_direction == "DOWN":
        head_y += SNAKE_BLOCK_SIZE
    elif snake_direction == "LEFT":
        head_x -= SNAKE_BLOCK_SIZE
    elif snake_direction == "RIGHT":
        head_x += SNAKE_BLOCK_SIZE

    snake_body.insert(0, (head_x, head_y))

    # Check for collision with food
    if snake_body[0] == food_position:
        food_position = (random.randint(0, SCREEN_WIDTH // SNAKE_BLOCK_SIZE - 1) * SNAKE_BLOCK_SIZE,
                         random.randint(0, SCREEN_HEIGHT // SNAKE_BLOCK_SIZE - 1) * SNAKE_BLOCK_SIZE)
        snake_score += 1
    else:
        snake_body.pop()  # Remove the last segment if no food is eaten


# Function to check for collisions in Snake game
def check_snake_collision():
    head_x, head_y = snake_body[0]

    # Check if the snake has hit the walls
    if head_x < 0 or head_x >= SCREEN_WIDTH or head_y < 0 or head_y >= SCREEN_HEIGHT:
        return True

    # Check if the snake has collided with itself
    if (head_x, head_y) in snake_body[1:]:
        return True

    return False


# Function to draw the snake on the screen
def draw_snake():
    for segment in snake_body:
        pygame.draw.rect(screen, GREEN, (*segment, SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE))


# Function to check guesses for Password Game
def check_final_guess(guess):
    feedback = []
    exact_matches = [False] * 5  # Track which positions have exact matches (green)
    password_counts = {}  # Count occurrences of each digit in the password
    score = 0  # Initialize score for the guess

    # Step 1: Count occurrences of each digit in the password
    for num in password:
        if num in password_counts:
            password_counts[num] += 1
        else:
            password_counts[num] = 1

    # Step 2: Identify exact matches (green)
    for i in range(5):
        if guess[i] == password[i]:
            feedback.append('correct')
            exact_matches[i] = True
            password_counts[guess[i]] -= 1  # Decrease the available count for that number
            score += 5  # Add 5 points for correct (green) matches
        else:
            feedback.append(None)  # Placeholder for now

    # Step 3: Identify close matches (yellow) and wrong matches (gray)
    for i in range(5):
        if feedback[i] == 'correct':  # Skip positions that are already exact matches
            continue

        if guess[i] in password and password_counts[guess[i]] > 0:
            feedback[i] = 'close'  # Mark as close (yellow)
            password_counts[guess[i]] -= 1  # Decrease the available count for that number
            score += 3  # Add 3 points for close (yellow) matches
        else:
            feedback[i] = 'wrong'  # Mark as wrong (gray)

    return feedback, score


def draw_grid_password():
    # Draw the background image for the Password game
    screen.blit(password_background_image, (0, 0))

    # Calculate the top-left corner of the grid to center it on the screen
    grid_width = 5 * (CELL_SIZE_PASSWORD + MARGIN)
    grid_height = 5 * (CELL_SIZE_PASSWORD + MARGIN)  # Adjusted to show a full 5x5 grid
    top_left_x = (SCREEN_WIDTH - grid_width) // 2
    top_left_y = (SCREEN_HEIGHT - grid_height) // 4  # Center vertically higher on the screen

    # Draw the entire 5x5 grid of boxes, regardless of guesses made
    for row in range(5):
        for col in range(5):
            x = top_left_x + col * (CELL_SIZE_PASSWORD + MARGIN)
            y = top_left_y + row * (CELL_SIZE_PASSWORD + MARGIN)
            pygame.draw.rect(screen, LIGHT_GRAY, (x, y, CELL_SIZE_PASSWORD, CELL_SIZE_PASSWORD))

            # Draw the guesses if they exist
            if row < len(guesses):
                num = guesses[row][col]
                feedback = guess_feedback[row][col]

                # Use the correct colors for feedback
                if feedback == 'correct':
                    color = GREEN
                elif feedback == 'close':
                    color = YELLOW
                else:
                    color = DARK_GRAY

                text = large_font.render(str(num), True, color)
                screen.blit(text, (x + 15, y + 5))

# You should also have this for margins and cell sizes

# Function to display the current guess for the Password Guessing Game
def draw_current_guess_password():
    # Calculate the centered position at the bottom of the screen
    input_row_width = 5 * (CELL_SIZE_PASSWORD + MARGIN)
    top_left_x = (SCREEN_WIDTH - input_row_width) // 2
    bottom_y = SCREEN_HEIGHT - (CELL_SIZE_PASSWORD + MARGIN) * 3  # Position at the bottom of the screen

    # Draw the current guess row (input row) at the bottom
    for i, num in enumerate(current_guess):
        x = top_left_x + i * (CELL_SIZE_PASSWORD + MARGIN)
        pygame.draw.rect(screen, LIGHT_GRAY, (x, bottom_y, CELL_SIZE_PASSWORD, CELL_SIZE_PASSWORD))
        text = large_font.render(str(num), True, DARK_BLUE)  # Use blue for the input guess
        screen.blit(text, (x + 15, bottom_y + 5))


# Function to draw the submit button for the Password Guessing Game
def draw_submit_button_password():
    button_x = (SCREEN_WIDTH - 150) // 2
    button_y = SCREEN_HEIGHT - 100
    pygame.draw.rect(screen, DARK_GRAY, (button_x, button_y, 150, 50))
    text = small_font.render("Submit", True, WHITE)
    screen.blit(text, (button_x + 45, button_y + 10))

async def main():
    global running, last_move_time, current_state, game_started, last_game_score, game_over, minesweeper_score, game_over_password, current_guess, snake_direction # Declare global variables
    running = True
    while running:
        screen.fill(GRAY)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if current_state == MAIN_MENU:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    button_x = (SCREEN_WIDTH - 150) // 2
                    button_y = SCREEN_HEIGHT // 2
                    if button_x <= mouse_x <= button_x + 150 and button_y <= mouse_y <= button_y + 50:
                        reset_minesweeper()  # Ensure minesweeper is reset when starting
                        current_state = MINESWEEPER
                        game_started = True  # Ensures game only starts after clicking start


            elif current_state == BETWEEN_GAMES:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    button_x = (SCREEN_WIDTH - 150) // 2
                    button_y = SCREEN_HEIGHT // 2
                    if button_x <= mouse_x <= button_x + 150 and button_y <= mouse_y <= button_y + 50:
                        proceed_to_next_game()

            if current_state == MINESWEEPER and game_started:
                if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                    # Calculate the top-left corner of the grid to center it
                    grid_width = COLS * CELL_SIZE
                    grid_height = ROWS * CELL_SIZE
                    top_left_x = (SCREEN_WIDTH - grid_width) // 2
                    top_left_y = (SCREEN_HEIGHT - grid_height) // 2

                    # Get mouse click position
                    mouse_x, mouse_y = pygame.mouse.get_pos()

                    # Check if the click is within the bounds of the grid
                    if top_left_x <= mouse_x < top_left_x + grid_width and top_left_y <= mouse_y < top_left_y + grid_height:
                        # Calculate the corresponding grid cell based on the mouse click
                        col = (mouse_x - top_left_x) // CELL_SIZE
                        row = (mouse_y - top_left_y) // CELL_SIZE

                        # Only allow clicking unopened boxes
                        if (row, col) in box_states and box_states[(row, col)] == "default":
                            clicked_cells.append((row, col))

                            if (row, col) == bomb_position:
                                # If the bomb is clicked, set the state to game over and show the bomb image
                                game_over = True
                                draw_minesweeper_grid()  # Ensure the bomb image is shown
                                pygame.display.update()  # Update the display to show the bomb
                                await asyncio.sleep(2)  # Pause for 2 seconds to show the bomb image
                                last_game_score = minesweeper_score
                                transition_to_next_game()
                            else:
                                # For safe cells, change the image and increase the score
                                box_states[(row, col)] = "clicked"  # Mark this box as clicked
                                minesweeper_score += 1

            # Password guessing game logic
            if current_state == NUMBER_PASSWORD:
                if not game_over_password:
                    if event.type == pygame.KEYDOWN:
                        if event.unicode.isdigit() and len(current_guess) < 5:
                            current_guess.append(int(event.unicode))
                        elif event.key == pygame.K_BACKSPACE and current_guess:
                            current_guess.pop()
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Submit button logic
                        mouse_x, mouse_y = pygame.mouse.get_pos()
                        button_x = (SCREEN_WIDTH - 150) // 2
                        button_y = SCREEN_HEIGHT - 100
                        if button_x <= mouse_x <= button_x + 150 and button_y <= mouse_y <= button_y + 50 and len(
                                current_guess) == 5:
                            feedback, score = check_final_guess(
                                current_guess)  # Get feedback and score only for the final guess
                            guesses.append(current_guess[:])
                            guess_feedback.append(feedback)

                            # Game ends after the last guess, calculate final score based on the final guess
                            if len(guesses) >= max_attempts or all(f == 'correct' for f in feedback):
                                last_game_score = score  # Final score is now only based on the last guess
                                game_over_password = True
                                transition_to_next_game()

                            current_guess = []  # Reset after submission
            # Snake game logic
            if current_state == SNAKE_GAME:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and snake_direction != "DOWN":
                        snake_direction = "UP"
                    elif event.key == pygame.K_DOWN and snake_direction != "UP":
                        snake_direction = "DOWN"
                    elif event.key == pygame.K_LEFT and snake_direction != "RIGHT":
                        snake_direction = "LEFT"
                    elif event.key == pygame.K_RIGHT and snake_direction != "LEFT":
                        snake_direction = "RIGHT"

        # Drawing based on the game state
        if current_state == MAIN_MENU:
            draw_menu()

        elif current_state == BETWEEN_GAMES:
            draw_between_games(last_game_score)

        elif current_state == MINESWEEPER:
            draw_minesweeper_grid()

        elif current_state == NUMBER_PASSWORD:
            draw_grid_password()
            draw_current_guess_password()
            draw_submit_button_password()

        elif current_state == SNAKE_GAME:
            current_time = pygame.time.get_ticks()
            if current_time - last_move_time > SNAKE_MOVE_DELAY:
                move_snake()  # Move the snake one block
                last_move_time = current_time  # Update the last move time to the current time
            if check_snake_collision():
                last_game_score = snake_score
                transition_to_next_game()
            draw_grid_snake()
            draw_snake()
            pygame.draw.rect(screen, RED, (*food_position, SNAKE_BLOCK_SIZE, SNAKE_BLOCK_SIZE))

        elif current_state == GAME_OVER:
            display_final_score()

        await asyncio.sleep(0)

        pygame.display.flip()

        clock.tick(30)

asyncio.run(main())




