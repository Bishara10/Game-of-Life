import pygame
from random import randint
from constants import *

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen.fill((20, 20, 20))
clock = pygame.time.Clock()

neighbor_locations = [(-1, -1), (0, -1), (1, -1),
             (-1, 0), (1, 0),
             (-1, 1), (0, 1), (1, 1)]


def drawGrid(positions):
    for pos in positions:
        col, row = pos
        topleft = (col * TILE_SIZE, row * TILE_SIZE)
        pygame.draw.rect(screen, (255, 255, 255), (*topleft, TILE_SIZE, TILE_SIZE))

    for row in range(GRID_HEIGHT):
        pygame.draw.line(screen, (10, 10, 10), (0, row * TILE_SIZE), (SCREEN_WIDTH, row * TILE_SIZE))

    for col in range(GRID_WIDTH):
        pygame.draw.line(screen, (10, 10, 10), (col * TILE_SIZE, 0), (col * TILE_SIZE, SCREEN_HEIGHT))


def getNeighbors(pos: tuple[int, int]) -> set:
    col, row = pos
    neighbors = set()

    for neighborCol, neighborRow in neighbor_locations:
        npos_col, npos_row = col + neighborCol, row + neighborRow

        if not (0 <= npos_col < GRID_WIDTH and 0 <= npos_row < GRID_HEIGHT):
            continue

        neighbors.add((npos_col, npos_row))

    return neighbors

def evalAliveNeighbors(pos, alive_positions):
    pos_neighbors = getNeighbors(pos)
    alive_neighbors = 0

    for neighbor in pos_neighbors:
        if neighbor in alive_positions:
            alive_neighbors += 1

    return alive_neighbors


def evalRules(positions):
    all_positions_to_eval = positions

    for pos in positions:
        pos_neighbors = getNeighbors(pos)
        all_positions_to_eval = all_positions_to_eval.union(pos_neighbors)

    new_positions = all_positions_to_eval.copy()

    for pos in all_positions_to_eval:
        if pos not in positions:
            if not evalAliveNeighbors(pos, positions) == 3:
                new_positions.remove(pos)

        else:
            if not 2 <= evalAliveNeighbors(pos, positions) <= 3:
                new_positions.remove(pos)

    return new_positions

def addGlider(positions, pos):
    col, row = pos
    positions.add((col, row))
    positions.add((col+1, row+1))
    positions.add((col+1, row+2))
    positions.add((col+2, row))
    positions.add((col+2, row+1))

def main():
    positions = set()  # stores all live positions
    positions.add((10, 10))
    positions.add((10, 11))
    positions.add((10, 12))
    positions.add((9, 11))
    positions.add((11, 12))

    running  = True
    while running:
        clock.tick(FPS)
        screen.fill((20, 20, 20))
        # handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONUP:
                x, y = pygame.mouse.get_pos()
                col = x // TILE_SIZE
                row = y // TILE_SIZE
                positions.add((col,row))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    n = randint(1, GRID_WIDTH-2)
                    p = randint(1, GRID_HEIGHT-2)
                    addGlider(positions, (n, p))


        print(len(positions))
        drawGrid(positions)
        positions = evalRules(positions)




        pygame.display.update()


if __name__ == "__main__":
    main()
