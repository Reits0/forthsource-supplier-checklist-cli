# ForthSource Supplier Checklist CLI

`forthsource-supplier-checklist-cli` runs automated pre-deposit due-diligence checks on structured factory and supplier profiles for ecommerce sourcing teams.

## Checks included

1. **Mandatory entity fields:** Legal company name, country, official business registration ID, MOQ, lead time, and payment terms.
2. **Payment & beneficiary match:** Flags 100% upfront wire terms and beneficiary bank name mismatches.
3. **Certification hygiene:** Flags suppliers missing verifiable quality or compliance credentials (ISO 9001, cGMP, BSCI, OEKO-TEX).

## Sample JSON input

```json
{
  "legal_name": "Shenzhen Example Manufacturing Co., Ltd.",
  "country": "CN",
  "business_license_id": "91440300MA5EXAMPLE",
  "moq_units": 500,
  "lead_time_days": 25,
  "payment_terms": "30% deposit, 70% after pre-shipment inspection",
  "bank_account_matches_legal_name": true,
  "certifications": ["ISO 9001:2015", "BSCI"]
}
```

## Run locally

```bash
python check_supplier.py sample_supplier.json
```

## Resources

- [ForthSource](https://forthsource.io) (direct factory verification & sourcing)
- [Import Landed Cost Calculator](https://forthsource.io/tools/landed-cost-calculator)
- [Verified Factories Directory](https://forthsource.io/factories)
