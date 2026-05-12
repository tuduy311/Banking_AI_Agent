# Banking AI Agent - AI-Powered Customer Support System

A complete **agentic pipeline** for handling banking customer support issues using Lab2 fine-tuned intent detection, Ollama LLM-powered drafting, and intelligent routing.

## Project Overview

This project implements an **AI-powered customer support agent** for banking domain with:

- **6-Node Agentic Pipeline**: Intent Detection → Priority Classification → Policy Retrieval → Draft Generation → Validation → Routing
- **Lab2 Fine-Tuned Model**: 77-intent classifier for accurate banking intent detection
- **LLM-Powered Drafting**: Ollama (gpt-oss:20b) for natural, warm customer responses
- **Intelligent Routing**: Automatic decisions to send reply, ask for more info, or escalate to human support
- **Full Trace Visualization**: Complete audit trail of all processing steps

## System Architecture

```
Customer Message
    ↓
[Intent Node] - Lab2 model (77 intents) → beneficiary_not_allowed
    ↓
[Priority Node] - keyword-based → high/medium/low
    ↓
[Policy Node] - maps intent to policy → POL-001 (Transfer Failure)
    ↓
[Draft Node] - Ollama LLM → natural response
    ↓
[Validation Node] - checks confidence + missing info
    ↓
[Router Node] - send_reply / ask_more_info / escalate
    ↓
Agent Response (with full trace)
```

## Quick Start

### Prerequisites
- Python 3.9+
- Google Colab account (for Ollama + Pinggy)
- Windows PowerShell or bash terminal

### Installation

1. **Clone and setup**
```bash
cd c:\Users\tuduy\Documents\NLP\build_agent
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. **Verify Lab2 checkpoint exists**
```bash
Test-Path .\checkpoints\final_model\model.safetensors
# Should return: True
```

3. **Setup Ollama + Pinggy** 
   - Run Ollama on Google Colab
   - Create Pinggy tunnel: `ssh -p 443 -R0:localhost:11434 qr@a.pinggy.io`
   - Copy public URL

4. **Configure environment**
```bash
python scripts\set_ollama_env.py http://your-pinggy-url.a.free.pinggy.link
```

5. **Start server**
```bash
python run.py
# Server runs on http://127.0.0.1:8000
```

6. **Run test scenarios**
```bash
python scripts\run_all_scenarios.py
```

## Project Structure

```
build_agent/
├── README.md                      # This file
├── DEMO.md                        # Detailed Vietnamese setup guide
├── requirements.txt               # Python dependencies
├── run.py                         # Entry point
├── .env                           # Configuration (auto-generated)
├── .env.example                   # Configuration template
│
├── app/
│   ├── main.py                    # FastAPI setup
│   ├── core/
│   │   ├── settings.py            # Configuration loader
│   │   └── schemas.py             # Pydantic models
│   ├── data/
│   │   ├── policies.py            # Policy definitions + intent mapping
│   │   └── label_intent_map.py    # LABEL_X → intent name mapping
│   ├── clients/
│   │   ├── base.py                # LLM client interface
│   │   └── ollama_client.py       # Ollama API client
│   ├── nodes/
│   │   ├── intent_node.py         # Lab2 model inference
│   │   ├── priority_node.py       # Priority classification
│   │   ├── policy_node.py         # Policy retrieval
│   │   ├── draft_node.py          # LLM-powered drafting
│   │   ├── validation_node.py     # Response validation
│   │   └── router_node.py         # Routing decision
│   └── agent/
│       └── orchestrator.py        # Main workflow controller
│
├── scripts/
│   ├── test_agent_request.py      # Single request test
│   ├── run_all_scenarios.py       # Batch test (4 scenarios)
│   └── set_ollama_env.py          # Auto-configure .env
│
├── examples/
│   └── sample_requests.json       # Test scenarios
│
├── checkpoints/
│   ├── final_model/               # Lab2 checkpoint
│   │   ├── config.json
│   │   ├── model.safetensors
│   │   ├── tokenizer.json
│   │   └── tokenizer_config.json
│   └── label_mapping.json         # 77 intent label mapping
│
└── Ollama-Pinggy.ipynb            # Colab setup notebook
```

## Configuration

### `.env` Variables

```bash
# Intent Model
INTENT_MODEL_PATH=C:\Users\tuduy\Documents\NLP\build_agent\checkpoints\final_model
INTENT_MODEL_ID=lab2-intent-v1
INTENT_MIN_CONFIDENCE=0.55

# LLM (Ollama)
ENABLE_LLM_DRAFTING=true
OLLAMA_BASE_URL=http://your-pinggy-url.a.free.pinggy.link  
GENERATION_MODEL=gpt-oss:20b
```

## API Endpoints

### Health Check
```bash
GET /health
# Response: {"status":"ok"}
```

### Agent Request
```bash
POST /v1/agent/respond
Content-Type: application/json

{
  "customer_id": "C001",
  "message": "My transfer failed 20 minutes ago and money was debited from my account"
}
```

### Response Structure
```json
{
  "intent": {
    "intent": "beneficiary_not_allowed",
    "confidence": 0.52,
    "model_id": "lab2-intent-v1",
    "reason": "Predicted by Lab2 model checkpoint"
  },
  "priority": {
    "priority": "medium",
    "reason": "Service issue detected but no critical risk signal."
  },
  "policy": {
    "policy_id": "POL-001",
    "title": "Transfer Failure Handling",
    "snippet": "If a transfer fails, verify transaction status...",
    "required_fields": ["transaction_time", "amount", "receiver_account"],
    "escalation_hint": "Escalate if money was debited but receiver did not get funds after 30 minutes."
  },
  "draft": {
    "draft_reply": "I'm sorry to hear that your transfer didn't go through...",
    "missing_information": ["transaction_time", "amount", "receiver_account"],
    "next_action": "collect_missing_info",
    "used_llm": true
  },
  "validation": {
    "is_valid": false,
    "issues": ["Low intent confidence.", "Too many required details are missing."]
  },
  "routing": {
    "action": "ask_more_info",
    "reason": "Need additional customer details before final reply."
  },
  "trace": [
    {
      "node_name": "intent_node",
      "output": { "intent": "beneficiary_not_allowed", ... }
    }
  ]
}
```

## Testing

### Single Request Test
```bash
python scripts\test_agent_request.py
```

### Batch Test (4 Scenarios)
```bash
python scripts\run_all_scenarios.py
```

### Custom Request
```powershell
$h = @{ 'Content-Type' = 'application/json' }
$b = '{"customer_id":"C001","message":"My account is blocked"}'
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/v1/agent/respond' `
  -Method Post -Headers $h -Body $b | ConvertTo-Json -Depth 10
```

## Key Features

### 1. Lab2 Intent Detection
- **77 fine-tuned intents** from Lab2 checkpoint
- Confidence-based (0-1 scale) with margin-based calculation
- Fallback rule-based detection if model unavailable
- Automatic mapping LABEL_X → intent name

### 2. Intelligent Routing
- **High priority** (blocked, fraud, unauthorized) → escalate
- **Medium priority** (failed, delay, pending) → ask_more_info
- **Low priority** → send_reply if validation passes

### 3. LLM-Powered Drafting
- Uses Ollama (gpt-oss:20b) via Pinggy tunnel
- Natural, warm tone responses
- Handles missing information gracefully
- Falls back to template if LLM unavailable

### 4. Validation Logic
- Confidence threshold (default: 0.55)
- Required fields validation
- Completeness checks

##  Troubleshooting

### LLM Not Working (`used_llm: false`)
1. Check Pinggy tunnel is still open (terminal from Colab setup)
2. Verify `.env` has correct URL: `Get-Content .env | Select-String OLLAMA_BASE_URL`
3. Test connection using curl (see DEMO.md for details)

### Model Not Loading
1. Check checkpoint path: `Test-Path .\checkpoints\final_model\model.safetensors`
2. Verify PyTorch installed: `python -c "import torch; print(torch.__version__)"`
3. Check console logs for specific error messages

### Low Intent Confidence
- Adjust `INTENT_MIN_CONFIDENCE` in `.env` (default: 0.55)
- Or provide more domain-specific training examples

## Key Technologies

| Component | Technology | Version |
|-----------|-----------|---------|
| Framework | FastAPI | 0.115.0 |
| LLM Model | Ollama | latest |
| Intent Model | Transformers (Lab2) | 4.44.2 |
| PyTorch Backend | PyTorch | 2.11.0 |
| Server | Uvicorn | 0.30.6 |

## Implementation Highlights

### Intent Label Mapping
- Lab2 produces 77 semantic intent labels (LABEL_0 → LABEL_76)
- Automatically maps to actual intent names from training data
- `INTENT_CATEGORY_MAP` in `policies.py` maps all 77 intents → 5 policy categories

### Confidence Calculation
- Uses **top-2 margin** (top1_logit - top2_logit) instead of raw softmax
- Normalized via sigmoid: `sigmoid(margin / 2.0)`
- Provides meaningful confidence scores for 77-class classification

### Draft Generation
- Ollama prompt includes: intent, priority, policy, and required fields
- Instructs model to be warm, concise, and natural
- Gracefully handles missing customer information

## Documentation
- **[Ollama-Pinggy.ipynb](Ollama-Pinggy.ipynb)**: Google Colab notebook for Ollama + Pinggy setup

## Checklist - Project Complete

- ✅ 6-node agentic pipeline fully implemented
- ✅ Lab2 intent detection (all 77 intents preserved)
- ✅ Priority classification & Policy retrieval
- ✅ Ollama LLM drafting (Pinggy public tunnel)
- ✅ Validation & Intelligent routing
- ✅ Full trace visualization in responses
- ✅ 4 comprehensive test scenarios
- ✅ FastAPI backend with proper error handling
- ✅ Configuration management (.env)
- ✅ Comprehensive documentation (README + DEMO)

## Link video demo:
https://drive.google.com/drive/folders/1Sul56HsEZ2U6KnekCv0tfUPPjTE2N1gJ