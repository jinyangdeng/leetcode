"""
Original problem: https://prachub.com/coding-questions/count-distinct-email-addresses-after-applying-dot-and-plus-rules-to-the-local-name
"""

def num_unique_emails(emails):
    seen = set()
    for email in emails:
        prefix, domain = email.split("@")
        if "+" in prefix:
            prefix = prefix[:prefix.index("+")]
        prefix = "".join([e for e in prefix if e != "."])
        seen.add(prefix + "@" + domain)
    
    return len(seen)
