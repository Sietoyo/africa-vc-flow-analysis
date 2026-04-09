# Inclusion Rules

## 1. Geography
Include only startups operating in Africa or clearly classified as part of the African tech ecosystem by the source.

## 2. Time Window
Include only funding deals recorded within the selected 12-month analysis period.

## 3. Deal Size Threshold
Include only deals at or above the lower threshold supported by the source dataset.

## 4. Funding Type
Include equity, debt, and mixed rounds in the master dataset.
Use equity only for the main stage analysis.
Show debt separately in sensitivity checks.

## 5. Stage Categories
Standardize rounds into:
- Pre-Seed
- Seed
- Series A
- Series B
- Series C+
- Debt
- Other / Unknown

Do not guess a stage where the source is unclear.

## 6. Exclusions
Exclude from the core stage analysis:
- grants
- awards
- M&A
- IPO proceeds
- PIPEs
- token sales
- crowdfunding
- non-equity accelerator support

## 7. Verification Status
Each row must receive one of:
- A = primary-source verified
- B = source plus reputable secondary confirmation
- C = source only but usable
- D = ambiguous or incomplete

## 8. Amount Rules
Store amounts in USD.
Do not invent missing values.
Keep undisclosed amounts as null.

## 9. Duplicate Handling
Keep one clean record per deal.
Log duplicates in notes if necessary.

## 10. Robustness Checks
Run the analysis at least three ways:
1. equity only
2. equity plus debt
3. fully disclosed deals only