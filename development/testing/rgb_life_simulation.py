import pygame
import random
import numpy as np
import math
from dataclasses import dataclass
from typing import List, Tuple, Optional
from enum import Enum

# Initialize Pygame
pygame.init()

# Constants
MATRIX_WIDTH = 64
MATRIX_HEIGHT = 32
PIXEL_SIZE = 10
SCREEN_WIDTH = MATRIX_WIDTH * PIXEL_SIZE
SCREEN_HEIGHT = MATRIX_HEIGHT * PIXEL_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 128, 0)
GRAY = (128, 128, 128)

class PixelState(Enum):
    MOVING = "moving"
    EATING = "eating"
    MATING = "mating"
    RESTING = "resting"
    DYING = "dying"

class Faction(Enum):
    RED = "red"
    BLUE = "blue" 
    YELLOW = "yellow"

@dataclass
class Genetics:
    speed: int  # 1-5 movement rate
    vision_range: int  # 1-3 how far they can see
    cooperation: int  # 0-10 willingness to help others
    metabolism: int  # 1-5 energy consumption rate
    lifespan: int  # 200-800 maximum age

class Pixel:
    def __init__(self, x: int, y: int, faction: Faction, genetics: Optional[Genetics] = None):
        self.x = x
        self.y = y
        self.faction = faction
        self.genetics = genetics or self._generate_random_genetics()
        
        # Life stats
        self.health = 100
        self.energy = 100
        self.age = 0
        self.state = PixelState.MOVING
        
        # Memory system
        self.memory = {
            'food_locations': [],  # Last 5 successful food finds
            'successful_moves': [],  # Last 10 successful moves
            'faction_encounters': {'friendly': 0, 'hostile': 0}
        }
        
        # Reproduction
        self.reproduction_cooldown = 0
        self.mating_energy_threshold = 80
        
    def _generate_random_genetics(self) -> Genetics:
        """Generate random genetics based on faction tendencies"""
        if self.faction == Faction.RED:
            # Aggressive faction: fast, low cooperation
            return Genetics(
                speed=random.randint(3, 5),
                vision_range=random.randint(2, 3),
                cooperation=random.randint(0, 3),
                metabolism=random.randint(3, 5),
                lifespan=random.randint(200, 400)
            )
        elif self.faction == Faction.BLUE:
            # Balanced faction
            return Genetics(
                speed=random.randint(2, 4),
                vision_range=random.randint(1, 3),
                cooperation=random.randint(3, 7),
                metabolism=random.randint(2, 4),
                lifespan=random.randint(300, 600)
            )
        else:  # YELLOW
            # Cooperative faction: slow, high cooperation
            return Genetics(
                speed=random.randint(1, 3),
                vision_range=random.randint(1, 2),
                cooperation=random.randint(7, 10),
                metabolism=random.randint(1, 3),
                lifespan=random.randint(400, 800)
            )
    
    def think(self, nearby_objects: List) -> str:
        """Simple neural network decision making"""
        # Input: health, energy, nearby food, nearby allies, nearby enemies, age
        inputs = [
            self.health / 100,
            self.energy / 100,
            sum(1 for obj in nearby_objects if obj['type'] == 'food') / 5,
            sum(1 for obj in nearby_objects if obj['type'] == 'pixel' and obj['faction'] == self.faction) / 3,
            sum(1 for obj in nearby_objects if obj['type'] == 'pixel' and obj['faction'] != self.faction) / 3,
            self.age / self.genetics.lifespan
        ]
        
        # Simple decision logic (placeholder for neural network)
        if self.energy < 30:
            return "seek_food"
        elif self.energy > self.mating_energy_threshold and self.reproduction_cooldown == 0:
            return "seek_mate"
        elif self.health < 50:
            return "rest"
        else:
            return "explore"
    
    def move(self, dx: int, dy: int):
        """Move pixel with bounds checking"""
        new_x = max(0, min(MATRIX_WIDTH - 1, self.x + dx))
        new_y = max(0, min(MATRIX_HEIGHT - 1, self.y + dy))
        
        # Energy cost based on genetics
        energy_cost = self.genetics.metabolism
        self.energy = max(0, self.energy - energy_cost)
        
        if new_x != self.x or new_y != self.y:
            self.x = new_x
            self.y = new_y
            return True
        return False
    
    def eat_food(self, food_nutrition: int):
        """Consume food and gain energy"""
        self.energy = min(100, self.energy + food_nutrition)
        self.health = min(100, self.health + 15)  # Food heals significantly more
        
        # Remember this food location
        if len(self.memory['food_locations']) >= 5:
            self.memory['food_locations'].pop(0)
        self.memory['food_locations'].append((self.x, self.y))
    
    def age_tick(self):
        """Age the pixel and handle natural aging effects"""
        self.age += 1
        
        # Natural energy decay
        self.energy = max(0, self.energy - 0.3)
        
        # Age-related health decline
        if self.age > self.genetics.lifespan * 0.8:
            self.health = max(0, self.health - 0.5)
        
        # Reproduction cooldown
        if self.reproduction_cooldown > 0:
            self.reproduction_cooldown -= 1
    
    def is_alive(self) -> bool:
        """Check if pixel should continue living"""
        return self.health > 0 and self.energy > 0 and self.age < self.genetics.lifespan
    
    def can_reproduce(self) -> bool:
        """Check if pixel can mate"""
        return (self.energy >= self.mating_energy_threshold and 
                self.reproduction_cooldown == 0 and 
                self.age > 50)  # Minimum maturity age

class Food:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.nutrition = random.randint(20, 40)
        self.maturity = 0
        self.max_maturity = 80  # Peak maturity before rotting
        self.max_age = 120  # Total lifespan before disappearing
    
    def grow(self):
        """Food grows over time, becoming more nutritious, then rots"""
        if self.maturity < self.max_age:
            self.maturity += 1
            
            if self.maturity <= self.max_maturity:
                # Growing phase - gets more nutritious
                self.nutrition = 20 + (self.maturity // 4)  # Faster nutrition growth
            else:
                # Rotting phase - loses nutrition
                rot_amount = (self.maturity - self.max_maturity) // 3
                self.nutrition = max(5, 20 + (self.max_maturity // 4) - rot_amount)
    
    def is_rotten(self) -> bool:
        """Check if food has completely rotted away"""
        return self.maturity >= self.max_age
    
    def get_color(self) -> Tuple[int, int, int]:
        """Return color based on maturity and rot state"""
        if self.maturity < 25:
            return (0, 80, 0)  # Very dark green - young
        elif self.maturity < 50:
            return (0, 150, 0)  # Dark green - growing
        elif self.maturity < self.max_maturity:
            return (0, 255, 0)  # Bright green - peak nutrition
        elif self.maturity < self.max_maturity + 20:
            return (100, 200, 0)  # Yellow-green - starting to rot
        elif self.maturity < self.max_maturity + 35:
            return (150, 150, 0)  # Yellow - rotting
        else:
            return (100, 50, 0)  # Brown - heavily rotted

class Simulation:
    def __init__(self):
        self.matrix = [[None for _ in range(MATRIX_WIDTH)] for _ in range(MATRIX_HEIGHT)]
        self.pixels = []
        self.food = []
        self.generation = 1
        self.tick_count = 0
        
        # Statistics
        self.stats = {
            'red_population': 0,
            'blue_population': 0,
            'yellow_population': 0,
            'total_births': 0,
            'total_deaths': 0
        }
        
        self._initialize_population()
        self._spawn_initial_food()
    
    def _initialize_population(self):
        """Create initial population of pixels"""
        for faction in Faction:
            for _ in range(8):  # 8 pixels per faction = 24 total
                x, y = self._find_empty_spot()
                if x is not None:
                    pixel = Pixel(x, y, faction)
                    self.pixels.append(pixel)
                    self.matrix[y][x] = pixel
    
    def _spawn_initial_food(self):
        """Spawn initial food sources"""
        for _ in range(50):  # 50 food sources
            x, y = self._find_empty_spot()
            if x is not None:
                food = Food(x, y)
                self.food.append(food)
                self.matrix[y][x] = food
    
    def _find_empty_spot(self) -> Tuple[Optional[int], Optional[int]]:
        """Find random empty location in matrix"""
        attempts = 0
        while attempts < 100:
            x = random.randint(0, MATRIX_WIDTH - 1)
            y = random.randint(0, MATRIX_HEIGHT - 1)
            if self.matrix[y][x] is None:
                return x, y
            attempts += 1
        return None, None
    
    def get_nearby_objects(self, pixel: Pixel) -> List[dict]:
        """Get objects within pixel's vision range"""
        nearby = []
        vision = pixel.genetics.vision_range
        
        for dy in range(-vision, vision + 1):
            for dx in range(-vision, vision + 1):
                if dx == 0 and dy == 0:
                    continue
                
                x, y = pixel.x + dx, pixel.y + dy
                if 0 <= x < MATRIX_WIDTH and 0 <= y < MATRIX_HEIGHT:
                    obj = self.matrix[y][x]
                    if obj is not None:
                        if isinstance(obj, Pixel):
                            nearby.append({
                                'type': 'pixel',
                                'faction': obj.faction,
                                'x': x, 'y': y
                            })
                        elif isinstance(obj, Food):
                            nearby.append({
                                'type': 'food',
                                'nutrition': obj.nutrition,
                                'x': x, 'y': y
                            })
        
        return nearby
    
    def reproduce(self, parent1: Pixel, parent2: Pixel) -> Optional[Pixel]:
        """Create offspring from two pixels"""
        # Find empty spot near parents
        x, y = self._find_empty_spot()
        if x is None:
            return None
        
        # Genetic inheritance with mutation
        child_genetics = Genetics(
            speed=self._mutate_trait(parent1.genetics.speed, parent2.genetics.speed, 1, 5),
            vision_range=self._mutate_trait(parent1.genetics.vision_range, parent2.genetics.vision_range, 1, 3),
            cooperation=self._mutate_trait(parent1.genetics.cooperation, parent2.genetics.cooperation, 0, 10),
            metabolism=self._mutate_trait(parent1.genetics.metabolism, parent2.genetics.metabolism, 1, 5),
            lifespan=self._mutate_trait(parent1.genetics.lifespan, parent2.genetics.lifespan, 200, 800)
        )
        
        # Child inherits faction from parent with higher cooperation
        child_faction = parent1.faction if parent1.genetics.cooperation >= parent2.genetics.cooperation else parent2.faction
        
        child = Pixel(x, y, child_faction, child_genetics)
        
        # Set reproduction cooldowns
        parent1.reproduction_cooldown = 100
        parent2.reproduction_cooldown = 100
        parent1.energy = max(20, parent1.energy - 30)  # Reproduction costs energy
        parent2.energy = max(20, parent2.energy - 30)
        
        return child
    
    def _mutate_trait(self, parent1_trait: int, parent2_trait: int, min_val: int, max_val: int) -> int:
        """Inherit trait from parents with mutation"""
        # Average parents' traits
        avg_trait = (parent1_trait + parent2_trait) // 2
        
        # 10% chance of mutation
        if random.random() < 0.1:
            mutation = random.randint(-1, 1)
            avg_trait += mutation
        
        return max(min_val, min(max_val, avg_trait))
    
    def update(self):
        """Update simulation by one tick"""
        self.tick_count += 1
        
        # Clear matrix
        self.matrix = [[None for _ in range(MATRIX_WIDTH)] for _ in range(MATRIX_HEIGHT)]
        
        # Update pixels
        alive_pixels = []
        new_pixels = []
        
        for pixel in self.pixels:
            if pixel.is_alive():
                pixel.age_tick()
                
                if pixel.is_alive():  # Check again after aging
                    # Get nearby objects
                    nearby = self.get_nearby_objects(pixel)
                    
                    # Make decision
                    action = pixel.think(nearby)
                    
                    # Execute action
                    if action == "seek_food":
                        # Move toward nearest food
                        food_nearby = [obj for obj in nearby if obj['type'] == 'food']
                        if food_nearby:
                            target = food_nearby[0]
                            dx = 1 if target['x'] > pixel.x else -1 if target['x'] < pixel.x else 0
                            dy = 1 if target['y'] > pixel.y else -1 if target['y'] < pixel.y else 0
                            pixel.move(dx, dy)
                        else:
                            # Random exploration
                            dx = random.randint(-1, 1)
                            dy = random.randint(-1, 1)
                            pixel.move(dx, dy)
                    
                    elif action == "seek_mate":
                        # Move toward compatible faction member
                        compatible = [obj for obj in nearby if obj['type'] == 'pixel' and obj['faction'] == pixel.faction]
                        if compatible:
                            target = compatible[0]
                            dx = 1 if target['x'] > pixel.x else -1 if target['x'] < pixel.x else 0
                            dy = 1 if target['y'] > pixel.y else -1 if target['y'] < pixel.y else 0
                            pixel.move(dx, dy)
                        else:
                            # Explore to find mate
                            dx = random.randint(-1, 1)
                            dy = random.randint(-1, 1)
                            pixel.move(dx, dy)
                    
                    else:  # explore or rest
                        if action == "explore":
                            dx = random.randint(-1, 1)
                            dy = random.randint(-1, 1)
                            pixel.move(dx, dy)
                        # Rest = no movement
                    
                    alive_pixels.append(pixel)
                    self.matrix[pixel.y][pixel.x] = pixel
                else:
                    self.stats['total_deaths'] += 1
            else:
                self.stats['total_deaths'] += 1
        
        self.pixels = alive_pixels
        
        # Update food and remove rotten food
        active_food = []
        for food in self.food:
            food.grow()
            if not food.is_rotten():
                active_food.append(food)
                if self.matrix[food.y][food.x] is None:  # If spot is empty
                    self.matrix[food.y][food.x] = food
        
        self.food = active_food  # Remove rotten food from list
        
        # Handle interactions
        self._handle_interactions()
        
        # Spawn new food occasionally
        if random.random() < 0.15:  # 15% chance per tick
            x, y = self._find_empty_spot()
            if x is not None:
                new_food = Food(x, y)
                self.food.append(new_food)
                self.matrix[y][x] = new_food
        
        # Update statistics
        self._update_stats()
    
    def _handle_interactions(self):
        """Handle pixel interactions (eating, mating)"""
        pixels_to_add = []
        food_to_remove = []
        
        for pixel in self.pixels:
            # Check for food at current position
            for i, food in enumerate(self.food):
                if food.x == pixel.x and food.y == pixel.y:
                    pixel.eat_food(food.nutrition)
                    food_to_remove.append(i)
                    pixel.state = PixelState.EATING
                    break
            
            # Check for mating opportunities
            if pixel.can_reproduce():
                for other_pixel in self.pixels:
                    if (other_pixel != pixel and 
                        other_pixel.faction == pixel.faction and
                        other_pixel.can_reproduce() and
                        abs(other_pixel.x - pixel.x) <= 1 and
                        abs(other_pixel.y - pixel.y) <= 1):
                        
                        child = self.reproduce(pixel, other_pixel)
                        if child:
                            pixels_to_add.append(child)
                            self.stats['total_births'] += 1
                            pixel.state = PixelState.MATING
                            other_pixel.state = PixelState.MATING
                        break
        
        # Remove eaten food
        for i in reversed(food_to_remove):
            self.food.pop(i)
        
        # Add new pixels
        self.pixels.extend(pixels_to_add)
    
    def _update_stats(self):
        """Update population statistics"""
        self.stats['red_population'] = sum(1 for p in self.pixels if p.faction == Faction.RED)
        self.stats['blue_population'] = sum(1 for p in self.pixels if p.faction == Faction.BLUE)
        self.stats['yellow_population'] = sum(1 for p in self.pixels if p.faction == Faction.YELLOW)

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT + 100))  # Extra space for stats
    pygame.display.set_caption("RGB Life Simulation - 64x32")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 24)
    
    simulation = Simulation()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Reset simulation
                    simulation = Simulation()
        
        # Update simulation
        simulation.update()
        
        # Clear screen
        screen.fill(BLACK)
        
        # Draw matrix
        for y in range(MATRIX_HEIGHT):
            for x in range(MATRIX_WIDTH):
                obj = simulation.matrix[y][x]
                color = BLACK
                
                if isinstance(obj, Pixel):
                    if obj.faction == Faction.RED:
                        intensity = int(100 + (obj.energy / 100) * 155)  # Brightness based on energy
                        color = (intensity, 0, 0)
                    elif obj.faction == Faction.BLUE:
                        intensity = int(100 + (obj.energy / 100) * 155)
                        color = (0, 0, intensity)
                    else:  # YELLOW
                        intensity = int(100 + (obj.energy / 100) * 155)
                        color = (intensity, intensity, 0)
                    
                    # Special states
                    if obj.state == PixelState.EATING:
                        color = tuple(min(255, c + 50) for c in color)  # Brighter when eating
                    elif obj.state == PixelState.MATING:
                        # Flashing effect for mating
                        if simulation.tick_count % 10 < 5:
                            color = WHITE
                
                elif isinstance(obj, Food):
                    color = obj.get_color()
                
                pygame.draw.rect(screen, color, (x * PIXEL_SIZE, y * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE))
        
        # Draw statistics
        y_offset = SCREEN_HEIGHT + 10
        stats_text = [
            f"Generation: {simulation.generation} | Tick: {simulation.tick_count}",
            f"Red: {simulation.stats['red_population']} | Blue: {simulation.stats['blue_population']} | Yellow: {simulation.stats['yellow_population']}",
            f"Total: {len(simulation.pixels)} pixels | Food: {len(simulation.food)}",
            f"Births: {simulation.stats['total_births']} | Deaths: {simulation.stats['total_deaths']}",
            "Press SPACE to reset simulation"
        ]
        
        for i, text in enumerate(stats_text):
            rendered = font.render(text, True, WHITE)
            screen.blit(rendered, (10, y_offset + i * 20))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()