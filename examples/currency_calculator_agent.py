# How to run with uv:
#   uv run currency_calculator_agent.py
#
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "smolagents[litellm]",
# ]
# ///

"""A minimal custom-tool example: a CodeAgent that converts currencies.

The exchange rates below are fixed for illustration only. Replace them with a
live rate provider for real use.
"""

from smolagents import CodeAgent, LiteLLMModel, tool

# Indicative rates: 1 unit of the key currency = value in USD.
RATES_TO_USD = {
    "USD": 1.0,
    "EUR": 1.08,
    "GBP": 1.27,
    "JPY": 0.0067,
}


@tool
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert an amount between two currencies.

    Args:
        amount: The amount to convert.
        from_currency: Source currency code (USD, EUR, GBP, JPY).
        to_currency: Target currency code (USD, EUR, GBP, JPY).
    """
    source = from_currency.upper()
    target = to_currency.upper()
    if source not in RATES_TO_USD or target not in RATES_TO_USD:
        supported = ", ".join(sorted(RATES_TO_USD))
        return f"Unsupported currency. Supported codes: {supported}"
    usd_amount = amount * RATES_TO_USD[source]
    converted = usd_amount / RATES_TO_USD[target]
    return f"{amount} {source} = {converted:.2f} {target}"


def main() -> None:
    model = LiteLLMModel(model_id="mistral/mistral-small-latest")
    agent = CodeAgent(tools=[convert_currency], model=model)
    agent.run("How many euros is 250 US dollars?")


if __name__ == "__main__":
    main()
