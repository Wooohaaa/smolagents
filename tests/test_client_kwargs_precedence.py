"""client_kwargs values survive when explicit arguments are left at None."""

import os
from unittest.mock import patch

from smolagents import AzureOpenAIModel, OpenAIModel


def test_openai_client_kwargs_are_kept():
    kwargs = {
        "organization": "org-123",
        "project": "proj-abc",
        "max_retries": 7,
        "api_key": "sk-explicit",
        "base_url": "http://localhost:8000/v1",
    }
    model = OpenAIModel(model_id="gpt-4o-mini", client_kwargs=kwargs)

    assert model.client_kwargs["organization"] == "org-123"
    assert model.client_kwargs["project"] == "proj-abc"
    assert model.client_kwargs["api_key"] == "sk-explicit"
    assert model.client_kwargs["base_url"] == "http://localhost:8000/v1"
    assert model.client_kwargs["max_retries"] == 7
    assert "organization" in kwargs and kwargs["organization"] == "org-123"


def test_explicit_argument_overrides_client_kwargs():
    model = OpenAIModel(
        model_id="gpt-4o-mini",
        api_key="explicit-key",
        client_kwargs={"api_key": "from-kwargs", "max_retries": 2},
    )
    assert model.client_kwargs["api_key"] == "explicit-key"
    assert model.client_kwargs["max_retries"] == 2


def test_azure_does_not_mutate_caller_kwargs():
    kwargs = {"organization": "org-123"}
    with patch.dict(os.environ, {"AZURE_OPENAI_API_KEY": "dummy", "AZURE_OPENAI_ENDPOINT": "https://example.com", "OPENAI_API_VERSION": "2024-01-01"}):
        AzureOpenAIModel(model_id="gpt-4o", client_kwargs=kwargs)
    assert kwargs == {"organization": "org-123"}
