import pygame
import tkinter as tk
from tkinter import ttk
import threading
from typing import Optional, Dict, List
from dataclasses import dataclass
from rgb_life_simulation import Pixel, Food, Faction, PixelState

class PixelInspector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("RGB Life - Pixel Inspector")
        self.root.geometry("500x700")
        self.root.configure(bg='black')
        
        # Current pixel being inspected
        self.current_pixel: Optional[Pixel] = None
        self.selected_pixel_id: Optional[int] = None
        
        # History tracking
        self.pixel_histories: Dict[int, List[Dict]] = {}
        self.next_pixel_id = 0
        
        self.setup_ui()
        
    def setup_ui(self):
        """Create the inspector UI"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='black')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(main_frame, text="Pixel Inspector", 
                              font=("Arial", 16, "bold"), 
                              fg='white', bg='black')
        title_label.pack(pady=(0, 10))
        
        # Selection info
        self.selection_label = tk.Label(main_frame, text="Click on a pixel to inspect", 
                                       font=("Arial", 10), 
                                       fg='gray', bg='black')
        self.selection_label.pack(pady=(0, 10))
        
        # Create notebook for tabs
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='black')
        style.configure('TNotebook.Tab', background='gray20', foreground='white')
        
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Basic Info Tab
        self.setup_basic_info_tab()
        
        # Genetics Tab
        self.setup_genetics_tab()
        
        # Life History Tab
        self.setup_history_tab()
        
        # Family Tree Tab
        self.setup_family_tab()
    
    def setup_basic_info_tab(self):
        """Setup basic information tab"""
        basic_frame = tk.Frame(self.notebook, bg='black')
        self.notebook.add(basic_frame, text="Basic Info")
        
        # Basic stats
        self.basic_labels = {}
        basic_stats = [
            "Pixel ID", "Faction", "Position", "Age", "Health", "Energy", 
            "Current State", "Action", "Reproduction Cooldown"
        ]
        
        for i, stat in enumerate(basic_stats):
            label = tk.Label(basic_frame, text=f"{stat}:", 
                           font=("Arial", 10, "bold"), 
                           fg='white', bg='black', anchor='w')
            label.grid(row=i, column=0, sticky='w', padx=5, pady=2)
            
            value_label = tk.Label(basic_frame, text="--", 
                                 font=("Arial", 10), 
                                 fg='lightgreen', bg='black', anchor='w')
            value_label.grid(row=i, column=1, sticky='w', padx=5, pady=2)
            
            self.basic_labels[stat] = value_label
    
    def setup_genetics_tab(self):
        """Setup genetics information tab"""
        genetics_frame = tk.Frame(self.notebook, bg='black')
        self.notebook.add(genetics_frame, text="Genetics")
        
        # Genetic traits
        self.genetics_labels = {}
        genetic_stats = [
            "Speed", "Vision Range", "Cooperation", "Metabolism", "Lifespan"
        ]
        
        for i, stat in enumerate(genetic_stats):
            label = tk.Label(genetics_frame, text=f"{stat}:", 
                           font=("Arial", 10, "bold"), 
                           fg='white', bg='black', anchor='w')
            label.grid(row=i, column=0, sticky='w', padx=5, pady=2)
            
            value_label = tk.Label(genetics_frame, text="--", 
                                 font=("Arial", 10), 
                                 fg='lightblue', bg='black', anchor='w')
            value_label.grid(row=i, column=1, sticky='w', padx=5, pady=2)
            
            # Progress bar for visual representation
            progress = ttk.Progressbar(genetics_frame, length=200, mode='determinate')
            progress.grid(row=i, column=2, sticky='w', padx=5, pady=2)
            
            self.genetics_labels[stat] = {'value': value_label, 'progress': progress}
        
        # Memory section
        memory_label = tk.Label(genetics_frame, text="Memory:", 
                               font=("Arial", 12, "bold"), 
                               fg='white', bg='black', anchor='w')
        memory_label.grid(row=len(genetic_stats)+1, column=0, columnspan=3, 
                         sticky='w', padx=5, pady=(10, 5))
        
        self.memory_text = tk.Text(genetics_frame, height=8, width=50, 
                                  bg='gray20', fg='white', font=("Courier", 9))
        self.memory_text.grid(row=len(genetic_stats)+2, column=0, columnspan=3, 
                             padx=5, pady=5)
    
    def setup_history_tab(self):
        """Setup life history tab"""
        history_frame = tk.Frame(self.notebook, bg='black')
        self.notebook.add(history_frame, text="Life History")
        
        # History stats
        self.history_labels = {}
        history_stats = [
            "Birth Tick", "Parents", "Children", "Food Consumed", 
            "Moves Made", "Matings", "Age at Death"
        ]
        
        for i, stat in enumerate(history_stats):
            label = tk.Label(history_frame, text=f"{stat}:", 
                           font=("Arial", 10, "bold"), 
                           fg='white', bg='black', anchor='w')
            label.grid(row=i, column=0, sticky='w', padx=5, pady=2)
            
            value_label = tk.Label(history_frame, text="--", 
                                 font=("Arial", 10), 
                                 fg='yellow', bg='black', anchor='w')
            value_label.grid(row=i, column=1, sticky='w', padx=5, pady=2)
            
            self.history_labels[stat] = value_label
        
        # Life events log
        events_label = tk.Label(history_frame, text="Life Events:", 
                               font=("Arial", 12, "bold"), 
                               fg='white', bg='black', anchor='w')
        events_label.grid(row=len(history_stats)+1, column=0, columnspan=2, 
                         sticky='w', padx=5, pady=(10, 5))
        
        # Events listbox with scrollbar
        events_frame = tk.Frame(history_frame, bg='black')
        events_frame.grid(row=len(history_stats)+2, column=0, columnspan=2, 
                         padx=5, pady=5, sticky='nsew')
        
        self.events_listbox = tk.Listbox(events_frame, height=15, width=60,
                                        bg='gray20', fg='white', 
                                        font=("Courier", 9))
        events_scrollbar = tk.Scrollbar(events_frame, orient=tk.VERTICAL, 
                                       command=self.events_listbox.yview)
        self.events_listbox.configure(yscrollcommand=events_scrollbar.set)
        
        self.events_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        events_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def setup_family_tab(self):
        """Setup family tree tab"""
        family_frame = tk.Frame(self.notebook, bg='black')
        self.notebook.add(family_frame, text="Family Tree")
        
        # Family info
        self.family_labels = {}
        family_stats = ["Generation", "Parents", "Siblings", "Children", "Descendants"]
        
        for i, stat in enumerate(family_stats):
            label = tk.Label(family_frame, text=f"{stat}:", 
                           font=("Arial", 10, "bold"), 
                           fg='white', bg='black', anchor='w')
            label.grid(row=i, column=0, sticky='w', padx=5, pady=2)
            
            value_label = tk.Label(family_frame, text="--", 
                                 font=("Arial", 10), 
                                 fg='pink', bg='black', anchor='w')
            value_label.grid(row=i, column=1, sticky='w', padx=5, pady=2)
            
            self.family_labels[stat] = value_label
        
        # Family tree visualization (simplified text-based)
        tree_label = tk.Label(family_frame, text="Family Tree:", 
                             font=("Arial", 12, "bold"), 
                             fg='white', bg='black', anchor='w')
        tree_label.grid(row=len(family_stats)+1, column=0, columnspan=2, 
                       sticky='w', padx=5, pady=(10, 5))
        
        self.family_tree_text = tk.Text(family_frame, height=20, width=60,
                                       bg='gray20', fg='white', 
                                       font=("Courier", 9))
        self.family_tree_text.grid(row=len(family_stats)+2, column=0, columnspan=2, 
                                  padx=5, pady=5)
    
    def assign_pixel_id(self, pixel: Pixel) -> int:
        """Assign unique ID to pixel and initialize history tracking"""
        if not hasattr(pixel, 'inspector_id'):
            pixel.inspector_id = self.next_pixel_id
            self.next_pixel_id += 1
            
            # Initialize history
            self.pixel_histories[pixel.inspector_id] = {
                'birth_tick': 0,  # Will be set by simulation
                'parents': [],
                'children': [],
                'food_consumed': 0,
                'moves_made': 0,
                'matings': 0,
                'events': [],
                'genetics_at_birth': {
                    'speed': pixel.genetics.speed,
                    'vision_range': pixel.genetics.vision_range,
                    'cooperation': pixel.genetics.cooperation,
                    'metabolism': pixel.genetics.metabolism,
                    'lifespan': pixel.genetics.lifespan
                }
            }
        
        return pixel.inspector_id
    
    def update_pixel_info(self, pixel: Optional[Pixel], tick_count: int = 0):
        """Update the inspector with current pixel information"""
        if not pixel:
            self.current_pixel = None
            self.selection_label.config(text="No pixel selected")
            self.clear_all_fields()
            return
        
        self.current_pixel = pixel
        pixel_id = self.assign_pixel_id(pixel)
        self.selected_pixel_id = pixel_id
        
        self.selection_label.config(text=f"Inspecting Pixel #{pixel_id}")
        
        # Update basic info
        self.update_basic_info(pixel, pixel_id, tick_count)
        
        # Update genetics
        self.update_genetics_info(pixel)
        
        # Update history
        self.update_history_info(pixel, pixel_id)
        
        # Update family tree
        self.update_family_info(pixel, pixel_id)
    
    def update_basic_info(self, pixel: Pixel, pixel_id: int, tick_count: int):
        """Update basic information tab"""
        faction_colors = {
            Faction.RED: "🔴 Red",
            Faction.BLUE: "🔵 Blue", 
            Faction.YELLOW: "🟡 Yellow"
        }
        
        state_descriptions = {
            PixelState.MOVING: "🚶 Moving",
            PixelState.EATING: "🍽️ Eating",
            PixelState.MATING: "💕 Mating",
            PixelState.RESTING: "😴 Resting",
            PixelState.DYING: "💀 Dying"
        }
        
        self.basic_labels["Pixel ID"].config(text=f"#{pixel_id}")
        self.basic_labels["Faction"].config(text=faction_colors.get(pixel.faction, "Unknown"))
        self.basic_labels["Position"].config(text=f"({pixel.x}, {pixel.y})")
        self.basic_labels["Age"].config(text=f"{pixel.age} / {pixel.genetics.lifespan}")
        self.basic_labels["Health"].config(text=f"{pixel.health:.1f}/100")
        self.basic_labels["Energy"].config(text=f"{pixel.energy:.1f}/100")
        self.basic_labels["Current State"].config(text=state_descriptions.get(pixel.state, "Unknown"))
        self.basic_labels["Reproduction Cooldown"].config(text=f"{pixel.reproduction_cooldown} ticks")
        
        # Determine current action based on energy and state
        if pixel.energy < 30:
            action = "🔍 Seeking food"
        elif pixel.energy > 80 and pixel.reproduction_cooldown == 0:
            action = "💘 Seeking mate"
        elif pixel.health < 50:
            action = "🏥 Resting"
        else:
            action = "🌍 Exploring"
        
        self.basic_labels["Action"].config(text=action)
    
    def update_genetics_info(self, pixel: Pixel):
        """Update genetics information tab"""
        genetics_data = {
            "Speed": (pixel.genetics.speed, 5),
            "Vision Range": (pixel.genetics.vision_range, 3),
            "Cooperation": (pixel.genetics.cooperation, 10),
            "Metabolism": (pixel.genetics.metabolism, 5),
            "Lifespan": (pixel.genetics.lifespan, 800)
        }
        
        for trait, (value, max_val) in genetics_data.items():
            self.genetics_labels[trait]['value'].config(text=str(value))
            progress_percent = (value / max_val) * 100
            self.genetics_labels[trait]['progress']['value'] = progress_percent
        
        # Update memory display
        self.memory_text.delete(1.0, tk.END)
        memory_info = f"Food Locations Remembered:\n"
        for i, (x, y) in enumerate(pixel.memory['food_locations'][-5:], 1):
            memory_info += f"  {i}. ({x}, {y})\n"
        
        memory_info += f"\nFaction Encounters:\n"
        memory_info += f"  Friendly: {pixel.memory['faction_encounters']['friendly']}\n"
        memory_info += f"  Hostile: {pixel.memory['faction_encounters']['hostile']}\n"
        
        self.memory_text.insert(1.0, memory_info)
    
    def update_history_info(self, pixel: Pixel, pixel_id: int):
        """Update life history tab"""
        if pixel_id not in self.pixel_histories:
            return
        
        history = self.pixel_histories[pixel_id]
        
        self.history_labels["Birth Tick"].config(text=str(history.get('birth_tick', 0)))
        self.history_labels["Parents"].config(text=str(len(history.get('parents', []))))
        self.history_labels["Children"].config(text=str(len(history.get('children', []))))
        self.history_labels["Food Consumed"].config(text=str(history.get('food_consumed', 0)))
        self.history_labels["Moves Made"].config(text=str(history.get('moves_made', 0)))
        self.history_labels["Matings"].config(text=str(history.get('matings', 0)))
        
        if not pixel.is_alive():
            self.history_labels["Age at Death"].config(text=str(pixel.age))
        else:
            self.history_labels["Age at Death"].config(text="Still alive")
        
        # Update events list
        self.events_listbox.delete(0, tk.END)
        for event in history.get('events', [])[-50:]:  # Last 50 events
            self.events_listbox.insert(tk.END, event)
        self.events_listbox.see(tk.END)  # Scroll to bottom
    
    def update_family_info(self, pixel: Pixel, pixel_id: int):
        """Update family tree tab"""
        if pixel_id not in self.pixel_histories:
            return
        
        history = self.pixel_histories[pixel_id]
        
        self.family_labels["Generation"].config(text="1")  # Simplified for now
        self.family_labels["Parents"].config(text=str(len(history.get('parents', []))))
        self.family_labels["Siblings"].config(text="Unknown")  # Would need more complex tracking
        self.family_labels["Children"].config(text=str(len(history.get('children', []))))
        self.family_labels["Descendants"].config(text="Unknown")  # Would need recursive counting
        
        # Simple family tree text
        self.family_tree_text.delete(1.0, tk.END)
        tree_text = f"Pixel #{pixel_id} Family Tree\n"
        tree_text += "=" * 30 + "\n\n"
        
        if history.get('parents'):
            tree_text += "Parents:\n"
            for parent_id in history['parents']:
                tree_text += f"  ├─ Pixel #{parent_id}\n"
            tree_text += "\n"
        
        tree_text += f"Current: Pixel #{pixel_id}\n"
        tree_text += f"  Faction: {pixel.faction.value.title()}\n"
        tree_text += f"  Age: {pixel.age}\n\n"
        
        if history.get('children'):
            tree_text += "Children:\n"
            for child_id in history['children']:
                tree_text += f"  ├─ Pixel #{child_id}\n"
        
        self.family_tree_text.insert(1.0, tree_text)
    
    def clear_all_fields(self):
        """Clear all information fields"""
        for label in self.basic_labels.values():
            label.config(text="--")
        
        for trait_data in self.genetics_labels.values():
            trait_data['value'].config(text="--")
            trait_data['progress']['value'] = 0
        
        self.memory_text.delete(1.0, tk.END)
        
        for label in self.history_labels.values():
            label.config(text="--")
        
        self.events_listbox.delete(0, tk.END)
        
        for label in self.family_labels.values():
            label.config(text="--")
        
        self.family_tree_text.delete(1.0, tk.END)
    
    def log_event(self, pixel_id: int, event: str, tick: int):
        """Log an event for a pixel"""
        if pixel_id in self.pixel_histories:
            timestamp = f"[Tick {tick:04d}]"
            full_event = f"{timestamp} {event}"
            self.pixel_histories[pixel_id]['events'].append(full_event)
    
    def start(self):
        """Start the inspector window"""
        self.root.mainloop()

if __name__ == "__main__":
    # Test the inspector independently
    inspector = PixelInspector()
    inspector.start()