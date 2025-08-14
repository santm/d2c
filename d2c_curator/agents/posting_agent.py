import json
import os

class PostingAgent:
    def __init__(self, config):
        self.config = config

    def run(self, grouped_path):
        with open(grouped_path) as f:
            posts = json.load(f)

        checklist_path = os.path.join(self.config["output_dir"], "posting_checklist.txt")
        with open(checklist_path, "w") as f:
            for i, post in enumerate(posts):
                f.write(f"Post {i+1} ({post['category']}):\n")
                f.write(f"Caption: {post['caption']}\n")
                f.write(f"Images: {self.config['output_dir']}/post_{i+1}\n\n")
        print(f"Posting checklist created → {checklist_path}")
        return checklist_path
