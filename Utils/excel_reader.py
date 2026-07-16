from openpyxl import load_workbook


class ExcelUtils:

    def __init__(self, file_path):

        self.file_path = file_path

        self.wb = load_workbook(file_path)

        self.ws = self.wb.active

    def get_test_data(self):

        data = []

        for row in range(2, self.ws.max_row + 1):

            make = self.ws.cell(row, 1).value
            model = self.ws.cell(row, 2).value
            variant = self.ws.cell(row, 3).value

            if make and model and variant:

                data.append(
                    (
                        row,
                        str(make).strip(),
                        str(model).strip(),
                        str(variant).strip()
                    )
                )

        return data

    def write_result(
            self,
            row_num,
            ex_showroom,
            loan_amount,
            down_payment,
            monthly_emi,
            insurance
    ):

        self.ws.cell(row_num, 4).value = ex_showroom
        self.ws.cell(row_num, 5).value = loan_amount
        self.ws.cell(row_num, 6).value = down_payment
        self.ws.cell(row_num, 7).value = monthly_emi
        self.ws.cell(row_num, 8).value = insurance

        self.wb.save(self.file_path)