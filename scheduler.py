from collections import deque
from typing import Generator

from task import Task


class Scheduler:
    def __init__(self):
        self._queue = deque([])

    def __repr__(self):
        return f"{self._queue}"

    def create_task(self, coroutine: Generator):
        task = Task(coroutine)
        self._queue.append(task)

    def run_forever(self):
        while self._queue:
            task = self._queue.pop()
            try:
                task.run()
                self._queue.appendleft(task)
            except StopIteration as err:
                print(err.value)
