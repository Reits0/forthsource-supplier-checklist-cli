"""Validate factory due-diligence records before paying sample or production deposits."""
import argparse, json

REQUIRED_FIELDS = ("legal_name", "country", "business_license_id", "moq_units", "lead_time_days", "payment_terms")

def check_supplier(rec: dict) -> dict:
    missing = [k for k in REQUIRED_FIELDS if not rec.get(k)]
    flags = []
    if str(rec.get("payment_terms", "")).lower() in ("100% upfront", "100% tt upfront", "western union"):
        flags.append("High payment risk: avoid 100% upfront wire or untraceable transfers on first production runs.")
    if not rec.get("certifications"):
        flags.append("No third-party certifications listed (e.g. ISO 9001, BSCI, cGMP, OEKO-TEX).")
    if not rec.get("bank_account_matches_legal_name", False):
        flags.append("Beneficiary bank account name must match verified legal company name.")
    score = max(0, 100 - (len(missing) * 15) - (len(flags) * 20))
    return {
        "readiness_score": score,
        "missing_fields": missing,
        "risk_flags": flags,
    }

def main():
    p = argparse.ArgumentParser(description="Validate factory due-diligence checklist.")
    p.add_argument("supplier_json", help="Path to supplier JSON file")
    args = p.parse_args()
    with open(args.supplier_json, encoding="utf-8") as f:
        res = check_supplier(json.load(f))
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
