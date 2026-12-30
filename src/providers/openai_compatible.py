from dataclasses import dataclass
import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


class ProviderError(RuntimeError):
    pass


@dataclass
class ProviderConfig:
    base_url: str = "https://api.openai.com/v1"
    model: str = "gpt-4o-mini"
    api_key: str = ""
    timeout: int = 60

    @classmethod
    def from_env(cls):
        return cls(
            base_url=os.getenv(
                "OPENAI_COMPATIBLE_BASE_URL",
                "https://api.openai.com/v1"
            ).rstrip("/"),
            model=os.getenv(
                "OPENAI_COMPATIBLE_MODEL",
                "gpt-4o-mini"
            ),
            api_key=os.getenv("OPENAI_API_KEY", ""),
            timeout=int(os.getenv("LLM_TIMEOUT", "60")),
        )


class OpenAICompatibleProvider:
    def __init__(self, config: ProviderConfig):
        self.config = config
        parsed = urlparse(config.base_url)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError("Invalid provider base URL")

        if not config.model.strip():
            raise ValueError("Model cannot be empty")

        if config.timeout <= 0:
            raise ValueError("Timeout must be positive")

    def chat(
        self,
        messages: list[dict[str, Any]],
        temperature: float = 0.2,
        max_tokens: int = 2048,
    ) -> str:
        if not self.config.api_key:
            raise ProviderError("OPENAI_API_KEY is not configured")

        if not messages:
            raise ValueError("Messages cannot be empty")

        if not 0 <= temperature <= 2:
            raise ValueError("Temperature must be between 0 and 2")

        if max_tokens <= 0:
            raise ValueError("max_tokens must be positive")

        for message in messages:
            if (
                not isinstance(message, dict)
                or message.get("role") not in (
                    "system", "user", "assistant"
                )
                or not isinstance(message.get("content"), str)
            ):
                raise ValueError("Invalid chat message structure")

        payload = {
            "model": self.config.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        request = Request(
            url=f"{self.config.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )

        try:
            with urlopen(
                request,
                timeout=self.config.timeout
            ) as response:
                data = json.loads(response.read().decode("utf-8"))

        except HTTPError as exc:
            raise ProviderError(
                f"Provider returned HTTP {exc.code}"
            ) from None
        except (URLError, TimeoutError) as exc:
            raise ProviderError(
                f"Provider connection failed: {type(exc).__name__}"
            ) from None
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ProviderError(
                "Provider returned invalid JSON"
            ) from None

        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise ProviderError(
                "Unexpected provider response structure"
            ) from None

        if not isinstance(content, str):
            raise ProviderError("Provider returned non-text content")

        return content
