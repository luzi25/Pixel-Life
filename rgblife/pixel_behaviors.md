# Pixel Behavior Categories

Given the 64x32 matrix limitation, here are different pixel types and their behaviors:

## Moving Pixels (Active Life Forms)

### Basic Movement
- **Random walker**: Moves in random directions when bored
- **Food seeker**: Moves toward nearest food source
- **Escape artist**: Flees from threats or overcrowded areas
- **Border hugger**: Prefers to move along edges of the matrix
- **Center seeker**: Gravitates toward the middle of the display

### Social Movement
- **Follower**: Trails behind other pixels of same faction
- **Leader**: Other pixels follow this one's movement patterns
- **Loner**: Actively avoids crowded areas
- **Pack hunter**: Groups with others to find food more efficiently
- **Territory guard**: Patrols a small area around food/nest

### Smart Movement
- **Path learner**: Remembers efficient routes to food
- **Obstacle avoider**: Learns to navigate around dead zones
- **Pattern maker**: Creates repetitive movement patterns (circles, lines)
- **Explorer**: Actively seeks unvisited matrix areas
- **Home returner**: Always returns to original spawn location

## Live Pixels (Interactive Life Forms)

### Communication
- **Signal sender**: Flashes bright to alert nearby faction members
- **Information relay**: Passes messages between distant pixels
- **Warning broadcaster**: Flashes red when detecting threats
- **Mating caller**: Special brightness pattern to attract mates
- **Food announcer**: Signals when finding large food sources

### Social Behaviors
- **Helper**: Shares food with hungry faction members
- **Protector**: Shields weaker pixels from environmental hazards
- **Teacher**: Demonstrates successful survival strategies to offspring
- **Cooperator**: Works with others to "build" structures
- **Mediator**: Reduces conflicts between aggressive pixels

### Learning Behaviors
- **Memory keeper**: Stores and recalls important locations
- **Experimenter**: Tries new movement patterns and behaviors
- **Mimic**: Copies successful behaviors from other pixels
- **Adapter**: Changes behavior based on environmental conditions
- **Strategist**: Plans multiple moves ahead for food gathering

## Stable Pixels (Environmental Elements)

### Food Types
- **Basic food**: Green pixel, provides standard nutrition
- **Mature food**: Bright green, high nutrition value
- **Rare food**: Blue food with special genetic benefits
- **Poison food**: Red food that damages health
- **Seed food**: When eaten, spawns more food nearby

### Structures (Built by Live Pixels)
- **Nest**: Safe zone where pixels can rest and recover energy
- **Wall**: Barrier that blocks movement (built collectively)
- **Bridge**: Allows crossing over obstacles or gaps
- **Beacon**: Bright landmark for navigation
- **Storage**: Collective food storage area

### Environmental Elements
- **Obstacle**: Permanent barrier that never moves
- **Hazard zone**: Area that slowly damages pixels over time
- **Energy well**: Location that slowly restores pixel energy
- **Breeding ground**: Special area that boosts reproduction success
- **Time portal**: Teleports pixels to random matrix location

## Special Behaviors Within 64x32 Constraints

### Brightness Variations
- **Panic mode**: Rapid flashing when critically low health
- **Age indicator**: Dimming brightness as pixel gets older
- **Energy display**: Brightness correlates with current energy level
- **Genetic strength**: Brighter pixels have better genetic traits
- **Mating readiness**: Special pulse pattern when ready to reproduce

### Color Communications
- **Health status**: Color intensity shows current health
- **Faction identity**: Base color determines faction membership
- **Emotional state**: Color shifts based on current activity
- **Warning system**: Color changes to alert about dangers
- **Achievement display**: Special colors for accomplished pixels

### Formation Behaviors
- **Chain builder**: Links with others to form lines across matrix
- **Circle maker**: Groups form defensive circles around food
- **Swarm behavior**: Multiple pixels move as coordinated group
- **Wall formation**: Pixels align to create barriers
- **Spiral creator**: Organized movement in spiral patterns

## Memory-Efficient Design Ideas

### Simple Rule Systems
- **Three-state decision**: Move toward food, flee danger, or rest
- **Binary choices**: Each pixel makes simple yes/no decisions
- **State machines**: Limited states (hungry, mating, exploring, resting)
- **Gradient following**: Move up/down brightness gradients
- **Timer-based actions**: Behaviors trigger after set time intervals

### Efficient Data Storage
- **Shared genetics**: Common traits stored once, referenced by multiple pixels
- **Event-based logging**: Only record significant changes, not every frame
- **Compressed history**: Store patterns rather than individual movements
- **Local knowledge**: Pixels only "know" about immediate neighbors
- **Simplified AI**: Basic neural networks with few nodes/connections