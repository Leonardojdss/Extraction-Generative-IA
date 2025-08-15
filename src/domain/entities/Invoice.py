class Invoice:
    def __init__(self, vendor_name: str, total: float, date: str):
        self.vendor_name = vendor_name
        self.total = total
        self.date = date

    def invoice(self):
        return {
            "vendor_name": self.vendor_name,
            "total": self.total,
            "date": self.date
        }