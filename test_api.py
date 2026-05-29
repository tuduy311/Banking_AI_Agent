import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# Test health
print("=== Testing /health ===")
resp = requests.get(f"{BASE_URL}/health")
print(resp.json())

# Test 4 examples
examples = [
    {"customer_id": "C001", "message": "My transfer failed 20 minutes ago and money was debited from my account"},
    {"customer_id": "C002", "message": "I opened my card 2 weeks ago but still not received"},
    {"customer_id": "C003", "message": "My account is blocked and I cannot login"},
    {"customer_id": "C004", "message": "I want a refund for unauthorized card transaction"},
]

for i, example in enumerate(examples, 1):
    print(f"\n=== Test {i}: {example['message'][:50]}... ===")
    resp = requests.post(f"{BASE_URL}/v1/agent/respond", json=example)
    data = resp.json()
    print(f"Intent: {data['intent']['intent']} (confidence: {data['intent']['confidence']})")
    print(f"Priority: {data['priority']['priority']}")
    print(f"Routing: {data['routing']['action']}")
    print(f"Intent Reason: {data['intent']['reason']}")