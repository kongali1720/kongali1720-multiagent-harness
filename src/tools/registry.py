from typing import Any, Callable

class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Callable[..., Any]] = {}

    def register(self, name: str, handler: Callable[..., Any]) -> None:
        if not name or name in self._tools:
            raise ValueError(f"Invalid or duplicate tool: {name}")
        if not callable(handler):
            raise TypeError("Tool handler must be callable")
        self._tools[name] = handler

    def execute(self, name: str, arguments: dict) -> Any:
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")
        return self._tools[name](**arguments)

    def list_tools(self) -> list[str]:
        return sorted(self._tools)
