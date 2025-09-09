# Conway's Game of Life

A Python implementation of Conway's Game of Life cellular automaton simulation.

## Description

Conway's Game of Life is a zero-player game, meaning that its evolution is determined by its initial state, requiring no further input. One interacts with the Game of Life by creating an initial configuration and observing how it evolves.

## Rules

The game follows these simple rules:

1. **Underpopulation**: Any live cell with fewer than two live neighbors dies
2. **Survival**: Any live cell with two or three live neighbors lives on to the next generation
3. **Overpopulation**: Any live cell with more than three live neighbors dies
4. **Reproduction**: Any dead cell with exactly three live neighbors becomes a live cell

## Usage

```bash
python game_of_life.py
```

### Controls
- `Space`: Start/Pause the simulation
- `R`: Reset the grid (loads glider)
- `C`: Clear the grid
- `Q`: Quit the application
- `Mouse Click`: Toggle cell state (alive/dead)
- `1`: Load Blinker pattern
- `2`: Load Glider pattern
- `3`: Load Pulsar pattern
- `4`: Load Gosper Glider Gun pattern

## Requirements

- Python 3.6+
- pygame

## Installation

```bash
pip install pygame
```

## Example Patterns

The simulation includes several classic patterns:
- **Blinker**: A simple oscillator
- **Glider**: A pattern that moves across the grid
- **Gosper Glider Gun**: Creates an infinite stream of gliders
- **Pulsar**: A period-3 oscillator

## License

MIT License
