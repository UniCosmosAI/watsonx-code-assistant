"""
This module implements the server-side caching layer.

GOAL: Reduce latency by caching responses for repetitive requests.
"""
# In-memory cache
_cache = {}

def get_cached_response(request_key: str):
    """
    Fetches a response from the cache.
    Returns None if the key is not found.
    """
    return _cache.get(request_key)

def set_cached_response(request_key: str, response: dict):
    """
    Stores a response in the cache.
    """
    _cache[request_key] = response

def generate_cache_key(payload: dict) -> str:
    """Generates a stable cache key from a request payload."""
    # This should be a robust hashing function in a real implementation
    return str(sorted(payload.items()))
