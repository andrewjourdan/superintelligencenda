"""Read-only HTTPS audit of the public Superintelligence NDA homepage."""
from http.client import HTTPSConnection, HTTPException
import re
import sys

HOST = "www.superintelligencenda.com"


def findings(headers):
    def value(key):
        return headers.get(key, "").strip().lower()

    if value("X-Content-Type-Options") != "nosniff":
        yield "X-Content-Type-Options should be nosniff"
    hsts = value("Strict-Transport-Security")
    if not re.search(r"(?:^|;)\s*max-age\s*=\s*0*[1-9][0-9]*\s*(?:;|$)", hsts):
        yield "Strict-Transport-Security needs a positive max-age"
    if value("Referrer-Policy").split(",")[-1].strip() not in {
            "no-referrer", "same-origin", "strict-origin", "strict-origin-when-cross-origin"}:
        yield "Review missing or permissive Referrer-Policy"
    policy = value("Content-Security-Policy")
    directives = [part.split() for part in policy.split(";") if part.strip()]
    if not any(d[0] in {"default-src", "script-src"} and len(d) > 1 for d in directives):
        yield "Check Content-Security-Policy script-src or default-src"
    restricted = any(d in (["frame-ancestors", "'none'"], ["frame-ancestors", "'self'"])
                     for d in directives)
    if not restricted and value("X-Frame-Options") not in {"deny", "sameorigin"}:
        yield "Review frame-ancestors or X-Frame-Options"


def main():
    conn = HTTPSConnection(HOST, timeout=12)
    try:
        conn.request("GET", "/", headers={"User-Agent": "SuperintelligenceNDA-header-audit/1.0"})
        response = conn.getresponse()
        if response.status != 200 or response.getheader("cf-mitigated") == "challenge":
            print(f"Audit inconclusive for {HOST} (HTTP {response.status}).", file=sys.stderr)
            return 2
        issues = list(findings(response.headers))
    except (OSError, HTTPException):
        print(f"Could not verify HTTPS response from {HOST}.", file=sys.stderr)
        return 2
    finally:
        conn.close()
    print(f"{HOST} — {len(issues)} header findings")
    for issue in issues:
        print(issue)
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
