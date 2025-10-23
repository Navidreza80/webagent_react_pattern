import argparse
from core.agent import ReActWebAgent

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--question", "-q", required=True)
    args = parser.parse_args()

    agent = ReActWebAgent()
    out = agent.answer(args.question)
    print(out)
