import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Grid size
GRID_SIZE = 50

# Probability of a cell being alive initially
PROB_ALIVE = .2

def initialize_grid(size, prob_alive):
    """Initialize the grid randomly with live and dead cells."""
    return np.random.choice([0, 1], size=(size, size), p=[1 - prob_alive, prob_alive])

def update_grid(grid):
    """Apply the rules of Conway's Game of Life to update the grid."""
    new_grid = grid.copy()
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            # Count live neighbors
            neighbors = grid[max(0, i-1):min(i+2, grid.shape[0]), max(0, j-1):min(j+2, grid.shape[1])]
            live_neighbors = np.sum(neighbors) - grid[i, j]

            # Apply rules
            if grid[i, j] == 1 and (live_neighbors < 2 or live_neighbors > 3):
                new_grid[i, j] = 0  # Cell dies
            elif grid[i, j] == 0 and live_neighbors == 3:
                new_grid[i, j] = 1  # Cell becomes alive
    return new_grid

def animate(frame, img, grid):
    """Update function for animation."""
    new_grid = update_grid(grid)

        # Check if grid has stopped changing
    if np.array_equal(grid, new_grid):
        print("No activity detected. Restarting simulation...")
        new_grid = initialize_grid(GRID_SIZE, PROB_ALIVE)
        
    img.set_data(new_grid)
    grid[:] = new_grid[:]  # Update grid in place
    return img,

# Initialize grid
grid = initialize_grid(GRID_SIZE, PROB_ALIVE)

# Set up plot
fig, ax = plt.subplots()
img = ax.imshow(grid, cmap="gray", interpolation="nearest")

# Animate
ani = animation.FuncAnimation(fig, animate, fargs=(img, grid), frames=100, interval=100, save_count=50)

plt.show()
