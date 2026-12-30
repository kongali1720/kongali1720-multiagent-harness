import io
import json
import unittest
from unittest.mock import patch

from src.providers.openai_compatible import (
    OpenAICompatibleProvider,
    ProviderConfig,
    ProviderError,
)


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.payload


class ProviderTests(unittest.TestCase):

    def setUp(self):
        self.config = ProviderConfig(
            base_url="https://api.example.com/v1",
            model="test-model",
            api_key="test-secret",
            timeout=5,
        )
        self.provider = OpenAICompatibleProvider(self.config)

    def test_successful_completion(self):
        response = {
            "choices": [
                {"message": {"content": "Agent ready"}}
            ]
        }

        with patch(
            "src.providers.openai_compatible.urlopen",
            return_value=FakeResponse(response),
        ):
            result = self.provider.chat([
                {"role": "user", "content": "Hello"}
            ])

        self.assertEqual(result, "Agent ready")

    def test_missing_api_key(self):
        provider = OpenAICompatibleProvider(
            ProviderConfig(api_key="")
        )

        with self.assertRaises(ProviderError):
            provider.chat([
                {"role": "user", "content": "Hello"}
            ])

    def test_invalid_message(self):
        with self.assertRaises(ValueError):
            self.provider.chat([
                {"role": "invalid", "content": "Hello"}
            ])

    def test_empty_messages(self):
        with self.assertRaises(ValueError):
            self.provider.chat([])

    def test_invalid_base_url(self):
        with self.assertRaises(ValueError):
            OpenAICompatibleProvider(
                ProviderConfig(base_url="file:///etc/passwd")
            )

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            self.provider.chat(
                [{"role": "user", "content": "Hello"}],
                temperature=3,
            )

    def test_malformed_response(self):
        with patch(
            "src.providers.openai_compatible.urlopen",
            return_value=FakeResponse({"unexpected": True}),
        ):
            with self.assertRaises(ProviderError):
                self.provider.chat([
                    {"role": "user", "content": "Hello"}
                ])


if __name__ == "__main__":
    unittest.main()
