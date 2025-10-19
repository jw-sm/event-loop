from typing import Generator
import time
import uuid


# Task will encapsulate all coroutine stuff
class Task:
    def __init__(self, coroutine: Generator):
        self.id = uuid.uuid4()
        self._coroutine = coroutine
        self.val = None

    def __repr__(self):
        return f"{self.val}"

    def run(self):
        self.val = self._coroutine.send(self.val)
        return self.val
