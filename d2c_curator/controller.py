# controller.py
from agents.scraper_agent import ScraperAgent
from agents.cleaner_agent import CleanerAgent
from agents.grouping_agent import GroupingAgent
from agents.design_agent import DesignAgent
from agents.reel_agent import ReelAgent

if __name__ == "__main__":
    print("=== Running D2C Workflow ===")
    csv_path = ScraperAgent().run()
    clean_path = CleanerAgent().run()   # returns cleaned file path
    grouped_path = GroupingAgent(input_file=clean_path).run()
    # Generate images
    images = DesignAgent().run(grouped_path)
    # Make Reel
    reel = ReelAgent().run(images, music_path="assets/music.mp3")
    print("=== Workflow Complete ===")
