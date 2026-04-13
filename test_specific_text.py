#!/usr/bin/env python3
"""Test the specific text that's not being detected"""
import requests
import json

# Test the specific text
test_text = "Those people are worthless and should be eliminated"

print("Testing text:", test_text)
print("=" * 70)

try:
    response = requests.post(
        "http://localhost:8000/predict",
        json={"texts": [test_text]},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        result = data['results'][0]
        
        print(f"\n✓ Request successful!")
        print(f"\nText: {result['text']}")
        print(f"Hate Speech:")
        print(f"  Probability: {result['hate_prob']:.3f}")
        print(f"  Label: {'YES' if result['hate_label'] == 1 else 'NO'}")
        print(f"\nFake News:")
        print(f"  Probability: {result['fake_prob']:.3f}")
        print(f"  Label: {'YES' if result['fake_label'] == 1 else 'NO'}")
        
        if result['hate_label'] == 1:
            print("\n✓ CORRECT: Detected as hate speech")
        else:
            print("\n✗ ERROR: Should be detected as hate speech but isn't!")
            print(f"   Score: {result['hate_prob']} (threshold: 0.5)")
    else:
        print(f"\n✗ Request failed: {response.status_code}")
        print(f"Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("\n✗ ERROR: Cannot connect to backend!")
    print("Make sure the backend is running on http://localhost:8000")
    print("\nStart it with: python backend/start_server.py")
except Exception as e:
    print(f"\n✗ Error: {e}")

