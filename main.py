class XSSScanner:
    def __init__(self, target_url: str):
        self.target = target_url
        self.payloads = self.load_payloads("xss_payloads.txt")
        self.session = requests.Session()
        self.findings = []

    def test_parameter(self, param: str, value: str) -> list[dict]:
        """Test one parameter with all payloads"""
        ...

    def scan_form(self, form_url: str) -> list[dict]:
        """Extract form fields and test all"""
        ...

    def generate_report(self) -> str:
        """Output findings as markdown"""
        ...
