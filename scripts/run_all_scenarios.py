import json
import requests
import sys
from pathlib import Path

def test_scenarios(api_url: str = "http://127.0.0.1:8000/v1/agent/respond", 
                   scenarios_file: str = "examples/sample_requests.json"):
    """Load scenarios từ JSON và gửi tới FastAPI agent."""
    fp = Path(__file__).resolve().parents[1] / scenarios_file
    if not fp.exists():
        print(f"Lỗi: {fp} không tìm thấy")
        sys.exit(1)
    
    with open(fp) as f:
        scenarios = json.load(f)
    
    print(f"Tải {len(scenarios)} scenarios từ {scenarios_file}\n")
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"{'='*80}")
        print(f"Scenario {i}: {scenario['customer_id']}")
        print(f"Tin nhắn: {scenario['message']}")
        print(f"{'='*80}")
        
        try:
            r = requests.post(api_url, json=scenario, timeout=60)
            r.raise_for_status()
            result = r.json()
            
            # In ra kết quả từng node
            print(f"\n📍 Intent Node:")
            print(f"   Intent: {result['intent']['intent']}")
            print(f"   Confidence: {result['intent']['confidence']:.2f}")
            print(f"   Lý do: {result['intent']['reason']}")
            
            print(f"\n📍 Priority Node:")
            print(f"   Mức độ: {result['priority']['priority']}")
            print(f"   Lý do: {result['priority']['reason']}")
            
            print(f"\n📍 Policy Node:")
            print(f"   Policy ID: {result['policy']['policy_id']}")
            print(f"   Tiêu đề: {result['policy']['title']}")
            print(f"   Snippet: {result['policy']['snippet'][:100]}...")
            
            print(f"\n📍 Draft Node:")
            print(f"   Dùng LLM: {result['draft']['used_llm']}")
            print(f"   Nháp: {result['draft']['draft_reply'][:150]}...")
            print(f"   Thông tin còn thiếu: {result['draft']['missing_information']}")
            
            print(f"\n📍 Validation Node:")
            print(f"   Hợp lệ: {result['validation']['is_valid']}")
            print(f"   Vấn đề: {result['validation']['issues']}")
            
            print(f"\n📍 Routing Node:")
            print(f"   Hành động: {result['routing']['action']}")
            print(f"   Lý do: {result['routing']['reason']}")
            
            print(f"\n📍 Trace (tất cả các nodes):")
            for trace in result.get('trace', []):
                print(f"   - {trace['node_name']}: {list(trace['output'].keys())}")
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Lỗi kết nối: {e}")
        except json.JSONDecodeError as e:
            print(f"❌ Lỗi JSON: {e}")
        except Exception as e:
            print(f"❌ Lỗi: {e}")
        
        print("\n")

if __name__ == '__main__':
    api_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/v1/agent/respond"
    test_scenarios(api_url)
