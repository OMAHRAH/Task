import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0
with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"[A-Z]+ (\S+) ', line)
        if m:
            paths[m.group(1).split("?", 1)[0]] += 1

top_path = min(path for path, count in paths.items() if count == paths.most_common(1)[0][1])

with open("/app/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": top_path,
        },
        out,
    )
print("wrote /app/report.json")
