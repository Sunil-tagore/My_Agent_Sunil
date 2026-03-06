# agents/base.py
from abc import ABC, abstractmethod

class Agent(ABC):
    @abstractmethod
    def plan(self, observation):
        pass

    @abstractmethod
    def act(self, plan):
        pass

    @abstractmethod
    def observe(self, action_result):
        pass
