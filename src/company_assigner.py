class CompanyAssigner:
    def __init__(self, company_mapping):
        self.company_mapping = company_mapping

    def resolve_company_name(self, observed_name):
        return self.company_mapping.get(observed_name, "Unknown Company")

    def handle_unknown_company(self, observed_name):
        # Logic to handle unknown company names can be implemented here
        return f"Unknown company: {observed_name}"