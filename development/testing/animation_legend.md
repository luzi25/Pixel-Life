# RGB Life Simulation - Animation Legend

## Pixel Colors & Behaviors

### Faction Colors
- **Red Pixels**: Aggressive faction
  - Base color: Red (intensity varies with energy)
  - Traits: Fast movement, low cooperation, high metabolism
  - Behavior: Tends to move quickly, less likely to share resources

- **Blue Pixels**: Balanced faction  
  - Base color: Blue (intensity varies with energy)
  - Traits: Moderate in all aspects
  - Behavior: Well-rounded survival strategy

- **Yellow Pixels**: Cooperative faction
  - Base color: Yellow (intensity varies with energy)  
  - Traits: Slow movement, high cooperation, low metabolism
  - Behavior: Shares food locations, works together

### Energy Indicators
- **Dim colors**: Low energy (below 50)
- **Bright colors**: High energy (above 80)
- **Medium colors**: Moderate energy (50-80)

### Special Animations

#### Eating Behavior
- **Brighter than normal**: Pixel is currently eating food
- **Color boost**: +50 to all RGB values when consuming food
- **Duration**: Lasts for 1 simulation tick

#### Mating Behavior
- **Flashing white**: Pixel is in mating process
- **Pattern**: Alternates between faction color and white every 5 ticks
- **Trigger**: When two compatible pixels are adjacent and have energy >80

#### Dying Process
- **Gradual dimming**: As health/energy decreases
- **Final fade**: Pixel disappears when health reaches 0

## Food System

### Food Colors
- **Dark Green (0,100,0)**: Young food (maturity 0-30)
  - Nutrition value: 20-25
- **Medium Green (0,200,0)**: Mature food (maturity 30-70)  
  - Nutrition value: 25-35
- **Bright Green (0,255,0)**: Fully mature food (maturity 70-100)
  - Nutrition value: 35-40

### Food Growth
- **Gradual brightening**: Food becomes brighter as it matures
- **Growth rate**: +1 maturity per tick
- **Spawn rate**: 10% chance per tick for new food

## Genetic Traits Visualization

### Movement Patterns
- **Fast, erratic movement**: High speed genes (Red faction tendency)
- **Steady, purposeful movement**: Balanced genes (Blue faction)
- **Slow, coordinated movement**: High cooperation genes (Yellow faction)

### Vision Range Effects
- **Direct pathing to food**: High vision range (can see food from distance)
- **Random exploration**: Low vision range (must stumble upon resources)

### Cooperation Behaviors
- **Clustering**: High cooperation pixels stay near faction members
- **Resource sharing**: Cooperative pixels lead others to food sources
- **Mutual aid**: Help weak faction members survive

## Learning Indicators

### Memory System
- **Efficient pathing**: Pixels remember successful food locations
- **Return patterns**: Pixels revisit previously successful areas
- **Avoidance behavior**: Learn to avoid areas where they lost energy

### Decision Making
- **Energy-based priorities**: 
  - Low energy (<30): Seek food aggressively
  - High energy (>80): Seek mates or explore
  - Medium energy: Balanced exploration and resource gathering

### Social Learning
- **Following behavior**: Less successful pixels follow successful ones
- **Faction coordination**: Same-color pixels move in similar patterns
- **Territory formation**: Successful areas become faction territories

## Statistics Display

### Real-time Counters
- **Generation**: Current evolutionary generation
- **Tick**: Simulation time steps
- **Population**: Live count per faction (Red/Blue/Yellow)
- **Total Population**: All living pixels
- **Food Count**: Available food sources
- **Births/Deaths**: Cumulative reproduction and mortality

### Performance Indicators
- **Population stability**: Consistent numbers indicate balanced ecosystem
- **Faction dominance**: One color overwhelming others shows evolutionary advantage
- **Extinction events**: Population drops to near zero

## Controls
- **SPACE**: Reset simulation to initial state
- **Close window**: Exit simulation

## Expected Behaviors

### Early Simulation (Ticks 0-1000)
- Random movement as pixels explore
- Initial food consumption and population growth
- Basic faction territories start forming

### Mid Simulation (Ticks 1000-5000)  
- Clear behavioral patterns emerge
- Genetic advantages become visible
- Population cycles (boom/bust) based on resources

### Late Simulation (Ticks 5000+)
- Evolved behaviors dominate
- Optimal genetic combinations spread
- Stable ecosystem or dominant faction emerges

## Troubleshooting

### No Movement
- Check if all pixels have died (energy = 0)
- Press SPACE to reset if population extinct

### Population Explosion
- Normal behavior if abundant food
- Population will self-regulate as resources become scarce

### Single Faction Dominance
- Expected outcome if one faction has superior genetics
- Reset and observe different evolutionary paths