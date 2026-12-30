# OpenAI-Compatible Provider

The harness supports OpenAI-compatible chat completion endpoints.

## Environment variables

- OPENAI_API_KEY: API credential.
- OPENAI_COMPATIBLE_BASE_URL: API base URL.
- OPENAI_COMPATIBLE_MODEL: Model identifier.
- LLM_TIMEOUT: Request timeout in seconds.

## Example

```python
import os

from src.providers import (
    OpenAICompatibleProvider,
    ProviderConfig,
)

provider = OpenAICompatibleProvider(
    ProviderConfig.from_env()
)

answer = provider.chat([
    {
        "role": "system",
        "content": "You are a helpful coding agent."
    },
    {
        "role": "user",
        "content": "Explain Python decorators."
    }
])

print(answer)
```

Never commit API keys or credentials.
