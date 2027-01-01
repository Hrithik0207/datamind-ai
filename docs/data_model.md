# DataMind AI - Data Model

## 1. Customers

- customer_id (Primary Key)
- customer_name
- age
- city
- signup_date
- membership_type
- updated_at

Expected records: 10,000

## 2. Products

- product_id (Primary Key)
- product_name
- category
- price

Expected records: 20

## 3. Transactions

- transaction_id (Primary Key)
- customer_id (Foreign Key)
- product_id (Foreign Key)
- transaction_date
- quantity
- unit_price
- total_amount
- payment_method
- transaction_status
- updated_at

Expected records: 500,000

## 4. Marketing Campaigns

- campaign_id (Primary Key)
- campaign_name
- campaign_type
- start_date
- end_date
- budget
- channel

Expected records: 100

## 5. Campaign Responses

- response_id (Primary Key)
- campaign_id (Foreign Key)
- customer_id (Foreign Key)
- response_date
- response_type
- conversion_status

Expected records: 50,000

## 6. Customer Feedback

- feedback_id (Primary Key)
- customer_id (Foreign Key)
- feedback_date
- rating
- feedback_text
- complaint_status

Expected records: 10,000

## 7. Customer Activity

- activity_id (Primary Key)
- customer_id (Foreign Key)
- activity_date
- activity_type
- session_duration
- device_type

Expected records: 100,000

## 8. Business Documents

- document_id
- document_title
- document_category
- document_content
- effective_date

Expected documents: 30

## 9. Table Relationships

- Customers to Transactions: One-to-Many
- Products to Transactions: One-to-Many
- Customers to Feedback: One-to-Many
- Customers to Activity: One-to-Many
- Customers to Campaign Responses: One-to-Many
- Campaigns to Campaign Responses: One-to-Many

## 10. Data Quality Rules

- Primary keys must be unique and not null.
- Foreign keys must reference valid records.
- Transaction amounts must be non-negative.
- Quantity must be greater than zero.
- Ratings must be between 1 and 5.
- Dates must follow valid business timelines.
- Duplicate and invalid records must be handled.

## 11. Data Generation Strategy

- Generate synthetic customer information.
- Maintain relationships across datasets.
- Simulate realistic customer behaviour.
- Introduce controlled data quality issues.
- Simulate incremental and late-arriving records.
- Generate fictional business policy documents.

## 12. Machine Learning Considerations

- Define churn using future customer inactivity.
- Generate features using historical observations.
- Prevent target leakage.
- Maintain chronological training and testing splits.
