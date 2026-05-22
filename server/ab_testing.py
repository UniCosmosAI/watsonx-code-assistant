"""
This module contains logic for A/B testing different prompt engineering techniques.

GOAL: Experiment with prompts to improve suggestion quality.

Tasks:
1. Define multiple prompt "variants".
2. Implement logic to assign a variant to a user or request.
3. Track which variant was used for each request.
"""
import random

PROMPT_VARIANTS = {
    "A": "Complete the following code: {context}",
    "B": "You are an expert programmer. Continue the code snippet here: {context}",
}

def get_prompt_variant(user_id: str) -> tuple[str, str]:
    """Selects a prompt variant for the user."""
    # Simple logic: assign variant based on a hash of the user_id or randomly.
    variant_name = random.choice(list(PROMPT_VARIANTS.keys()))
    return variant_name, PROMPT_VARIANTS[variant_name]
