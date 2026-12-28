"""Animal Writes workers package."""
from __future__ import annotations

import os
import socket

# GitHub-hosted Ubuntu runners have no IPv6 route, while animalwrites.in publishes AAAA records.
# Force IPv4 in urllib3/requests on GitHub Actions so workers never fail with [Errno 101] Network is unreachable.
if os.environ.get("GITHUB_ACTIONS") == "true":
    try:
        import urllib3.util.connection as _urllib3_cn

        _urllib3_cn.allowed_gai_family = lambda: socket.AF_INET
    except Exception:
        pass
