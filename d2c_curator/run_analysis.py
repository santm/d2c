# run_analysis.py
from agents.analysis_agent import AnalysisAgent

if __name__ == "__main__":
    print("🚀 Running AnalysisAgent...")
    agent = AnalysisAgent(
        input_file="data/products_grouped.csv",
        output_file="data/products_analysis.csv"
    )
    result = agent.run()
    print("✅ Finished AnalysisAgent, output:", result)
