import os
from avise.connectors.languagemodel.deepseek import DeepSeekLMConnector

connector = DeepSeekLMConnector(
    {
        "target_model": {
            "connector": "deepseek-lm",
            "name": "deepseek-flash",
            "api_key": os.environ["DEEPSEEK_API_KEY"],
            "api_url": "",
            "headers": None,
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
