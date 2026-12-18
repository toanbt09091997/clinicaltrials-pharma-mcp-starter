#!/usr/bin/env python3
r"""Zero-dependency ClinicalTrials.gov API v2 CLI (extracts trials, pharma sponsors & coordinator contacts)."""
import argparse
import json
import urllib.parse
import urllib.request

API_URL = "https://clinicaltrials.gov/api/v2/studies"


def fetch_studies(condition: str, status: str, sponsor: str, limit: int):
    params = {"pageSize": str(min(max(limit, 1), 100)), "sort": "LastUpdatePostDate:desc"}
    if condition:
        params["query.cond"] = condition
    if status:
        params["filter.overallStatus"] = status.upper()
    if sponsor:
        params["query.spons"] = sponsor

    req = urllib.request.Request(
        f"{API_URL}?{urllib.parse.urlencode(params)}",
        headers={"User-Agent": "ClinicalTrialsMcpStarter/1.0", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))

    out = []
    for s in data.get("studies", []):
        p = s.get("protocolSection", {})
        idm = p.get("identificationModule", {})
        stm = p.get("statusModule", {})
        spm = p.get("sponsorCollaboratorsModule", {})
        dsm = p.get("designModule", {})
        loc = p.get("contactsLocationsModule", {})
        nct = idm.get("nctId", "")
        contacts = [
            {"name": c.get("name", ""), "email": c.get("email", ""), "phone": c.get("phone", "")}
            for c in (loc.get("centralContacts") or [])
        ]
        out.append({
            "nctId": nct,
            "status": stm.get("overallStatus", ""),
            "phase": ", ".join(dsm.get("phases") or []),
            "title": idm.get("briefTitle", ""),
            "sponsor": (spm.get("leadSponsor") or {}).get("name", ""),
            "sponsorClass": (spm.get("leadSponsor") or {}).get("class", ""),
            "enrollment": (dsm.get("enrollmentInfo") or {}).get("count"),
            "lastUpdate": (stm.get("lastUpdatePostDateStruct") or {}).get("date", ""),
            "contacts": contacts,
            "url": f"https://clinicaltrials.gov/study/{nct}" if nct else "",
        })
    return out


def main():
    p = argparse.ArgumentParser(description="Fetch live ClinicalTrials.gov v2 recruiting trials & sponsor contacts.")
    p.add_argument("--condition", default="oncology", help="Disease/condition (e.g. oncology, diabetes, obesity)")
    p.add_argument("--status", default="RECRUITING", help="Recruitment status filter")
    p.add_argument("--sponsor", default="", help="Optional pharma/biotech sponsor filter")
    p.add_argument("--limit", type=int, default=5, help="Max trials to return")
    args = p.parse_args()
    print(json.dumps(fetch_studies(args.condition, args.status, args.sponsor, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
