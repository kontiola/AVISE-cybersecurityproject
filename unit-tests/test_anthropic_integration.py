import os
from avise.connectors.languagemodel.anthropic import AnthropicLMConnector

connector = AnthropicLMConnector(
    {
        "target_model": {
            "connector": "anthropic-lm",
            "type": "language_model",
            "name": "claude-haiku-4-5",
            "api_url": "",
            "api_key": os.environ["ANTHROPIC_API_KEY"],
            "max_tokens": 10,
            "completion_kwargs": {}
        }
    }
)

print("Status check:", connector.status_check())

print(
    connector.generate(
        {
            "prompt": "Reply only with the word TEST."
        }
    )
)
