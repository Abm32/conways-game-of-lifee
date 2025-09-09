#!/usr/bin/env python3
"""
Conway's Game of Life implementation with pygame visualization.
"""

import pygame
import sys
import time
from typing import List, Tuple, Set
from patterns import PATTERNS


class GameOfLife:
    """Conway's Game of Life implementation."""
    
    def __init__(self, width: int = 80, height: int = 60, cell_size: int = 10):
        """
        Initialize the Game of Life.
        
        Args:
            width: Grid width in cells
            height: Grid height in cells
            cell_size: Size of each cell in pixels
        """
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.grid = [[False for _ in range(width)] for _ in range(height)]
        self.running = False
        self.generation = 0
        
        # Pygame setup
        pygame.init()
        self.screen_width = width * cell_size
        self.screen_height = height * cell_size + 50  # Extra space for UI
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Conway's Game of Life")
        
        # Colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GRAY = (128, 128, 128)
        self.GREEN = (0, 255, 0)
        
        # Font for UI
        self.font = pygame.font.Font(None, 24)
        
        self.clock = pygame.time.Clock()
    
    def get_neighbors(self, row: int, col: int) -> int:
        """
        Count the number of living neighbors for a cell.
        
        Args:
            row: Row index of the cell
            col: Column index of the cell
            
        Returns:
            Number of living neighbors
        """
        count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                new_row = (row + dr) % self.height
                new_col = (col + dc) % self.width
                
                if self.grid[new_row][new_col]:
                    count += 1
        
        return count
    
    def next_generation(self):
        """Calculate and apply the next generation of the game."""
        new_grid = [[False for _ in range(self.width)] for _ in range(self.height)]
        
        for row in range(self.height):
            for col in range(self.width):
                neighbors = self.get_neighbors(row, col)
                cell_alive = self.grid[row][col]
                
                # Apply Conway's Game of Life rules
                if cell_alive and neighbors in [2, 3]:
                    # Survival: cell stays alive
                    new_grid[row][col] = True
                elif not cell_alive and neighbors == 3:
                    # Birth: dead cell becomes alive
                    new_grid[row][col] = True
                # Otherwise cell dies or stays dead
        
        self.grid = new_grid
        self.generation += 1
    
    def clear_grid(self):
        """Clear all cells in the grid."""
        self.grid = [[False for _ in range(self.width)] for _ in range(self.height)]
        self.generation = 0
    
    def toggle_cell(self, row: int, col: int):
        """Toggle the state of a cell."""
        if 0 <= row < self.height and 0 <= col < self.width:
            self.grid[row][col] = not self.grid[row][col]
    
    def load_pattern(self, pattern_name: str, start_row: int = None, start_col: int = None):
        """
        Load a predefined pattern onto the grid.
        
        Args:
            pattern_name: Name of the pattern to load
            start_row: Starting row position (center if None)
            start_col: Starting column position (center if None)
        """
        if pattern_name not in PATTERNS:
            return
        
        pattern = PATTERNS[pattern_name]
        pattern_height = len(pattern)
        pattern_width = len(pattern[0]) if pattern else 0
        
        if start_row is None:
            start_row = (self.height - pattern_height) // 2
        if start_col is None:
            start_col = (self.width - pattern_width) // 2
        
        for row, pattern_row in enumerate(pattern):
            for col, cell in enumerate(pattern_row):
                grid_row = start_row + row
                grid_col = start_col + col
                if 0 <= grid_row < self.height and 0 <= grid_col < self.width:
                    self.grid[grid_row][grid_col] = bool(cell)
    
    def draw(self):
        """Draw the current state of the game."""
        self.screen.fill(self.BLACK)
        
        # Draw grid
        for row in range(self.height):
            for col in range(self.width):
                x = col * self.cell_size
                y = row * self.cell_size
                
                if self.grid[row][col]:
                    # Live cell
                    pygame.draw.rect(self.screen, self.WHITE, 
                                   (x, y, self.cell_size, self.cell_size))
                else:
                    # Dead cell (draw border only)
                    pygame.draw.rect(self.screen, self.GRAY, 
                                   (x, y, self.cell_size, self.cell_size), 1)
        
        # Draw UI information
        info_y = self.height * self.cell_size + 10
        
        # Generation counter
        gen_text = self.font.render(f"Generation: {self.generation}", True, self.WHITE)
        self.screen.blit(gen_text, (10, info_y))
        
        # Status
        status = "Running" if self.running else "Paused"
        status_text = self.font.render(f"Status: {status}", True, self.GREEN if self.running else self.WHITE)
        self.screen.blit(status_text, (200, info_y))
        
        # Controls
        controls_text = self.font.render("Space: Play/Pause | R: Reset | C: Clear | Q: Quit", True, self.GRAY)
        self.screen.blit(controls_text, (10, info_y + 25))
        
        pygame.display.flip()
    
    def handle_mouse_click(self, pos: Tuple[int, int]):
        """Handle mouse click to toggle cell state."""
        x, y = pos
        if y < self.height * self.cell_size:  # Only within the grid area
            col = x // self.cell_size
            row = y // self.cell_size
            self.toggle_cell(row, col)
    
    def run(self):
        """Main game loop."""
        # Load initial pattern (glider)
        self.load_pattern("glider")
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.running = not self.running
                    elif event.key == pygame.K_r:
                        self.clear_grid()
                        self.load_pattern("glider")
                    elif event.key == pygame.K_c:
                        self.clear_grid()
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
                    elif event.key == pygame.K_1:
                        self.clear_grid()
                        self.load_pattern("blinker")
                    elif event.key == pygame.K_2:
                        self.clear_grid()
                        self.load_pattern("glider")
                    elif event.key == pygame.K_3:
                        self.clear_grid()
                        self.load_pattern("pulsar")
                    elif event.key == pygame.K_4:
                        self.clear_grid()
                        self.load_pattern("gosper_glider_gun")
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        self.handle_mouse_click(event.pos)
            
            # Update game state
            if self.running:
                self.next_generation()
                time.sleep(0.1)  # Control simulation speed
            
            # Draw everything
            self.draw()
            self.clock.tick(60)  # 60 FPS


if __name__ == "__main__":
    game = GameOfLife()
    game.run()
