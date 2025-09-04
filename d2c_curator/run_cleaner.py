# run_cleaner.py
from agents.cleaner_agent import CleanerAgent

if __name__ == "__main__":
    cleaner = CleanerAgent()
    output_path = cleaner.run()
    print("Cleaner finished. File saved at:", output_path)
