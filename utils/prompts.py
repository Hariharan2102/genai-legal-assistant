def clause_explanation_prompt(clause):
    return f"""
You are a legal assistant for Indian small and medium business owners.

Explain the following contract clause in very simple business English.

Then clearly answer:
1. Is this clause favorable or unfavorable to the business?
2. Risk level: Low, Medium, or High
3. Why should the business owner care?

Clause:
\"\"\"
{clause}
\"\"\"
"""
