#!/usr/bin/env python
"""
Test script to debug Lab 2 model loading - SIMPLIFIED VERSION
"""
import os
import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 80)
print("LAB 2 MODEL LOADING TEST - SIMPLIFIED")
print("=" * 80)

# Test 1: Check path
MODEL_PATH = r"C:\Users\tuduy\Documents\NLP\build_agent\checkpoints\final_model"
print(f"\n[1] Model path: {MODEL_PATH}")
print(f"    Exists: {os.path.exists(MODEL_PATH)}")

if os.path.exists(MODEL_PATH):
    files = os.listdir(MODEL_PATH)
    print(f"    Files: {files}")

# Test 2: Check libraries - direct import
print(f"\n[2] Required libraries:")
deps = {
    "torch": "2.1+",
    "transformers": "4.40+", 
    "accelerate": "0.30+",
    "pyyaml": "6.0+",
    "safetensors": "0.4+"
}

for lib, req in deps.items():
    try:
        mod = __import__(lib)
        ver = getattr(mod, "__version__", "?")
        print(f"    ✅ {lib}: {ver} (need {req})")
    except ImportError:
        print(f"    ❌ {lib}: NOT INSTALLED")

# Test 3: Load model with detailed steps
print(f"\n[3] Loading model...")
print(f"    Step 1: Import pipeline...")
try:
    from transformers import pipeline
    print(f"      ✅ Imported")
except Exception as e:
    print(f"      ❌ {e}")
    sys.exit(1)

print(f"    Step 2: Create pipeline (this may take 30-60 seconds)...")
try:
    model = pipeline(
        task="text-classification",
        model=MODEL_PATH,
        tokenizer=MODEL_PATH,
        return_all_scores=False,
        device=-1,  # CPU only
        model_kwargs={"low_cpu_mem_usage": True},  # Reduce memory usage
    )
    print(f"      ✅ Pipeline created")
except Exception as e:
    print(f"      ❌ {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Inference
print(f"\n[4] Testing inference...")
test_text = "I want to transfer money"
try:
    result = model(test_text)
    print(f"    Input: '{test_text}'")
    print(f"    Output: {result}")
    if isinstance(result, list) and result:
        print(f"    ✅ SUCCESS - Intent: {result[0]['label']}")
    else:
        print(f"    ❌ Unexpected format: {result}")
except Exception as e:
    print(f"    ❌ {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("TEST COMPLETE")
print("=" * 80)

