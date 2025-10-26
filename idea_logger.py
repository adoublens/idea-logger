#!/usr/bin/env python3
"""
IDEA LOGGER - A tool to capture and organize project ideas
Saves ideas to a CSV file that can be imported into Google Sheets
"""

import csv
import os
from datetime import datetime
from typing import List, Dict

class IdeaLogger:
    def __init__(self, csv_file: str = "idea_log.csv"):
        self.csv_file = csv_file
        self.categories = [
            "Web App", 
            "Mobile App", 
            "Web/Mobile App", 
            "Physical Product"
        ]
        self.fieldnames = ["idea_name", "category", "description", "potential_features", "date_added"]
        
        # Create CSV file with headers if it doesn't exist
        if not os.path.exists(self.csv_file):
            self.create_csv_file()
    
    def create_csv_file(self):
        """Create a new CSV file with headers"""
        with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.fieldnames)
            writer.writeheader()
        print(f"Created new CSV file: {self.csv_file}")
    
    def display_categories(self):
        """Display available categories"""
        print("\nAvailable categories:")
        for i, category in enumerate(self.categories, 1):
            print(f"{i}. {category}")
    
    def get_category_choice(self) -> str:
        """Get category selection from user"""
        while True:
            try:
                choice = int(input("Select category (1-4): "))
                if 1 <= choice <= 4:
                    return self.categories[choice - 1]
                else:
                    print("Please enter a number between 1 and 4.")
            except ValueError:
                print("Please enter a valid number.")
    
    def get_idea_inputs(self) -> Dict[str, str]:
        """Get idea information from user"""
        print("\n" + "="*50)
        print("ENTER NEW IDEA")
        print("="*50)
        
        idea_name = input("Idea name: ").strip()
        while not idea_name:
            print("Idea name cannot be empty!")
            idea_name = input("Idea name: ").strip()
        
        self.display_categories()
        category = self.get_category_choice()
        
        description = input("One-line description: ").strip()
        while not description:
            print("Description cannot be empty!")
            description = input("One-line description: ").strip()
        
        print("Enter potential features (press Enter twice when done):")
        features = []
        while True:
            feature = input(f"Feature {len(features) + 1}: ").strip()
            if not feature:
                if features:  # Allow empty line to finish if at least one feature was added
                    break
                else:
                    print("Please enter at least one feature!")
                    continue
            features.append(feature)
        
        return {
            "idea_name": idea_name,
            "category": category,
            "description": description,
            "potential_features": "; ".join(features),
            "date_added": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def save_idea(self, idea_data: Dict[str, str]):
        """Save idea to CSV file"""
        try:
            with open(self.csv_file, 'a', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=self.fieldnames)
                writer.writerow(idea_data)
            print(f"\n✅ Idea '{idea_data['idea_name']}' saved successfully!")
        except Exception as e:
            print(f"\n❌ Error saving idea: {e}")
    
    def display_saved_ideas(self):
        """Display all saved ideas"""
        if not os.path.exists(self.csv_file):
            print("No ideas have been saved yet.")
            return
        
        try:
            with open(self.csv_file, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                ideas = list(reader)
                
            if not ideas:
                print("No ideas have been saved yet.")
                return
            
            print(f"\n📋 SAVED IDEAS ({len(ideas)} total)")
            print("="*60)
            
            for i, idea in enumerate(ideas, 1):
                print(f"\n{i}. {idea['idea_name']}")
                print(f"   Category: {idea['category']}")
                print(f"   Description: {idea['description']}")
                print(f"   Features: {idea['potential_features']}")
                print(f"   Added: {idea['date_added']}")
                print("-" * 40)
                
        except Exception as e:
            print(f"Error reading ideas: {e}")
    
    def run(self):
        """Main program loop"""
        print("🚀 IDEA LOGGER")
        print("Capture and organize your project ideas!")
        print(f"CSV file: {self.csv_file}")
        
        while True:
            print("\n" + "="*50)
            print("MAIN MENU")
            print("="*50)
            print("1. Add new idea")
            print("2. View saved ideas")
            print("3. Quit")
            
            choice = input("\nSelect option (1-3): ").strip()
            
            if choice == "1":
                idea_data = self.get_idea_inputs()
                self.save_idea(idea_data)
                
                # Ask if user wants to continue
                while True:
                    continue_choice = input("\nAdd another idea? (y/n): ").strip().lower()
                    if continue_choice in ['y', 'yes']:
                        break
                    elif continue_choice in ['n', 'no']:
                        break
                    else:
                        print("Please enter 'y' or 'n'.")
                
                if continue_choice in ['n', 'no']:
                    print("\nReturning to main menu...")
                    
            elif choice == "2":
                self.display_saved_ideas()
                
            elif choice == "3":
                print("\n👋 Thanks for using IDEA LOGGER!")
                print(f"Your ideas have been saved to: {self.csv_file}")
                print("You can now import this CSV file into Google Sheets!")
                break
                
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

def main():
    """Main function"""
    try:
        logger = IdeaLogger()
        logger.run()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

if __name__ == "__main__":
    main() 