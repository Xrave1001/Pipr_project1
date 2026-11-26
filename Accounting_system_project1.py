class Negative_Money(Exception):
    def __init__(self, value):
        super().__init__("Value of money cannot be negative")


class Not_a_tax_type(Exception):
    def __init__(self, value):
        super().__init__(
            "Tax type has to belong to:"
            "flat rate"
            "lump-sum (10%)"
            "lump-sum (15%)"
            "lump-sum (17%)"
            "tax scale"
            )


class Empty_name(Exception):
    pass


class Company_not_found(Exception):
    pass


class Same_company(Exception):
    pass


class Company:
    """
    Class Company. Contains attributes:
    :param name: company's name
    :type name: str
    :param tax_type: tax type company is paying
    :type tax_type: str
    :param income: company's income
    :type income: int
    :param cost: company's cost
    :type cost: int
    """
    all_tax_types = [
        "flat rate",
        "lump-sum (10%)",
        "lump-sum (15%)",
        "lump-sum (17%)",
        "tax scale"
        ]

    def __init__(
        self,
        name: str,
        tax_type: str,
        income: int,
        costs: int,
    ):
        """
        Creates instance of class Company
        """
        if not name.strip():
            raise Empty_name("Name cannot be empty")
        elif income < 0:
            raise Negative_Money(income)
        elif costs < 0:
            raise Negative_Money(costs)
        elif tax_type not in Company.all_tax_types:
            raise Not_a_tax_type(tax_type)
        self._name = name
        self._taxation_type = tax_type
        self._income = income
        self._costs = costs

    def name(self) -> str:
        """
        Returns name of company
        """
        return self._name

    def tax_type(self) -> str:
        """
        Returns company's tax type
        """
        return self._taxation_type

    def tax_type_update(self, new_tax_type: str):
        """
        Allows to change company's tax type
        """
        if new_tax_type not in Company.all_tax_types:
            raise Not_a_tax_type(new_tax_type)
        self._taxation_type = new_tax_type

    def income(self) -> int:
        """
        return company's income
        """
        return self._income

    def income_update(self, new_income: int):
        """
        Allows to change company's income
        """
        if new_income < 0:
            raise Negative_Money(new_income)
        self._income = new_income

    def costs(self) -> int:
        """
        return company's costs
        """
        return self._costs

    def costs_update(self, new_costs: int):
        """
        Allows to change company's costs
        """
        if new_costs < 0:
            raise Negative_Money(new_costs)
        self._costs = new_costs

    def Same(self):
        name = self._name
        tax_type = self._taxation_type
        income = self._income
        costs = self._costs
        return Company(name, tax_type, income, costs)

    def __repr__(self):
        """
        returns text representation of company
        """
        return (
            f'This is {self._name}.'
            f'Paying tax_type:{self._taxation_type}.'
            f'With income:{self._income}.'
            f'With costs:{self._costs}.'
        )


class AccountingSystem:
    """
    Class AccountingSystem. Contains attributes:
    :param name: list of companies
    :type name: list
    """
    def __init__(self, all_companies=None):
        """
        Creates instance of class AccountingSystem
        """
        if all_companies:
            names = []
            for company in all_companies:
                names.append(company.name())
                if len(names) > len(set(names)):
                    raise Same_company("all companies have to be different")

        self._all_companies = []
        if all_companies:
            for company in all_companies:
                self._all_companies.append(company.Same())

    def all_companies(self):
        """
        returns list of all stored companies
        """
        all_companies = []
        for company in self._all_companies:
            all_companies.append(company.Same())
        return all_companies

    def add_company(self, new_company: Company):
        """
        adds new company
        """
        if not new_company:
            raise Empty_name("You cannot add empty company")
        else:
            names = [new_company.name()]
            for company in self._all_companies:
                names.append(company.name())
                if len(names) > len(set(names)):
                    raise Same_company(
                        "You cannot add already existing company"
                        )
        self._all_companies.append(new_company.Same())

    def _whole_division(self, tax_mult: int) -> int:
        """
        Divides by 100 and rounds EXACTLY
        """
        tax_reminder = tax_mult % 100
        tax = int(tax_mult // 100)
        if tax_reminder >= 50:
            tax += 1
        return tax

    def _format_price(self, price: int) -> str:
        """
        Formats prices to zl.gr
        """
        rem = price % 100
        price = int(price // 100)
        return f"{price}.{rem:02d}"

    def _find_company(self, name: str) -> Company:
        """
        returns refrence to a company with given name in the list all_companies
        """
        for company in self._all_companies:
            if company.name() == name:
                return company
        raise Company_not_found

    def _unpack_company(self, company: Company) -> tuple:
        """
        unpacks basic company's attributes
        """
        tax_type = company.tax_type()
        income = company.income()
        costs = company.costs()
        return tax_type, income, costs

    def count_tax(self, name: str) -> int:
        """
        returns a result of _final_tax for given company
        """
        company = self._find_company(name)
        tax_type, income, costs = self._unpack_company(company)
        return self._final_tax(tax_type, income, costs)

    def _final_tax(self, tax: str, income: int, costs: int) -> int:
        """
        Calculates final tax due in gr
        """
        tax_cost = 0
        if tax == "flat rate":
            tax_cost = max((income - costs) * 19, 0)
            # If income netto is negative company pays no tax
            return self._whole_division(tax_cost)
        if tax == "tax scale":
            if (income - costs) <= 12000000:
                tax_cost = (income - costs) * 12
                return max((self._whole_division(tax_cost) - 360000), 0)
                # If income netto is negative company pays no tax
            elif (income - costs) > 12000000:
                tax_cost = (income - costs - 12000000) * 32
                return (self._whole_division(tax_cost) + 1080000)
        if tax in ["lump-sum (10%)", "lump-sum (15%)", "lump-sum (17%)"]:
            if "10" in tax:
                multi = 10
            elif "15" in tax:
                multi = 15
            elif "17" in tax:
                multi = 17
            tax_cost = income * multi
            return self._whole_division(tax_cost)

    def invoice(self, name: str) -> str:
        """
        returns invoice in the form of string
        """

        company = self._find_company(name)
        tax_type, income, costs = self._unpack_company(company)
        tax_no_fm = self._final_tax(tax_type, income, costs)
        Income_fm = self._format_price(income)
        Costs_fm = self._format_price(costs)
        Tax_due = self._format_price(tax_no_fm)

        invoice = (
            f"| Company's name | Income | Costs | Tax Type | Tax due |\n"
            f"| {name} | {Income_fm} | {Costs_fm} | {tax_type} | {Tax_due} |"
        )

        return invoice

    def update(self, name=None, tax_type=None, income=None, costs=None):
        """
        Allows to change given company attributes
        """
        # refrence to the same company
        company = self._find_company(name)

        if tax_type is not None:
            company.tax_type_update(tax_type)
        if income is not None:
            company.income_update(income)
        if costs is not None:
            company.costs_update(costs)

    def __repr__(self):
        """
        Returns text description of class
        """
        message = "| Company name | Taxation Form | Tax Due |\n"
        for company in self._all_companies:
            tax_type, income, costs = self._unpack_company(company)
            name = company.name()
            tax_no_form = self._final_tax(tax_type, income, costs)
            Tax_due = self._format_price(tax_no_form)
            message = message + f"| {name} | {tax_type} | {Tax_due} |\n"
        return message
