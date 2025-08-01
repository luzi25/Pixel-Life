import pygame
import threading
import time
from rgb_life_simulation import *
from pixel_inspector import PixelInspector

class RGBLifeWithInspector:
    def __init__(self):
        # Initialize pygame
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT + 100))
        pygame.display.set_caption("RGB Life Simulation - 64x32 (Click pixels to inspect)")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.screen = screen
        
        # Initialize simulation
        self.simulation = Simulation()
        
        # Initialize inspector
        self.inspector = PixelInspector()
        self.selected_pixel = None
        
        # Start inspector in separate thread
        self.inspector_thread = threading.Thread(target=self.inspector.start, daemon=True)
        self.inspector_thread.start()
        
        # Give inspector time to initialize
        time.sleep(1)
    
    def get_pixel_at_position(self, mouse_x: int, mouse_y: int) -> Optional[Pixel]:
        """Get pixel at mouse position"""
        # Convert mouse coordinates to matrix coordinates
        if mouse_y >= SCREEN_HEIGHT:  # Clicked in stats area
            return None
        
        matrix_x = mouse_x // PIXEL_SIZE
        matrix_y = mouse_y // PIXEL_SIZE
        
        if 0 <= matrix_x < MATRIX_WIDTH and 0 <= matrix_y < MATRIX_HEIGHT:
            obj = self.simulation.matrix[matrix_y][matrix_x]
            if isinstance(obj, Pixel):
                return obj
        
        return None
    
    def handle_pixel_events(self):
        """Track pixel events for inspector"""
        for pixel in self.simulation.pixels:
            pixel_id = self.inspector.assign_pixel_id(pixel)
            
            # Track moves
            if hasattr(pixel, '_last_position'):
                if (pixel.x, pixel.y) != pixel._last_position:
                    self.inspector.pixel_histories[pixel_id]['moves_made'] += 1
            pixel._last_position = (pixel.x, pixel.y)
            
            # Track food consumption
            if pixel.state == PixelState.EATING:
                if not hasattr(pixel, '_was_eating') or not pixel._was_eating:
                    self.inspector.pixel_histories[pixel_id]['food_consumed'] += 1
                    self.inspector.log_event(pixel_id, f"🍽️ Ate food at ({pixel.x}, {pixel.y})", 
                                           self.simulation.tick_count)
            pixel._was_eating = (pixel.state == PixelState.EATING)
            
            # Track mating
            if pixel.state == PixelState.MATING:
                if not hasattr(pixel, '_was_mating') or not pixel._was_mating:
                    self.inspector.pixel_histories[pixel_id]['matings'] += 1
                    self.inspector.log_event(pixel_id, f"💕 Mating at ({pixel.x}, {pixel.y})", 
                                           self.simulation.tick_count)
            pixel._was_mating = (pixel.state == PixelState.MATING)
            
            # Track health changes
            if hasattr(pixel, '_last_health'):
                if pixel.health < pixel._last_health - 5:
                    self.inspector.log_event(pixel_id, f"🩹 Health dropped to {pixel.health:.1f}", 
                                           self.simulation.tick_count)
                elif pixel.health > pixel._last_health + 10:
                    self.inspector.log_event(pixel_id, f"❤️ Health restored to {pixel.health:.1f}", 
                                           self.simulation.tick_count)
            pixel._last_health = pixel.health
            
            # Track energy critical states
            if hasattr(pixel, '_last_energy'):
                if pixel.energy < 20 and pixel._last_energy >= 20:
                    self.inspector.log_event(pixel_id, f"⚠️ Energy critically low ({pixel.energy:.1f})", 
                                           self.simulation.tick_count)
                elif pixel.energy >= 80 and pixel._last_energy < 80:
                    self.inspector.log_event(pixel_id, f"⚡ Energy high, ready to mate ({pixel.energy:.1f})", 
                                           self.simulation.tick_count)
            pixel._last_energy = pixel.energy
            
            # Track aging milestones
            if not hasattr(pixel, '_age_milestones'):
                pixel._age_milestones = set()
            
            age_percentage = pixel.age / pixel.genetics.lifespan
            milestones = [0.25, 0.5, 0.75, 0.9]
            for milestone in milestones:
                if age_percentage >= milestone and milestone not in pixel._age_milestones:
                    pixel._age_milestones.add(milestone)
                    self.inspector.log_event(pixel_id, 
                                           f"🎂 Reached {int(milestone*100)}% of lifespan (age {pixel.age})", 
                                           self.simulation.tick_count)
    
    def handle_deaths_and_births(self):
        """Track pixel deaths and births"""
        # Check for deaths
        for pixel in self.simulation.pixels:
            if hasattr(pixel, 'inspector_id') and not pixel.is_alive():
                pixel_id = pixel.inspector_id
                if not hasattr(pixel, '_death_logged'):
                    cause = "old age" if pixel.age >= pixel.genetics.lifespan else \
                           "starvation" if pixel.energy <= 0 else "health failure"
                    self.inspector.log_event(pixel_id, f"💀 Died from {cause} at age {pixel.age}", 
                                           self.simulation.tick_count)
                    pixel._death_logged = True
        
        # Track births (this would need modification to the main simulation reproduce method)
        # For now, we'll detect new pixels
        current_pixel_count = len(self.simulation.pixels)
        if hasattr(self, '_last_pixel_count'):
            if current_pixel_count > self._last_pixel_count:
                # New pixels were born
                new_pixels = current_pixel_count - self._last_pixel_count
                for pixel in self.simulation.pixels[-new_pixels:]:  # Last N pixels
                    if not hasattr(pixel, 'inspector_id'):
                        pixel_id = self.inspector.assign_pixel_id(pixel)
                        self.inspector.pixel_histories[pixel_id]['birth_tick'] = self.simulation.tick_count
                        self.inspector.log_event(pixel_id, f"👶 Born as {pixel.faction.value} faction", 
                                               self.simulation.tick_count)
        
        self._last_pixel_count = current_pixel_count
    
    def run(self):
        """Main game loop with inspector integration"""
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # Reset simulation
                        self.simulation = Simulation()
                        self.selected_pixel = None
                        self.inspector.update_pixel_info(None)
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:  # Left click
                        mouse_x, mouse_y = pygame.mouse.get_pos()
                        clicked_pixel = self.get_pixel_at_position(mouse_x, mouse_y)
                        
                        if clicked_pixel:
                            self.selected_pixel = clicked_pixel
                            print(f"Selected pixel at ({clicked_pixel.x}, {clicked_pixel.y})")
                        else:
                            self.selected_pixel = None
                            print("No pixel at clicked position")
            
            # Update simulation
            self.simulation.update()
            
            # Handle pixel events for inspector
            self.handle_pixel_events()
            self.handle_deaths_and_births()
            
            # Update inspector with selected pixel
            if self.selected_pixel and self.selected_pixel.is_alive():
                self.inspector.update_pixel_info(self.selected_pixel, self.simulation.tick_count)
            elif self.selected_pixel and not self.selected_pixel.is_alive():
                # Pixel died, keep showing its final info
                self.inspector.update_pixel_info(self.selected_pixel, self.simulation.tick_count)
                self.selected_pixel = None  # Clear selection after one update
            
            # Draw everything
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
    
    def draw(self):
        """Draw the simulation with selection highlight"""
        # Clear screen
        self.screen.fill(BLACK)
        
        # Draw matrix
        for y in range(MATRIX_HEIGHT):
            for x in range(MATRIX_WIDTH):
                obj = self.simulation.matrix[y][x]
                color = BLACK
                
                if isinstance(obj, Pixel):
                    if obj.faction == Faction.RED:
                        intensity = int(100 + (obj.energy / 100) * 155)
                        color = (intensity, 0, 0)
                    elif obj.faction == Faction.BLUE:
                        intensity = int(100 + (obj.energy / 100) * 155)
                        color = (0, 0, intensity)
                    else:  # YELLOW
                        intensity = int(100 + (obj.energy / 100) * 155)
                        color = (intensity, intensity, 0)
                    
                    # Special states
                    if obj.state == PixelState.EATING:
                        color = tuple(min(255, c + 50) for c in color)
                    elif obj.state == PixelState.MATING:
                        if self.simulation.tick_count % 10 < 5:
                            color = WHITE
                
                elif isinstance(obj, Food):
                    color = obj.get_color()
                
                pygame.draw.rect(self.screen, color, (x * PIXEL_SIZE, y * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE))
                
                # Highlight selected pixel
                if isinstance(obj, Pixel) and obj == self.selected_pixel:
                    pygame.draw.rect(self.screen, WHITE, 
                                   (x * PIXEL_SIZE, y * PIXEL_SIZE, PIXEL_SIZE, PIXEL_SIZE), 2)
        
        # Draw statistics
        y_offset = SCREEN_HEIGHT + 10
        stats_text = [
            f"Generation: {self.simulation.generation} | Tick: {self.simulation.tick_count}",
            f"Red: {self.simulation.stats['red_population']} | Blue: {self.simulation.stats['blue_population']} | Yellow: {self.simulation.stats['yellow_population']}",
            f"Total: {len(self.simulation.pixels)} pixels | Food: {len(self.simulation.food)}",
            f"Births: {self.simulation.stats['total_births']} | Deaths: {self.simulation.stats['total_deaths']}",
            "Click on pixels to inspect them | Press SPACE to reset"
        ]
        
        for i, text in enumerate(stats_text):
            rendered = self.font.render(text, True, WHITE)
            self.screen.blit(rendered, (10, y_offset + i * 20))

def main():
    print("Starting RGB Life Simulation with Inspector...")
    print("- Click on any pixel to see detailed information in the inspector window")
    print("- Inspector window should open automatically")
    print("- Press SPACE to reset simulation")
    
    app = RGBLifeWithInspector()
    app.run()

if __name__ == "__main__":
    main()