
class Solution:
    def numUniqueEmails(self, emails):
        unique = set()

        for email in emails:
            local, domain = email.split('@')

            # Ignore everything after '+'
            local = local.split('+')[0]

            # Remove dots from local name
            local = local.replace('.', '')

            # Add normalized email
            unique.add(local + '@' + domain)

        return len(unique)
