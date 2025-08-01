# RGB Life Simulation Prototype

## Overview
This prototype demonstrates the core concepts for the RGB Life ecosystem on a 64x32 matrix display.

## Features Implemented

### Core Simulation
- **64x32 matrix**: 2,048 total pixels with realistic population density
- **45 living pixels**: 15 per faction (Red/Blue/Yellow)
- **30 food sources**: Dynamic spawning and growth system
- **Real-time evolution**: Genetic traits passed to offspring with mutations

### Faction System
- **Red Faction**: Aggressive, fast, low cooperation
- **Blue Faction**: Balanced traits across all categories  
- **Yellow Faction**: Cooperative, slow, high social behavior

### Genetic Traits
- **Speed**: Movement rate (1-5)
- **Vision Range**: Detection distance (1-3)
- **Cooperation**: Social behavior (0-10)
- **Metabolism**: Energy consumption (1-5)
- **Lifespan**: Maximum age (200-800 ticks)

### Learning System
- **Memory**: Pixels remember successful food locations
- **Decision Making**: Simple neural network choosing actions
- **Social Learning**: Faction members influence each other
- **Adaptation**: Behaviors change based on success/failure

### Mutation Mechanics
- **10% mutation rate**: Per trait during reproduction
- **Trait inheritance**: Average of parent traits with variation
- **Faction inheritance**: Child adopts faction of more cooperative parent
- **Energy cost**: Reproduction requires 80+ energy, costs 30 energy

## How to Run

### Requirements
```bash
pip install pygame numpy
```

### Execution
```bash
cd D:/AI/notes/Project1/development/testing/
python rgb_life_simulation.py
```

### Controls
- **SPACE**: Reset simulation
- **Close Window**: Exit

## What to Observe

### Visual Indicators
- **Brightness**: Pixel energy level (dim = low energy, bright = high energy)
- **Flashing White**: Mating behavior
- **Brighter Colors**: Eating behavior
- **Color Intensity**: Health and energy status

### Behavioral Patterns
- **Red pixels**: Fast, erratic movement, individualistic
- **Blue pixels**: Balanced exploration and cooperation
- **Yellow pixels**: Slow, coordinated group movement

### Evolution Signs
- **Population shifts**: Successful factions grow, unsuccessful shrink
- **Movement patterns**: More efficient food-seeking over time
- **Reproduction rates**: Better-adapted pixels reproduce more
- **Territory formation**: Successful areas dominated by fit pixels

## Expected Timeline

### Early Stage (0-1000 ticks)
- Random exploration
- Basic survival learning
- Initial population establishment

### Middle Stage (1000-5000 ticks)
- Clear faction behaviors emerge
- Genetic advantages become visible
- Population cycles based on resources

### Late Stage (5000+ ticks)
- Optimized survival strategies
- Possible faction dominance
- Stable ecosystem or evolutionary pressure

## Technical Notes

### Performance
- **10 FPS**: Allows observation of individual behaviors
- **Memory efficient**: Each pixel stores minimal data
- **Real-time stats**: Population, births, deaths tracking

### Limitations
- Simplified neural network (6 inputs → decision)
- Limited environmental objects (food only)
- Basic mutation system (no complex genetic crossover)

## Next Development Steps
1. Add more environmental objects (obstacles, resources)
2. Implement complex neural networks
3. Add mobile app connectivity
4. Create family tree tracking
5. Expand to 64x32 physical RGB matrix display