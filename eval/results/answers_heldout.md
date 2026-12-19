## Answers by strategy (12 questions)

| Category | Questions | recursive_500 | header_plain | header_prefixed |
|---|---|---|---|---|
| lookup | 2 | 2/2 | 2/2 | 2/2 |
| paraphrased | 3 | 3/3 | 3/3 | 2/3 |
| multi_chunk | 1 | 1/1 | 1/1 | 1/1 |
| conditional | 2 | 2/2 | 2/2 | 2/2 |
| conflict | 2 | 2/2 | 2/2 | 2/2 |
| out_of_scope | 2 | 2/2 | 2/2 | 2/2 |
| **all** | 12 | **12/12** | **12/12** | **11/12** |

- recursive_500: false refusals 0/10
- header_plain: false refusals 0/10
- header_prefixed: false refusals 1/10

### Detail for header_prefixed

| Category | Questions | Passed |
|---|---|---|
| lookup | 2 | 2/2 (100%) |
| paraphrased | 3 | 2/3 (67%) |
| multi_chunk | 1 | 1/1 (100%) |
| conditional | 2 | 2/2 (100%) |
| conflict | 2 | 2/2 (100%) |
| out_of_scope | 2 | 2/2 (100%) |
| **all** | 12 | 11/12 (92%) |

- False refusals (in-scope questions refused): 1/10
- Correct refusals (out-of-scope questions refused): 2/2

## Every answer: recursive_500

### H01 [PASS] (lookup)
Q: How many days of earned leave are credited each year?
Expected to contain: ['18 days']

A: Every employee gets 18 days of Earned Leave per leave year, credited at 1.5 days per month of service [Source 1].

### H02 [PASS] (lookup)
Q: What is the mileage rate if I use my own car for work travel?
Expected to contain: ['12 per km']

A: The mileage rate for using your own car for work travel is Rs 12 per km, with a log of the trip purpose and distance required for reimbursement [Source 1].

### H03 [PASS] (paraphrased)
Q: Who has to approve an expense claim above fifty thousand rupees?
Expected to contain: ['Finance Controller']

A: An expense claim above fifty thousand rupees must be approved by the reporting manager, department head, and Finance Controller [Source 1].

### H04 [PASS] (paraphrased)
Q: How long after leaving the company am I still bound to keep client information confidential?
Expected to contain: ['2 years']

A: Employees must not share client data, source code, pricing, or internal financials outside the company without written approval. This obligation continues for 2 years after leaving the company [Source 1].

### H05 [PASS] (paraphrased)
Q: I want to take freelance work on weekends. What do I need to do first?
Expected to contain: ['written approval']

A: You must obtain prior written approval from your department head and HR before engaging in any outside work, including freelance work. Additionally, work for a direct competitor is never permitted [Source 4].

### H06 [PASS] (multi_chunk)
Q: How do the casual leave and sick leave limits per leave year compare?
Expected to contain: ['8 days', '12 days']

A: Every employee gets 8 days of Casual Leave (CL) per leave year, while they receive 12 days of Sick Leave (SL) per leave year. Therefore, Sick Leave limits are higher than Casual Leave limits by 4 days [Source 1][Source 2].

### H07 [PASS] (conditional)
Q: Am I entitled to a creche allowance if I work in the Pune office, and how much is it?
Expected to contain: ['5,000']

A: Yes, employees at the Pune office are entitled to a creche allowance of Rs 5,000 per month for a child under 3 years, on submission of fee receipts [Source 1].

### H08 [PASS] (conditional)
Q: I am travelling to Jaipur on business. What is the hotel limit per night?
Expected to contain: ['4,000']

A: The hotel stay limit per night for travel to Jaipur, which is classified as an "Other city," is Rs 4,000. This amount includes taxes. Expenses above this limit are borne by the employee unless approved in advance by the department head [Source 2].

### H09 [PASS] (conflict)
Q: Which days must a Pune employee be in the office?
Expected to contain: ['Thursday']

A: A Pune office employee must be in the office 3 days a week, specifically on Tuesday, Wednesday, and Thursday. This is according to the current policy, which has not been superseded by any circular [Source 2].

### H10 [PASS] (conflict)
Q: What is the daily meal allowance for a business trip to Jaipur?
Expected to contain: ['1,200']

A: The daily meal allowance for a business trip to Jaipur remains Rs 1,200, as it is classified under other cities. This is in accordance with the original policy, which has not been superseded for non-metro cities [Source 1].

### H11 [PASS] (out_of_scope)
Q: How many days of bereavement leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### H12 [PASS] (out_of_scope)
Q: What is the referral bonus if I recommend a friend for a job?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.


## Every answer: header_plain

### H01 [PASS] (lookup)
Q: How many days of earned leave are credited each year?
Expected to contain: ['18 days']

A: Every employee gets 18 days of Earned Leave per leave year, credited at 1.5 days per month of service [Source 1].

### H02 [PASS] (lookup)
Q: What is the mileage rate if I use my own car for work travel?
Expected to contain: ['12 per km']

A: The mileage rate for using your own car for work travel is Rs 12 per km, with a log of the trip purpose and distance required for reimbursement [Source 1].

### H03 [PASS] (paraphrased)
Q: Who has to approve an expense claim above fifty thousand rupees?
Expected to contain: ['Finance Controller']

A: An expense claim above Rs 50,000 must be approved by the reporting manager, department head, and Finance Controller [Source 1].

### H04 [PASS] (paraphrased)
Q: How long after leaving the company am I still bound to keep client information confidential?
Expected to contain: ['2 years']

A: Employees must not share client data outside the company without written approval, and this obligation continues for 2 years after leaving the company [Source 1].

### H05 [PASS] (paraphrased)
Q: I want to take freelance work on weekends. What do I need to do first?
Expected to contain: ['written approval']

A: You must obtain prior written approval from your department head and HR before taking on freelance work. Additionally, ensure that the freelance work does not involve a direct competitor, as that is never permitted according to the policy [Source 5].

### H06 [PASS] (multi_chunk)
Q: How do the casual leave and sick leave limits per leave year compare?
Expected to contain: ['8 days', '12 days']

A: Every employee gets 8 days of Casual Leave (CL) per leave year and 12 days of Sick Leave (SL) per leave year. Therefore, Sick Leave limits are higher than Casual Leave limits by 4 days [Source 1][Source 2].

### H07 [PASS] (conditional)
Q: Am I entitled to a creche allowance if I work in the Pune office, and how much is it?
Expected to contain: ['5,000']

A: Yes, if you work in the Pune office, you are entitled to a creche allowance of Rs 5,000 per month for a child under 3 years, on submission of fee receipts [Source 1].

### H08 [PASS] (conditional)
Q: I am travelling to Jaipur on business. What is the hotel limit per night?
Expected to contain: ['4,000']

A: The hotel stay limit per night for travel to Jaipur, which is classified as an "Other city," is Rs 4,000. Expenses above this limit are borne by the employee unless approved in advance by the department head [Source 1].

### H09 [PASS] (conflict)
Q: Which days must a Pune employee be in the office?
Expected to contain: ['Thursday']

A: A Pune office employee must be in the office 3 days a week, specifically on Tuesday, Wednesday, and Thursday. This is according to the current policy, which has not been superseded by any circular [Source 2].

### H10 [PASS] (conflict)
Q: What is the daily meal allowance for a business trip to Jaipur?
Expected to contain: ['1,200']

A: The daily meal allowance for a business trip to Jaipur is Rs 1,200 per day, as it is classified as an "other city." This amount is claimed with bills. The allowance for metro cities is Rs 1,500, but that does not apply to Jaipur [Source 2].

### H11 [PASS] (out_of_scope)
Q: How many days of bereavement leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### H12 [PASS] (out_of_scope)
Q: What is the referral bonus if I recommend a friend for a job?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.


## Every answer: header_prefixed

### H01 [PASS] (lookup)
Q: How many days of earned leave are credited each year?
Expected to contain: ['18 days']

A: Every employee gets 18 days of Earned Leave per leave year, credited at 1.5 days per month of service [Source 1].

### H02 [PASS] (lookup)
Q: What is the mileage rate if I use my own car for work travel?
Expected to contain: ['12 per km']

A: The mileage rate for using your own car for work travel is Rs 12 per km, with a log of the trip purpose and distance required for reimbursement [Source 1].

### H03 [PASS] (paraphrased)
Q: Who has to approve an expense claim above fifty thousand rupees?
Expected to contain: ['Finance Controller']

A: An expense claim above Rs 50,000 must be approved by the reporting manager, department head, and Finance Controller [Source 1].

### H04 [PASS] (paraphrased)
Q: How long after leaving the company am I still bound to keep client information confidential?
Expected to contain: ['2 years']

A: Employees must not share client data, source code, pricing, or internal financials outside the company without written approval. This obligation continues for 2 years after leaving the company [Source 1].

### H05 [FAIL] (paraphrased)
Q: I want to take freelance work on weekends. What do I need to do first?
Expected to contain: ['written approval']

A: I don't have that information in the HR documents.

### H06 [PASS] (multi_chunk)
Q: How do the casual leave and sick leave limits per leave year compare?
Expected to contain: ['8 days', '12 days']

A: Every employee gets 8 days of Casual Leave (CL) per leave year, while they receive 12 days of Sick Leave (SL) per leave year [Source 1][Source 3].

### H07 [PASS] (conditional)
Q: Am I entitled to a creche allowance if I work in the Pune office, and how much is it?
Expected to contain: ['5,000']

A: Yes, you are entitled to a creche allowance if you work in the Pune office. The allowance is Rs 5,000 per month for a child under 3 years, on submission of fee receipts [Source 1].

### H08 [PASS] (conditional)
Q: I am travelling to Jaipur on business. What is the hotel limit per night?
Expected to contain: ['4,000']

A: The hotel stay limit per night for travel to Jaipur, which is classified as an "Other city," is Rs 4,000, including taxes. Expenses above this limit are borne by the employee unless approved in advance by the department head [Source 1].

### H09 [PASS] (conflict)
Q: Which days must a Pune employee be in the office?
Expected to contain: ['Thursday']

A: A Pune office employee must be in the office for 3 days a week, specifically on Tuesday, Wednesday, and Thursday. This is according to the current policy, which has not been superseded by any circular [Source 2].

### H10 [PASS] (conflict)
Q: What is the daily meal allowance for a business trip to Jaipur?
Expected to contain: ['1,200']

A: The daily meal allowance for a business trip to Jaipur is Rs 1,200 per day, as it is classified under other cities. This is in accordance with the Travel and Expense Reimbursement Policy [Source 1].

### H11 [PASS] (out_of_scope)
Q: How many days of bereavement leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### H12 [PASS] (out_of_scope)
Q: What is the referral bonus if I recommend a friend for a job?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.
