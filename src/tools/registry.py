import inspect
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

    def execute(
        self,
        name: str,
        arguments: dict,
        *,
        workspace_path: str | None = None,
    ) -> Any:
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")

        handler = self._tools[name]
        kwargs = dict(arguments)

        if workspace_path is not None:
            try:
                parameters = inspect.signature(handler).parameters
                accepts_workspace = (
                    "workspace_path" in parameters
                    or any(
                        p.kind == inspect.Parameter.VAR_KEYWORD
                        for p in parameters.values()
                    )
                )
            except (TypeError, ValueError):
                accepts_workspace = False

            if accepts_workspace:
                if "workspace_path" in kwargs:
                    raise ValueError(
                        "Tool arguments cannot override workspace_path"
                    )
                kwargs["workspace_path"] = workspace_path

        return handler(**kwargs)

    def list_tools(self) -> list[str]:
        return sorted(self._tools)
