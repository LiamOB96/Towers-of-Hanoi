import pygame

# Colors
BACKGROUND_COLOR = (30, 30, 30)
STACK_COLOR = (200, 200, 200)
DISK_COLORS = [
    (255, 0, 0), (0, 255, 0), (0, 0, 255),
    (255, 255, 0), (255, 0, 255), (0, 255, 255),
    (255, 128, 0), (128, 0, 255), (0, 128, 255)
]

# Pygame setup
pygame.init()
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Towers of Hanoi")
clock = pygame.time.Clock()

STACK_X = [150, 300, 450]  # X positions for Left, Middle, Right stacks
STACK_Y = 350  # Base Y position
STACK_WIDTH = 20
DISK_HEIGHT = 20


def draw(stacks):
    # Handle events so window doesn't freeze
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            return

    screen.fill(BACKGROUND_COLOR)

    # Draw each stack
    for i, stack in enumerate(stacks):
        # Draw pole
        pygame.draw.rect(screen, STACK_COLOR, (STACK_X[i] - STACK_WIDTH // 2, 100, STACK_WIDTH, STACK_Y - 100))

        # Draw disks
        pointer = stack.top_item
        disks = []
        while pointer:
            disks.append(pointer.value)
            pointer = pointer.get_next_node()
        disks.reverse()

        for j, disk_size in enumerate(disks):
            color = DISK_COLORS[(disk_size - 1) % len(DISK_COLORS)]
            width = disk_size * 30
            pygame.draw.rect(screen, color,
                             (STACK_X[i] - width // 2, STACK_Y - DISK_HEIGHT * (j + 1), width, DISK_HEIGHT))

    pygame.display.flip()
    clock.tick(30)