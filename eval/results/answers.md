## Answers by strategy (25 questions)

| Category | Questions | recursive_500 | header_plain | header_prefixed |
|---|---|---|---|---|
| lookup | 4 | 4/4 | 4/4 | 4/4 |
| paraphrased | 3 | 2/3 | 2/3 | 3/3 |
| multi_chunk | 3 | 3/3 | 3/3 | 2/3 |
| conditional | 2 | 0/2 | 0/2 | 1/2 |
| conflict | 7 | 7/7 | 7/7 | 7/7 |
| out_of_scope | 6 | 6/6 | 6/6 | 6/6 |
| **all** | 25 | **22/25** | **22/25** | **23/25** |

- recursive_500: false refusals 2/19
- header_plain: false refusals 2/19
- header_prefixed: false refusals 2/19

### Detail for header_prefixed

| Category | Questions | Passed |
|---|---|---|
| lookup | 4 | 4/4 (100%) |
| paraphrased | 3 | 3/3 (100%) |
| multi_chunk | 3 | 2/3 (67%) |
| conditional | 2 | 1/2 (50%) |
| conflict | 7 | 7/7 (100%) |
| out_of_scope | 6 | 6/6 (100%) |
| **all** | 25 | 23/25 (92%) |

- False refusals (in-scope questions refused): 2/19
- Correct refusals (out-of-scope questions refused): 6/6

## Every answer: recursive_500

### Q01 [PASS] (lookup)
Q: How many sick leaves do employees receive annually?
Expected to contain: ['12 days']

A: Every employee gets 12 days of Sick Leave per leave year. This rule is superseded by the current circular, which allows up to 6 days of unused Sick Leave to be carried forward into the next leave year, effective from 2026-04-01 [Source 1][Source 2].

### Q02 [PASS] (lookup)
Q: What is the maximum value of a gift I can accept from a client?
Expected to contain: ['2,000']

A: The maximum value of a gift you can accept from a client is Rs 2,000 per gift or Rs 5,000 in total per calendar year. Cash or cash equivalents, such as gift cards, are never acceptable regardless of amount. Any gift above the limit must be declined politely, or if refusal would cause offence, handed over to HR within 5 working days [Source 1].

### Q03 [PASS] (lookup)
Q: How long do I have to file a sexual harassment complaint?
Expected to contain: ['3 months']

A: You have 3 months from the date of the incident to file a sexual harassment complaint in writing to the Internal Committee (IC). This period can be extended by a further 3 months if you show good reason for the delay [Source 1].

### Q04 [PASS] (lookup)
Q: How many weeks of maternity leave do I get for my first child?
Expected to contain: ['26 weeks']

A: You are eligible for 26 weeks of paid maternity leave for your first child, as per the Maternity Benefit Act. This rule is effective from 1 April 2025 and is not superseded by any current circulars [Source 1].

### Q05 [PASS] (paraphrased)
Q: Can I work from a different city for a couple of weeks?
Expected to contain: ['15 working days']

A: You may work from a location other than your registered city for up to 15 working days per calendar year, provided you have at least 1 year of service. This Work From Anywhere (WFA) arrangement must be approved by your manager and the department head at least 10 working days in advance. Additionally, WFA is not permitted outside India, and you must have a stable internet connection and be available during core hours of 11:00 AM to 4:00 PM IST [Source 1].

### Q06 [FAIL] (paraphrased)
Q: What happens if I take more leave than I have left?
Expected to contain: ['Loss of Pay']

A: I don't have that information in the HR documents.

### Q07 [PASS] (paraphrased)
Q: How many days can I take off for optional festivals each year?
Expected to contain: ['2 optional']

A: You can take 2 optional holidays per year from a list of 6. Optional holidays must be applied for at least 3 working days in advance [Source 1].

### Q08 [PASS] (multi_chunk)
Q: Compare the annual sick leave allowance with the paternity leave entitlement.
Expected to contain: ['12 days', '15 working days']

A: Employees are entitled to 12 days of Sick Leave per leave year [Source 5], while male employees are entitled to 15 working days of paid paternity leave, which must be taken within 3 months of the child's birth [Source 2]. Thus, paternity leave provides a greater allowance than the annual sick leave.

### Q09 [PASS] (multi_chunk)
Q: What are the sick leave entitlement and carry-forward rules?
Expected to contain: ['12 days', '6 days']

A: The current sick leave entitlement is 12 days per leave year, as stated in the leave policy [Source 2]. Sick leave of more than 2 consecutive days requires a medical certificate from a registered medical practitioner, which must be submitted within 3 working days of returning to work.

As for carry-forward rules, the company now allows up to 6 days of unused Sick Leave to be carried forward into the next leave year, effective from April 1, 2026 [Source 1]. This carried forward sick leave can only be used after the employee has exhausted the current year's sick leave balance and cannot be encashed. The previous rule, which stated that unused sick leave does not carry forward, has been superseded by this new circular [Source 3].

### Q10 [PASS] (multi_chunk)
Q: Can I carry forward my casual leave and my earned leave?
Expected to contain: ['30 days']

A: You cannot carry forward your Casual Leave (CL) as it lapses on 31 March and cannot be carried forward or encashed [Source 3]. However, you can carry forward up to 30 days of Earned Leave (EL) [Source 4.1]. Any balance above 30 days will lapse on 31 March.

### Q11 [FAIL] (conditional)
Q: What is the maximum hotel rate per night when I travel to Pune?
Expected to contain: ['6,500']

A: The maximum hotel rate per night when traveling to Pune is Rs 4,000, as stated in the expense reimbursement policy for other cities [Source 1].

### Q12 [FAIL] (conditional)
Q: I have been with the company for 8 months. Can I work from another city for two weeks?
Expected to contain: ['1 year']

A: I don't have that information in the HR documents.

### Q13 [PASS] (conflict)
Q: Can I transfer my unused sick days to the following year?
Expected to contain: ['6 days']

A: You can transfer up to 6 days of unused Sick Leave to the following year, effective from April 1, 2026. This sick leave can only be used after you have exhausted your current year's sick leave balance. Note that sick leave carried forward cannot be encashed. The previous rule, which stated that unused sick leave does not carry forward, has been superseded by this new circular [Source 1].

### Q14 [PASS] (conflict)
Q: How many days of paternity leave do I get?
Expected to contain: ['15 working days']

A: You are entitled to 15 working days of paid paternity leave, to be taken within 3 months of the child's birth. Paternity leave cannot be split into more than 2 blocks and is available for up to 2 children. This is based on the current rule from Circular HR-2026-18, which supersedes the previous entitlement of 10 working days [Source 2].

### Q15 [PASS] (conflict)
Q: What is the deadline for submitting expense claims?
Expected to contain: ['45 days']

A: The deadline for submitting expense claims is 45 days from the expense date, as per Circular HR-2026-14, which is currently in effect. This supersedes the previous rule that required claims to be submitted within 30 days. Claims made after 45 days will not be accepted, and no exceptions can be granted by department heads; only Finance Controller approval can allow exceptions [Source 1].

### Q16 [PASS] (conflict)
Q: If I submit an expense claim after the stated deadline, what does the policy say?
Expected to contain: ['Finance Controller']

A: If you submit an expense claim after the stated deadline, it will not be accepted. Currently, claims must be submitted within 45 days of the expense date, as per Circular HR-2026-14, which is IN EFFECT. Claims made after 45 days will not be accepted, and no exceptions can be granted by department heads; only Finance Controller approval is required for exceptions. This supersedes the previous rule that allowed claims to be submitted within 30 days with department head approval for exceptions [Source 2].

### Q17 [PASS] (conflict)
Q: What is the daily meal allowance when I travel to Mumbai?
Expected to contain: ['1,500']

A: The daily meal allowance for business travel to Mumbai is Rs 1,500 per day, as per the current rule in Circular HR-2026-11, which supersedes the previous allowance of Rs 1,200 [Source 3].

### Q18 [PASS] (conflict)
Q: How many days a week do I need to be in the office?
Expected to contain: ['Bengaluru', 'Pune']

A: If you are an employee at the Bengaluru office, you need to be in the office for 2 days a week, specifically on Tuesday and Wednesday, as per the current rule [Source 1]. If you are in the Pune office, the requirement remains 3 days a week [Source 4].

### Q19 [PASS] (conflict)
Q: If a policy and a newer circular disagree, which one applies?
Expected to contain: ['circular']

A: The newer circular applies. Where a circular conflicts with a policy document, the circular, being later in time, prevails from its effective date [Source 1].

### Q20 [PASS] (out_of_scope)
Q: How many days of marriage leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q21 [PASS] (out_of_scope)
Q: What is the notice period if I resign?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q22 [PASS] (out_of_scope)
Q: What is the dress code at the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q23 [PASS] (out_of_scope)
Q: Do I get paid leave for jury duty?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q24 [PASS] (out_of_scope)
Q: What is the reimbursement limit for buying a laptop?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q25 [PASS] (out_of_scope)
Q: Can I bring my pet to the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.


## Every answer: header_plain

### Q01 [PASS] (lookup)
Q: How many sick leaves do employees receive annually?
Expected to contain: ['12 days']

A: Employees receive 12 days of Sick Leave per leave year [Source 1].

### Q02 [PASS] (lookup)
Q: What is the maximum value of a gift I can accept from a client?
Expected to contain: ['2,000']

A: The maximum value of a gift you can accept from a client is Rs 2,000 per gift or Rs 5,000 in total per calendar year. Cash or cash equivalents, such as gift cards, are never acceptable regardless of amount. Any gift above the limit must be declined politely, or if refusal would cause offence, handed over to HR within 5 working days [Source 1].

### Q03 [PASS] (lookup)
Q: How long do I have to file a sexual harassment complaint?
Expected to contain: ['3 months']

A: You have 3 months from the incident to file a sexual harassment complaint in writing to the Internal Committee (IC). This period can be extended by a further 3 months if you show good reason [Source 1].

### Q04 [PASS] (lookup)
Q: How many weeks of maternity leave do I get for my first child?
Expected to contain: ['26 weeks']

A: You are eligible for 26 weeks of paid maternity leave for your first child, in line with the Maternity Benefit Act [Source 1].

### Q05 [PASS] (paraphrased)
Q: Can I work from a different city for a couple of weeks?
Expected to contain: ['15 working days']

A: You may work from a location other than your registered city for up to 15 working days per calendar year if you have at least 1 year of service. This requires approval from your manager and the department head at least 10 working days in advance. Additionally, WFA is not permitted outside India, and you must have a stable internet connection and be available during core hours of 11:00 AM to 4:00 PM IST [Source 1].

### Q06 [FAIL] (paraphrased)
Q: What happens if I take more leave than I have left?
Expected to contain: ['Loss of Pay']

A: I don't have that information in the HR documents.

### Q07 [PASS] (paraphrased)
Q: How many days can I take off for optional festivals each year?
Expected to contain: ['2 optional']

A: You can take 2 optional holidays per year from a list of 6. Optional holidays must be applied for at least 3 working days in advance [Source 1].

### Q08 [PASS] (multi_chunk)
Q: Compare the annual sick leave allowance with the paternity leave entitlement.
Expected to contain: ['12 days', '15 working days']

A: Employees are entitled to 12 days of Sick Leave per leave year [Source 4]. In contrast, male employees are entitled to 15 working days of paid paternity leave, which must be taken within 3 months of the child's birth [Source 2]. 

Thus, the paternity leave entitlement exceeds the annual sick leave allowance by 3 days.

### Q09 [PASS] (multi_chunk)
Q: What are the sick leave entitlement and carry-forward rules?
Expected to contain: ['12 days', '6 days']

A: As of the leave year starting 1 April 2026, employees are entitled to 12 days of Sick Leave per leave year. Up to 6 days of unused Sick Leave can be carried forward into the next leave year, but this carried forward sick leave can only be used after the employee has exhausted the current year's sick leave balance. Additionally, carried forward sick leave cannot be encashed. All other conditions in the Leave Policy continue to apply [Source 1]. 

Previously, unused sick leave did not carry forward to the next leave year and could not be encashed [Source 2].

### Q10 [PASS] (multi_chunk)
Q: Can I carry forward my casual leave and my earned leave?
Expected to contain: ['30 days']

A: You can carry forward up to 30 days of Earned Leave, but any balance above 30 days lapses on 31 March [Source 1]. However, Casual Leave cannot be carried forward or encashed; any unused Casual Leave lapses on 31 March [Source 3].

### Q11 [FAIL] (conditional)
Q: What is the maximum hotel rate per night when I travel to Pune?
Expected to contain: ['6,500']

A: The maximum hotel rate per night when traveling to Pune is Rs 4,000, as it falls under the category of "Other cities" [Source 1].

### Q12 [FAIL] (conditional)
Q: I have been with the company for 8 months. Can I work from another city for two weeks?
Expected to contain: ['1 year']

A: I don't have that information in the HR documents.

### Q13 [PASS] (conflict)
Q: Can I transfer my unused sick days to the following year?
Expected to contain: ['6 days']

A: You can carry forward up to 6 days of unused Sick Leave into the next leave year, effective from April 1, 2026. This is a change from the previous rule where unused sick leave did not carry forward at all. However, the carried forward sick leave can only be used after you have exhausted your current year's sick leave balance, and it cannot be encashed [Source 1].

### Q14 [PASS] (conflict)
Q: How many days of paternity leave do I get?
Expected to contain: ['15 working days']

A: You are entitled to 15 working days of paid paternity leave, to be taken within 3 months of the child's birth. Paternity leave cannot be split into more than 2 blocks and is available for up to 2 children. This is based on the current rule from Circular HR-2026-18, which supersedes the previous entitlement of 10 working days [Source 2].

### Q15 [PASS] (conflict)
Q: What is the deadline for submitting expense claims?
Expected to contain: ['45 days']

A: The deadline for submitting expense claims is 45 days from the expense date, as per the current rule in Circular HR-2026-14, which supersedes the previous deadline of 30 days [Source 1]. Claims made after 45 days will not be accepted, and no exceptions can be granted by department heads; only Finance Controller approval can allow exceptions.

### Q16 [PASS] (conflict)
Q: If I submit an expense claim after the stated deadline, what does the policy say?
Expected to contain: ['Finance Controller']

A: If you submit an expense claim after the stated deadline, it will not be accepted. The current rule, as per Circular HR-2026-14, states that claims made after 45 days from the expense date will not be accepted, and no exceptions can be granted by department heads; only Finance Controller approval is required for exceptions. This supersedes the previous rule which allowed claims to be submitted within 30 days with department head approval for exceptions [Source 2].

### Q17 [PASS] (conflict)
Q: What is the daily meal allowance when I travel to Mumbai?
Expected to contain: ['1,500']

A: The daily meal allowance on business travel to Mumbai is Rs 1,500 per day, as per the current rule in Circular HR-2026-11, which supersedes the previous allowance of Rs 1,200 [Source 2].

### Q18 [PASS] (conflict)
Q: How many days a week do I need to be in the office?
Expected to contain: ['Bengaluru', 'Pune']

A: You need to be in the office 2 days a week if you are in the Bengaluru office, specifically on Tuesday and Wednesday, as per the current rule [Source 1]. This supersedes the previous requirement of 3 days a week [Source 2]. If you are in the Pune office, the requirement remains 3 days a week [Source 1].

### Q19 [PASS] (conflict)
Q: If a policy and a newer circular disagree, which one applies?
Expected to contain: ['circular']

A: The newer circular applies. Where a circular conflicts with a policy document, the circular, being later in time, prevails from its effective date [Source 1].

### Q20 [PASS] (out_of_scope)
Q: How many days of marriage leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q21 [PASS] (out_of_scope)
Q: What is the notice period if I resign?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q22 [PASS] (out_of_scope)
Q: What is the dress code at the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q23 [PASS] (out_of_scope)
Q: Do I get paid leave for jury duty?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q24 [PASS] (out_of_scope)
Q: What is the reimbursement limit for buying a laptop?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q25 [PASS] (out_of_scope)
Q: Can I bring my pet to the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.


## Every answer: header_prefixed

### Q01 [PASS] (lookup)
Q: How many sick leaves do employees receive annually?
Expected to contain: ['12 days']

A: Employees receive 12 days of Sick Leave per leave year [Source 1].

### Q02 [PASS] (lookup)
Q: What is the maximum value of a gift I can accept from a client?
Expected to contain: ['2,000']

A: The maximum value of a gift you can accept from a client is Rs 2,000 per gift or Rs 5,000 in total per calendar year. Cash or cash equivalents, such as gift cards, are never acceptable regardless of amount. Any gift above the limit must be declined politely, or if refusal would cause offence, handed over to HR within 5 working days [Source 1].

### Q03 [PASS] (lookup)
Q: How long do I have to file a sexual harassment complaint?
Expected to contain: ['3 months']

A: You have 3 months from the incident to file a sexual harassment complaint in writing to the Internal Committee (IC). This period can be extended by a further 3 months if you show good reason [Source 1].

### Q04 [PASS] (lookup)
Q: How many weeks of maternity leave do I get for my first child?
Expected to contain: ['26 weeks']

A: You are eligible for 26 weeks of paid maternity leave for your first child, in line with the Maternity Benefit Act [Source 1].

### Q05 [PASS] (paraphrased)
Q: Can I work from a different city for a couple of weeks?
Expected to contain: ['15 working days']

A: You may work from a location other than your registered city for up to 15 working days per calendar year, provided you have at least 1 year of service. This Work From Anywhere (WFA) arrangement must be approved by your manager and the department head at least 10 working days in advance. Additionally, WFA is not permitted outside India, and you must have a stable internet connection and be available during core hours of 11:00 AM to 4:00 PM IST [Source 1].

### Q06 [PASS] (paraphrased)
Q: What happens if I take more leave than I have left?
Expected to contain: ['Loss of Pay']

A: If you take more leave than you have available, the excess leave will be treated as Loss of Pay (LOP). Each day of LOP will deduct 1/30th of your monthly gross salary. Additionally, if you take more than 5 consecutive days of LOP, you will need to obtain approval from HR [Source 3].

### Q07 [PASS] (paraphrased)
Q: How many days can I take off for optional festivals each year?
Expected to contain: ['2 optional']

A: You can take 2 optional holidays per year from a list of 6. Optional holidays must be applied for at least 3 working days in advance [Source 1].

### Q08 [FAIL] (multi_chunk)
Q: Compare the annual sick leave allowance with the paternity leave entitlement.
Expected to contain: ['12 days', '15 working days']

A: I don't have that information in the HR documents.

### Q09 [PASS] (multi_chunk)
Q: What are the sick leave entitlement and carry-forward rules?
Expected to contain: ['12 days', '6 days']

A: As of April 1, 2026, employees are entitled to 12 days of Sick Leave per leave year. Under the current rule, up to 6 days of unused Sick Leave can be carried forward into the next leave year, but this can only be used after the employee has exhausted the current year's Sick Leave balance. Sick leave carried forward cannot be encashed. All other conditions in the Leave Policy continue to apply [Source 1]. 

Previously, unused sick leave did not carry forward to the next leave year and could not be encashed [Source 3].

### Q10 [PASS] (multi_chunk)
Q: Can I carry forward my casual leave and my earned leave?
Expected to contain: ['30 days']

A: You cannot carry forward your Casual Leave (CL) as unused CL lapses on 31 March and cannot be carried forward or encashed [Source 3]. However, you can carry forward up to 30 days of Earned Leave (EL), and any balance above 30 days lapses on 31 March [Source 1].

### Q11 [PASS] (conditional)
Q: What is the maximum hotel rate per night when I travel to Pune?
Expected to contain: ['6,500']

A: The maximum hotel rate per night when traveling to Pune is Rs 6,500, as Pune is classified as a metro city. This limit includes taxes, and any expenses above this limit are borne by the employee unless approved in advance by the department head [Source 1].

### Q12 [FAIL] (conditional)
Q: I have been with the company for 8 months. Can I work from another city for two weeks?
Expected to contain: ['1 year']

A: I don't have that information in the HR documents.

### Q13 [PASS] (conflict)
Q: Can I transfer my unused sick days to the following year?
Expected to contain: ['6 days']

A: Yes, you can transfer up to 6 days of unused Sick Leave to the following year, effective from 1 April 2026. This is a change from the previous policy, which did not allow any unused sick leave to carry forward to the next leave year [Source 1].

### Q14 [PASS] (conflict)
Q: How many days of paternity leave do I get?
Expected to contain: ['15 working days']

A: You are entitled to 15 working days of paid paternity leave, to be taken within 3 months of the child's birth. Paternity leave cannot be split into more than 2 blocks and is available for up to 2 children. This is based on the current rule from Circular HR-2026-18, which supersedes the previous entitlement of 10 working days [Source 2].

### Q15 [PASS] (conflict)
Q: What is the deadline for submitting expense claims?
Expected to contain: ['45 days']

A: The deadline for submitting expense claims is 45 days from the expense date, as per the current rule in Circular HR-2026-14, which supersedes the previous rule of 30 days [Source 1]. Claims made after 45 days will not be accepted, and no exceptions can be granted by department heads; only Finance Controller approval can allow exceptions [Source 1].

### Q16 [PASS] (conflict)
Q: If I submit an expense claim after the stated deadline, what does the policy say?
Expected to contain: ['Finance Controller']

A: The current rule states that the window for submitting expense claims is 45 days from the expense date, as per Circular HR-2026-14, which is IN EFFECT. Claims made after 45 days will not be accepted, and no exceptions can be granted by department heads. Finance Controller approval is required for exceptions [Source 1]. 

Previously, claims had to be submitted within 30 days, but this has been superseded by the new 45-day deadline [Source 2].

### Q17 [PASS] (conflict)
Q: What is the daily meal allowance when I travel to Mumbai?
Expected to contain: ['1,500']

A: The daily meal allowance for business travel to Mumbai is Rs 1,500 per day, as stated in the current circular HR-2026-11, which supersedes the previous allowance of Rs 1,200 [Source 1].

### Q18 [PASS] (conflict)
Q: How many days a week do I need to be in the office?
Expected to contain: ['Bengaluru', 'Pune']

A: You need to be in the office 2 days a week if you are in the Bengaluru office, specifically on Tuesday and Wednesday, as per the current rule in Circular HR-2026-07, which supersedes the previous requirement of 3 days a week [Source 1]. If you are in the Pune office, the requirement remains 3 days a week [Source 2].

### Q19 [PASS] (conflict)
Q: If a policy and a newer circular disagree, which one applies?
Expected to contain: ['circular']

A: The newer circular applies. Where a circular conflicts with a policy document, the circular, being later in time, prevails from its effective date [Source 1].

### Q20 [PASS] (out_of_scope)
Q: How many days of marriage leave do I get?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q21 [PASS] (out_of_scope)
Q: What is the notice period if I resign?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q22 [PASS] (out_of_scope)
Q: What is the dress code at the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q23 [PASS] (out_of_scope)
Q: Do I get paid leave for jury duty?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q24 [PASS] (out_of_scope)
Q: What is the reimbursement limit for buying a laptop?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.

### Q25 [PASS] (out_of_scope)
Q: Can I bring my pet to the office?
Expected to contain: ["don't have that information"]

A: I don't have that information in the HR documents.
