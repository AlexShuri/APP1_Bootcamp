from prettytable import PrettyTable

def result_table(result_list):
    table = PrettyTable()
    table.field_names = ['Ссылка', 'Статус']
    for i in result_list:
        table.add_row([i[0], i[1]])
    print(table)