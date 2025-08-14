import json
from agents.scraper_agent import ScraperAgent
from agents.grouping_agent import GroupingAgent
from agents.creative_agent import CreativeAgent
from agents.design_agent import DesignAgent
from agents.posting_agent import PostingAgent

if __name__ == "__main__":
    with open("config.json") as f:
        config = json.load(f)

    print("=== Running D2C Workflow ===")
    csv_path = ScraperAgent(config).run()
    grouped_path = GroupingAgent(config).run(csv_path)
    grouped_path = CreativeAgent(config).run(grouped_path)
    grouped_path = DesignAgent(config).run(grouped_path)
    PostingAgent(config).run(grouped_path)
    print("=== Workflow Complete ===")
