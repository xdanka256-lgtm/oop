from enum import Enum
from abc import ABC, abstractmethod

class LogLevel(Enum):
    INFO = 1
    ERROR = 2
    FATAL = 3

class Logger(ABC):
    def __init__(self, level):
        self.level = level
        self.next_logger = None

    @abstractmethod
    def write(self,message):
        pass

    def set_next(self, next_logger):
        self.next_logger = next_logger

    def handle (self, level, message):
        if level.value >= self.level.value:
            self.write(message)

        if self.next_logger is not None:
            self.next_logger.handle(level,message)

class ConsoleLogger(Logger):
    def write(self, message):
        print(message)

class FileLogger(Logger):
    def write(self, message):

        with open ('log.txt', 'a') as file:
            file.write(f"{message}\n")

class SMSLogger(Logger):
    def write(self, message):
        print(f"SMS sent to the administrator: {message}")
