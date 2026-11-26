from Accounting_system_project1 import (
    Company,
    AccountingSystem,
    Negative_Money,
    Not_a_tax_type,
    Empty_name,
    Company_not_found,
    Same_company
)


def create_company():
    while True:
        try:
            name = input("Name of company:\n")
            tax_type = input("Tax type of company:\n")
            income = int(input("Enter income of company:\n"))
            costs = int(input("Enter costs of company:\n"))
            return Company(name, tax_type, income, costs)
        except Negative_Money:
            print("Income and costs have to be a positive number\n")
        except Not_a_tax_type:
            print(
                "Tax type has to belong to:\n"
                "flat rate\n"
                "lump-sum (10%)\n"
                "lump-sum (15%)\n"
                "lump-sum (17%)\n"
                "tax scale\n"
                )
        except Empty_name:
            print("Name of company cannot be empty\n")
        except ValueError:
            print("Enter a valid number\n")


def main():
    print("Welcome to accounting system program\n")
    not_at_end = True
    while not_at_end:
        try:
            num_of_comp = int(input("Enter number of companies:\n"))
            if num_of_comp > 0:
                not_at_end = False
            else:
                print("Enter a valid number\n")
        except ValueError:
            print("Enter a valid number\n")

    not_at_end = True
    while not_at_end:
        try:
            companies = []
            for num in range(num_of_comp):
                companies.append(create_company())
            my_accounting = AccountingSystem(companies)
            not_at_end = False
        except Same_company:
            print("You cannot add company with the same name.\n")

    while True:
        what_to_do = str(input(
            "What do you want to do:\n"
            "enter 1 to add Company\n"
            "enter 2 to print an invoice\n"
            "enter 3 to print all companies\n"
            "enter 4 to update company\n"
            ))
        if what_to_do == "1":
            try:
                my_accounting.add_company(create_company())
            except Same_company:
                print("You cannot add company with the same name.\n")

        elif what_to_do == "2":
            try:
                search = input("Enter a name of company:\n")
                print(my_accounting.invoice(search))
            except Company_not_found:
                print("Not a valid company name.\n")

        elif what_to_do == "3":
            print(repr(my_accounting))

        elif what_to_do == "4":
            try:
                name = input("Name of company:\n")
                tax_type = input(
                    "Tax type of company (press enter to skip):\n"
                    )
                income = input(
                    "Enter income of company (press enter to skip):\n"
                    )
                costs = input(
                    "Enter costs of company (press enter to skip):\n"
                    )
                if not tax_type:
                    tax_type = None
                if not income:
                    income = None
                else:
                    income = int(income)
                if not costs:
                    costs = None
                else:
                    costs = int(costs)
                my_accounting.update(name, tax_type, income, costs)
            except Negative_Money:
                print("Income and costs have to be a positive number\n")
            except Not_a_tax_type:
                print(
                    "Tax type has to belong to:\n"
                    "flat rate\n"
                    "lump-sum (10%)\n"
                    "lump-sum (15%)\n"
                    "lump-sum (17%)\n"
                    "tax scale\n"
                        )
            except Empty_name:
                print("Name of company cannot be empty\n")
            except Company_not_found:
                print("Not a valid company name.\n")
            except ValueError:
                print("Enter a valid number\n")
        else:
            print(
                "Not a valid command.\n"
                "enter 1 to add Company\n"
                "enter 2 to print a invoice\n"
                "enter 3 to print all companies\n"
                "enter 4 to update company\n"
                )


if __name__ == "__main__":
    main()
