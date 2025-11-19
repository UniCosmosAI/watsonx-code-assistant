"""
Handles the logic for generating documentation for code blocks.
"""
from . import profiler

def generate_documentation_for_block(code_block: str, language: str) -> dict:
    """
    Generates a docstring/JSDoc for a given block of code.
    """
    # Prompt engineering is key here to ensure conventional styles.
    prompt = f"Generate a conventional docstring for the following {language} function. Only return the docstring content, nothing else.\n\n```\n{code_block}\n```"

    response = profiler.perform_inference(prompt={"text": prompt})
    return response
