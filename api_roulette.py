#!/usr/bin/env python3
"""API Deprecation Roulette - Because guessing is faster than reading docs."""

import random
import sys
from datetime import datetime
from typing import List, Dict

# Our "database" of API endpoints - because who needs real data?
# Format: {endpoint: (deprecated_date, replacement, works_on_prod)}
API_ENDPOINTS = {
    "/v1/users": ("2023-01-01", "/v2/users", True),
    "/v1/posts": ("2023-06-15", "/v2/posts", False),  # Docs lie!
    "/legacy/auth": ("2022-03-01", "/oauth2/token", True),
    "/beta/experimental": ("2024-12-31", "TBD", True),  # "Coming soon"
    "/graphql": (None, None, True),  # The one that actually works
    "/soap": ("2010-01-01", "REST", False),  # Ancient but still in prod
}


def spin_roulette(endpoint: str) -> Dict[str, str]:
    """Spin the wheel of API fortune! Returns random "helpful" advice."""
    
    if endpoint not in API_ENDPOINTS:
        return {
            "status": "404",
            "message": "Endpoint not found (just like the migration guide)",
            "advice": "Check the docs! (Just kidding, they're outdated)"
        }
    
    deprecated_date, replacement, works = API_ENDPOINTS[endpoint]
    
    # The magic happens here - random "helpful" responses
    responses = [
        f"Deprecated since {deprecated_date}. Use {replacement} (maybe)",
        f"Still works in prod! (For now...)",
        f"Docs say use {replacement}, but it returns 500",
        f"This endpoint now requires 3 new auth headers",
        f"Rate limit changed from 1000 to 10 requests/hour",
        f"JSON response format completely changed (no breaking changes!)",
    ]
    
    # Special responses for extra "fun"
    if not works:
        responses.append("BREAKING: Returns XML now (we're retro!)")
    if replacement == "TBD":
        responses.append("Migration path: ¯\\_(ツ)_/¯")
    
    return {
        "endpoint": endpoint,
        "status": "deprecated" if deprecated_date else "active",
        "message": random.choice(responses),
        "confidence": f"{random.randint(1, 100)}%",  # Because estimates are guesses
        "recommendation": "Try it and see what breaks!"
    }


def main():
    """Main function - because every script needs one."""
    print("🎰 API Deprecation Roulette 🎰")
    print("Spin the wheel of breaking changes!\n")
    
    if len(sys.argv) > 1:
        endpoint = sys.argv[1]
    else:
        # Pick a random endpoint - like your CI/CD pipeline!
        endpoint = random.choice(list(API_ENDPOINTS.keys()))
        print(f"No endpoint specified. Let's try: {endpoint}\n")
    
    result = spin_roulette(endpoint)
    
    print(f"Endpoint: {result['endpoint']}")
    print(f"Status: {result['status']}")
    print(f"Message: {result['message']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Recommendation: {result['recommendation']}")
    
    # Always end with optimism!
    print("\nGood luck! (You'll need it)")


if __name__ == "__main__":
    main()
