# Pixel Learning System & Genetic Traits

## Learning Mechanisms

### Experience-Based Learning
- **Reinforcement learning**: Successful actions get stronger "memory weights"
- **Pattern recognition**: Pixels learn food spawn locations and timing
- **Behavioral adaptation**: Adjust movement patterns based on survival success
- **Social learning**: Copy behaviors from successful faction members
- **Environmental mapping**: Build mental maps of safe/dangerous areas

### Memory Systems
- **Short-term memory**: Remember last 10-20 actions and their outcomes
- **Long-term memory**: Permanent storage of critical survival information
- **Spatial memory**: Remember locations of food, dangers, and allies
- **Social memory**: Track which pixels helped/harmed them
- **Genetic memory**: Inherited knowledge passed from parents

### Learning Examples
- **Food timing**: Learn when/where food typically spawns
- **Predator patterns**: Recognize movement patterns of aggressive pixels
- **Cooperation rewards**: Learn that sharing food leads to protection
- **Energy conservation**: Discover optimal rest/activity cycles
- **Route optimization**: Find shortest paths to resources

## Additional Genetic Traits

### Physical Traits
- **Speed**: Movement rate across the matrix (1-10 pixels per turn)
- **Endurance**: How long pixel can move before needing rest (50-200 ticks)
- **Metabolism**: Energy consumption rate (1-5 energy per tick)
- **Lifespan**: Maximum age before natural death (500-2000 ticks)
- **Recovery rate**: How fast health regenerates when resting (1-5 health per tick)

### Cognitive Traits
- **Learning rate**: How quickly pixel adapts to new information (0.1-1.0 multiplier)
- **Memory capacity**: How much information pixel can store (10-100 events)
- **Intelligence**: Problem-solving ability and decision quality (1-10 scale)
- **Curiosity**: Tendency to explore vs stay in known safe areas (0-10 scale)
- **Focus**: Ability to stick to goals vs get distracted (1-10 scale)

### Social Traits
- **Cooperation**: Willingness to help faction members (0-10 scale)
- **Leadership**: Likelihood others will follow this pixel (0-10 scale)
- **Trust**: How quickly pixel accepts help from others (0-10 scale)
- **Aggression**: Tendency to compete vs avoid conflict (0-10 scale)
- **Empathy**: Ability to recognize others' needs (0-10 scale)

### Survival Traits
- **Risk tolerance**: Willingness to venture into dangerous areas (0-10 scale)
- **Resource efficiency**: How much nutrition gained from food (50-150% multiplier)
- **Adaptability**: Ability to survive in harsh conditions (0-10 scale)
- **Stress resistance**: Performance under pressure (0-10 scale)
- **Reproduction drive**: Frequency of mating attempts (0-10 scale)

## Learning Implementation

### Neural Network Structure
```
Input Layer (8 nodes):
- Current health (0-100)
- Current energy (0-100)
- Nearby food count (0-8)
- Nearby ally count (0-8)
- Nearby enemy count (0-8)
- Age percentage (0-100)
- Last action success (0/1)
- Environmental danger level (0-10)

Hidden Layer (6 nodes):
- Pattern recognition nodes
- Memory processing nodes
- Decision weighting nodes

Output Layer (5 nodes):
- Move North/South/East/West
- Rest/Stay still
- Signal to allies
- Seek food
- Attempt reproduction
```

### Learning Algorithm
1. **Action taken**: Pixel chooses behavior based on current neural network
2. **Outcome evaluation**: Measure success (gained energy, avoided death, found mate)
3. **Weight adjustment**: Strengthen connections that led to success
4. **Memory update**: Store important experiences for future reference
5. **Knowledge sharing**: Pass successful strategies to offspring

### Memory Storage (Efficient for 64x32)
```
Pixel Memory Structure:
- food_locations: [(x,y), success_rate] - max 10 locations
- danger_zones: [(x,y), threat_level] - max 5 locations  
- ally_behaviors: [action_type, success_rate] - max 5 patterns
- successful_actions: [situation, action, outcome] - max 20 experiences
- parent_knowledge: inherited successful strategies
```

## Mutation System

### Genetic Mutation Types
- **Point mutations**: Small random changes to individual traits (±1-5%)
- **Crossover mutations**: Combine traits from both parents differently
- **Amplification**: Randomly boost one trait significantly (+20-50%)
- **Suppression**: Randomly reduce one trait significantly (-20-50%)
- **Novel traits**: Very rare chance of completely new trait values

### Mutation Rates
- **Base mutation rate**: 5-10% chance per trait per birth
- **Environmental pressure**: Higher mutation rates in harsh conditions
- **Population density**: More mutations when overcrowded
- **Parental age**: Older parents have higher mutation rates
- **Stress-induced**: Parents under stress produce more varied offspring

### Intelligent Mutation
- **Beneficial bias**: Slight tendency toward traits that help survival
- **Population diversity**: Encourage mutations that increase genetic variety
- **Adaptive pressure**: Mutations more likely in struggling traits
- **Balancing selection**: Prevent any single trait from becoming too dominant

### Mutation Examples
```
Parent Traits:
Speed: 5, Vision: 7, Intelligence: 6, Cooperation: 8

Possible Offspring:
Child 1: Speed: 6(+1), Vision: 7, Intelligence: 5(-1), Cooperation: 9(+1)
Child 2: Speed: 3(-2), Vision: 9(+2), Intelligence: 6, Cooperation: 8
Child 3: Speed: 5, Vision: 7, Intelligence: 10(+4 rare boost), Cooperation: 6(-2)
```

## Trait Interactions

### Synergistic Combinations
- **High Intelligence + High Memory**: Exceptional learning ability
- **High Speed + High Vision**: Excellent scout/explorer
- **High Cooperation + High Communication**: Natural leader
- **High Endurance + High Recovery**: Tank-like survivability
- **High Learning Rate + High Curiosity**: Rapid adaptation

### Trade-offs
- **High Speed**: Requires more energy (higher metabolism)
- **Large Memory**: Slower decision making (processing overhead)
- **High Intelligence**: Longer to reach maturity
- **High Cooperation**: Vulnerable to exploitation by selfish pixels
- **High Aggression**: Burns more energy, shorter lifespan

## Evolution Tracking

### Generational Improvements
- **Average trait progression**: Track faction improvements over time
- **Breakthrough moments**: Record pixels with exceptional trait combinations
- **Adaptation events**: Document responses to environmental changes
- **Genetic bottlenecks**: Track when populations nearly went extinct
- **Speciation**: When sub-groups develop distinct trait patterns

### Success Metrics
- **Survival rate**: Percentage reaching reproductive age
- **Reproduction success**: Average offspring per pixel
- **Resource efficiency**: Energy gained vs spent ratios
- **Learning speed**: How quickly new behaviors are adopted
- **Adaptation time**: Response speed to environmental changes