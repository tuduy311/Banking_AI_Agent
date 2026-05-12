import requests
import sys
import json

API_URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/v1/agent/respond"

payload = {
    "customer_id": "C001",
    "message": "My transfer failed 20 minutes ago and money was debited from my account"
}

try:
    r = requests.post(API_URL, json=payload, timeout=30)
    r.raise_for_status()
    result = r.json()
    
    print(f"\n{'='*80}")
    print(f"✅ Status: {r.status_code}")
    print(f"{'='*80}\n")
    
    print(f"{'─'*80}")
    print(f"📍 Intent Node:")
    print(f"{'─'*80}")
    print(f"   Intent: {result['intent']['intent']}")
    print(f"   Confidence: {result['intent']['confidence']:.2f}")
    print(f"   Model ID: {result['intent']['model_id']}")
    print(f"   Lý do: {result['intent']['reason']}\n")
    
    print(f"{'─'*80}")
    print(f"📍 Priority Node:")
    print(f"{'─'*80}")
    print(f"   Mức độ: {result['priority']['priority']}")
    print(f"   Lý do: {result['priority']['reason']}\n")
    
    print(f"{'─'*80}")
    print(f"📍 Policy Node:")
    print(f"{'─'*80}")
    print(f"   Policy ID: {result['policy']['policy_id']}")
    print(f"   Tiêu đề: {result['policy']['title']}")
    print(f"   Snippet: {result['policy']['snippet']}")
    print(f"   Yêu cầu: {', '.join(result['policy']['required_fields'])}")
    print(f"   Escalation hint: {result['policy']['escalation_hint']}\n")
    
    print(f"{'─'*80}")
    print(f"📍 Draft Node:")
    print(f"{'─'*80}")
    print(f"   Dùng LLM: {result['draft']['used_llm']}")
    print(f"   Nháp:\n      {result['draft']['draft_reply']}")
    print(f"   Thông tin còn thiếu: {result['draft']['missing_information']}")
    print(f"   Hành động tiếp theo: {result['draft']['next_action']}\n")
    
    print(f"{'─'*80}")
    print(f"📍 Validation Node:")
    print(f"{'─'*80}")
    print(f"   Hợp lệ: {result['validation']['is_valid']}")
    if result['validation']['issues']:
        for issue in result['validation']['issues']:
            print(f"   ⚠️  {issue}")
    else:
        print(f"   ✅ Không có vấn đề")
    print()
    
    print(f"{'─'*80}")
    print(f"📍 Routing Node:")
    print(f"{'─'*80}")
    print(f"   Hành động: {result['routing']['action']}")
    print(f"   Lý do: {result['routing']['reason']}\n")
    
    print(f"{'─'*80}")
    print(f"📋 Trace (Chi tiết tất cả nodes đã chạy):")
    print(f"{'─'*80}")
    for i, trace in enumerate(result.get('trace', []), 1):
        print(f"   {i}. {trace['node_name']}:")
        for key, val in trace['output'].items():
            if isinstance(val, list):
                print(f"      • {key}: {val}")
            elif isinstance(val, dict):
                print(f"      • {key}: {json.dumps(val, indent=8)}")
            else:
                print(f"      • {key}: {val}")
    print()
    
except requests.exceptions.RequestException as e:
    print(f"❌ Lỗi request: {e}")
    sys.exit(1)
except json.JSONDecodeError as e:
    print(f"❌ Lỗi JSON: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Lỗi: {e}")
    sys.exit(1)
