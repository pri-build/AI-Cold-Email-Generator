
def generate_email(name, company, purpose, skills, tone):

    subject = f"Exploring an Opportunity with {company}"

    greeting = f"Dear {name},"

    if tone == "Friendly":
        greeting = f"Hello {name},"

    if tone == "Formal":
        greeting = f"Respected {name},"

    skills = skills.strip().rstrip(".,; ")

    email = f"""
{greeting}

I hope you are doing well.

I am reaching out regarding {purpose}
at {company}.

I have experience and skills in {skills},
and I would love to explore an opportunity
to contribute to your organization.

I would appreciate the opportunity to
connect with you and discuss this further.

Thank you for your time and consideration.

Best regards,
Your Name
"""

    return subject, email
