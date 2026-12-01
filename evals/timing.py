import json, sys
from pathlib import Path
case, cfg, tokens, ms = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
p = Path("workspace/iteration-1") / case / cfg / "timing.json"
p.write_text(json.dumps({"total_tokens": tokens, "duration_ms": ms, "total_duration_seconds": round(ms / 1000, 1)}, indent=2) + "\n")
print("saved", p)
