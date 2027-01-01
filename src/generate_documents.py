import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

policies = {
    "Customer Retention": [
        ("At-Risk Customers",
         "Customers inactive for 90 days should be reviewed for retention."),
        ("Gold Retention Offer",
         "Eligible at-risk Gold customers may receive a 15% discount."),
        ("Premium Retention Offer",
         "Eligible Premium customers may receive a 20% discount."),
        ("Customer Reactivation",
         "Inactive customers may receive personalized reactivation offers."),
        ("Retention Approval",
         "All retention offers require business team approval.")
    ],
    "Membership and Loyalty": [
        ("Basic Membership", "Basic customers receive standard benefits."),
        ("Silver Membership", "Silver customers receive a 5% discount."),
        ("Gold Membership", "Gold customers receive a 10% standard discount."),
        ("Premium Membership", "Premium customers receive priority support."),
        ("Membership Upgrade", "Membership eligibility is reviewed quarterly.")
    ],
    "Marketing": [
        ("Campaign Consent", "Marketing requires valid customer consent."),
        ("Campaign Frequency", "Send no more than two promotional messages weekly."),
        ("Campaign Evaluation", "Track conversions and cost per conversion."),
        ("Personalization", "Use approved customer segments for targeting."),
        ("Campaign Approval", "Marketing campaigns require manager approval.")
    ],
    "Refund and Returns": [
        ("Return Window", "Eligible products may be returned within 30 days."),
        ("Refund Processing", "Approved refunds are processed within seven days."),
        ("Damaged Products", "Damaged products qualify for replacement or refund."),
        ("Cancelled Orders", "Cancelled prepaid orders qualify for refund review."),
        ("Refund Approval", "Refunds above INR 5000 require manager approval.")
    ],
    "Customer Support": [
        ("Response Time", "Respond to customer complaints within 24 hours."),
        ("Complaint Escalation", "Unresolved complaints after 48 hours must be escalated."),
        ("Priority Support", "Premium customers receive priority assistance."),
        ("Feedback Review", "Review customer ratings of two or below."),
        ("Complaint Closure", "Record the resolution before closing complaints.")
    ],
    "Data Governance": [
        ("Data Privacy", "Do not expose sensitive customer information."),
        ("Access Control", "Provide access based on business roles."),
        ("Data Quality", "Validate primary keys and mandatory fields."),
        ("AI Governance", "AI recommendations require human approval."),
        ("Audit Logging", "Record pipeline failures and important system actions.")
    ]
}

documents = []

for category, entries in policies.items():
    for title, content in entries:

        documents.append({
            "document_id": f"DOC{len(documents) + 1:04d}",
            "document_title": title,
            "document_category": category,
            "document_content": content,
            "effective_date": "2026-01-01"
        })

with open(RAW / "business_documents.jsonl", "w",
          encoding="utf-8") as file:

    for document in documents:
        file.write(json.dumps(document) + "\n")

print(f"Generated {len(documents)} business documents.")
