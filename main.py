from Accounting_system_project1 import Company, AccountingSystem


def main():
    companies = []
    num_of_comp = int(input("Enter number of companies"))
    for num_of_comp in num_of_comp:
        name = str(input("Name of company"))
        tax_type = str(input("Tax type of company:"))
        income = int(input("Enter income of company"))
        costs = int(input("Enter costs of company"))
        companies.append(Company(name, tax_type, income, costs))
    my_accounting = AccountingSystem(companies)
    what_to_do = str(input(
        "What do you want to do:\n"
        "enter 1 to add Company\n"
        "enter 2 to print a invoice\n"
        "enter 3 to print all companies\n"
        ))
    if what_to_do == "1":
        search = str(input("Enter a name of company"))
        name = str(input("Name of company"))
        tax_type = str(input("Tax type of company:"))
        income = int(input("Enter income of company"))
        costs = int(input("Enter costs of company"))
        my_accounting.add_company(Company(name, tax_type, income, costs))

    if what_to_do == "2":
        search = str(input("Enter a name of company"))
        my_accounting.invoice(search)

    if what_to_do == "3":
        print(repr(my_accounting))
