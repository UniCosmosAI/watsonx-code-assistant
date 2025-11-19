"""
Simple feature flag system for beta releases.
"""

BETA_TESTERS = {
    "project_wide_context": ["test-user-123", "dev-user-456"]
}

def is_feature_enabled(feature_name: str, user_id: str) -> bool:
    """Checks if a feature is enabled for a given user."""
    if feature_name in BETA_TESTERS:
        return user_id in BETA_TESTERS[feature_name]
    return False
