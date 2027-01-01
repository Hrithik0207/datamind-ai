# DataMind AI - Business Requirements

## 1. Business Problem

The organization faces three major challenges:

- Customer churn and declining customer engagement.
- Fragmented data across multiple source systems.
- Delayed reporting and manual data analysis.

## 2. Business Objectives

- Create a unified customer view.
- Provide accurate and timely business reports.
- Identify customers at risk of churn.
- Improve marketing campaign effectiveness.
- Enable AI-powered business analysis.

## 3. Data Sources

| Source | Format |
|---|---|
| Customer information | CSV |
| Transactions | CSV |
| Marketing campaigns | CSV |
| Customer activity | JSON |
| Customer feedback | JSON |
| Business policies | Text documents |

## 4. Functional Requirements

- Automated data ingestion and transformation.
- Incremental data processing.
- Data quality validation and deduplication.
- Customer churn prediction.
- Business dashboards and reporting.
- Natural language queries.
- AI-powered recommendations supported by evidence.

## 5. Non-Functional Requirements

- Reliable and idempotent pipelines.
- Secure data access.
- Modular and reusable code.
- Error handling and logging.
- Scalable architecture.
- AI response validation.

## 6. Success Criteria

- Daily reports available within the agreed deadline.
- No duplicate primary keys in validated tables.
- All ingested records accounted for.
- Successful recovery from simulated pipeline failures.
- Churn prediction performs better than a baseline model.
- AI responses supported by relevant data and documents.

## 7. Project Constraints

- Budget: Zero.
- Duration: 20 days.
- Browser-based development.
- Free platforms and open-source technologies.
- Synthetic data only.
- No confidential enterprise information.

## 8. Assumptions

- Approximately 10,000 customers.
- Approximately 500,000 historical transactions.
- Daily data refresh for the initial MVP.
- Hourly processing as a future enhancement.
- Business users have read-only access.
- AI recommendations require human approval.

## 9. Open Requirements

- Final business definition of customer churn.
- Exact reporting deadline and data freshness SLA.
- Expected daily data growth.
- Detailed data access requirements.
