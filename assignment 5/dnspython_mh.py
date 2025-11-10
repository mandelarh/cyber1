import dns.resolver
def dns_lookup(domain):
    record_types = ['A','MX', 'NS']

    for record_type in record_types:
        try:
            answers = dns.resolver.resolve(domain, record_type)
            print(f"{record_type}: Records for {domain}")

            for answer in answers:
                print(answer.to_text())

        except dns.resolver.NoAnswer:
            print(f"No {record_type}: found for {domain}")

        except dns.resolver.NXDOMAIN:
            print(f"Domain {domain} does not exist.")

domain = input("Enter the domain to lookup: ")
dns_lookup(domain)