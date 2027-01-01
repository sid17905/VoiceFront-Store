# Offline extraction recheck · 5f3c566

[Phase board](PROGRESS_TRACKER.md) · [Original defect details](../VOICEFRONT_HANDOFF_2027-01-01.md#defect-register-and-reproduction)

The two fallback examples and three simulated responses below were all accepted with no issues. This rechecks extraction only. Keep BUG-001, BUG-002 and BUG-003 open. Recheck generated HTML, JSON-LD and the repaired version after the fixes.

Run in the NLP test environment from the repository root. The fake model never contacts a provider.

```python
import asyncio, json, runpy
from unittest.mock import patch
helpers = runpy.run_path("services/nlp-service/tests/integration/test_nlp_edge_cases.py")
builder = helpers["schema_builder"]
extract = builder.extract_storefront_spec
cafe = "Sun Cafe sells Tea for Rs 20 and Coffee for Rs 50."
shop = "Rahul Electronics in Pune sells Headphones Rs 3,499 and Laptop Rs 54,990."
def inspect_case(prompt):
    spec, valid, issues = asyncio.run(extract(prompt))
    print([(item.name, item.price) for item in spec.products], valid, issues)
with patch.object(builder, "groq_client", side_effect=builder.GroqNotConfigured("offline")):
    inspect_case(shop)
    inspect_case(cafe)
for pairs in [[("Tea", 50), ("Coffee", 20)], [("Tea", 20)], []]:
    response = json.dumps(dict(shop_name="Sun Cafe", category="food",
        products=[dict(name=n, price=p, currency="INR") for n,p in pairs]))
    mock = helpers["_FakeClient"]([response, response])
    with patch.object(builder, "groq_client", return_value=mock):
        inspect_case(cafe)
```

## Captured output

```text
[('Headphones', 3.0), ('Laptop', 54.0)] True []
[('Tea', 20.0), ('Coffee', 50.0), ('Tea for', 20.0), ('Coffee for', 50.0)] True []
[('Tea', 50.0), ('Coffee', 20.0)] True []
[('Tea', 20.0)] True []
[] True []
```

The first two rows must yield Headphones 3499 and Laptop 54990, then only Tea 20 and Coffee 50. The final three cases must trigger correction or produce grounded facts before acceptance.
