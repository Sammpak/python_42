from abc import ABC, abstractmethod
from typing import Any


class Ingest_Error(Exception):
    def __init__(self, message: str = "Unknown ingest error") -> None:
        self.message = message
        super().__init__(self.message)


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._stack: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        return True

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._stack:
            raise Ingest_Error("Empty stack")
        value = self._stack.pop(0)
        rank = self._rank
        self._rank += 1
        return (rank, value)


# int, float, list of int & float
class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            for nbr in data:
                if isinstance(nbr, bool):
                    return False
                if not isinstance(nbr, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise Ingest_Error("Improper numeric data")
        items = [data] if isinstance(data, (int, float)) else data
        for nbr in items:
            self._stack.append(str(nbr))


# str, list of str
class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for c in data:
                if not isinstance(c, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise Ingest_Error("Improper text data")
        items = [data] if isinstance(data, str) else data
        for c in items:
            self._stack.append(c)


# dict of str -> str, list of such dicts
class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def _is_log(self, log: Any) -> bool:
        if not isinstance(log, dict):
            return False
        for key, value in log.items():
            if not isinstance(key, str) or not isinstance(value, str):
                return False
        return True

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self._is_log(data)
        if isinstance(data, list):
            for log in data:
                if not self._is_log(log):
                    return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise Ingest_Error("Improper log data")
        items = [data] if isinstance(data, dict) else data
        for log in items:
            level = log.get("log_level")
            message = log.get("log_message")
            if level is not None and message is not None:
                entry = f"{level}: {message}"
            else:
                entry = ", ".join(f"{k}: {v}" for k, v in log.items())
            self._stack.append(entry)


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior "
          "validation:")
    try:
        numeric.ingest("foo")
    except Ingest_Error as e:
        print(f"Got exception: {e}")
    print(f"Processing data: {[1, 2, 3, 4, 5]}")
    numeric.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values...")
    for _ in range(3):
        rank, value = numeric.output()
        print(f"Numeric value {rank}: {value}")

    print()
    print("Testing Text Processor...")
    text = TextProcessor()
    print(f"Trying to validate input '42': {text.validate(42)}")
    print("Processing data: ['Hello', 'Nexus', 'World']")
    text.ingest(['Hello', 'Nexus', 'World'])
    print("Extracting 1 value...")
    rank, value = text.output()
    print(f"Text value {rank}: {value}")

    print()
    print("Testing Log Processor...")
    log = LogProcessor()
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
    logs = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'},
    ]
    print(f"Processing data: {logs}")
    log.ingest(logs)
    print("Extracting 2 values...")
    for _ in range(2):
        rank, value = log.output()
        print(f"Log entry {rank}: {value}")
