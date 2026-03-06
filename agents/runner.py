# agents/runner.py
import argparse
from agents.base import Agent

class DummyAgent(Agent):
    def plan(self, observation):
        return "Plan: Do something"

    def act(self, plan):
        return "Action: Executing plan"

    def observe(self, action_result):
        return "Observation: Action completed"

def main():
    parser = argparse.ArgumentParser(description="Run a dummy agent loop")
    parser.add_argument("observation", help="Initial observation")
    args = parser.parse_args()

    agent = DummyAgent()
    observation = args.observation

    while True:
        plan = agent.plan(observation)
        action = agent.act(plan)
        observation = agent.observe(action)

if __name__ == "__main__":
    main()
