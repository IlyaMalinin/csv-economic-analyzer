import argparse
import csv
from tabulate import tabulate

REPORT_CONFIG = {
    'average-gdp': {
        'value': 'gdp',
        'group_by': 'country',
        'action': 'average'
    }
}


def data_extraction(files, value='gdp', group_by='country'):

    report_data = {}

    for file in files:

        with open(file, 'r', encoding='utf-8') as open_file:
            reader = csv.reader(open_file)
            headers = next(reader)

            index_group_by = headers.index(group_by)
            index_value = headers.index(value)

            for row in reader:
                if row[index_group_by] not in report_data:
                    report_data[row[index_group_by]] = [
                        float(row[index_value])]
                else:
                    report_data[row[index_group_by]].append(
                        float(row[index_value]))
    return report_data


def calculation_of_average(report_data):
    countrys_average_gdp = {}
    for country, gdp in report_data.items():
        countrys_average_gdp[country] = round(sum(gdp) / len(gdp), 2)
    return dict(sorted(
        countrys_average_gdp.items(), key=lambda x: x[1], reverse=True))


def draw_a_table(report_data, value, group_by):
    table_data = [
        [group_name, metric] for group_name, metric in report_data.items()]
    headers = [group_by, value]
    print(tabulate(
        table_data, headers, showindex=range(
            1, len(table_data) + 1), tablefmt="psql"))


def distribution_action(data, action):
    if action == 'average':
        return calculation_of_average(data)
    else:
        print('action не придусмотрен')
        return None


def start():
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+')
    parser.add_argument('--report')
    args = parser.parse_args()

    if args.files:
        report_config = REPORT_CONFIG.get(args.report)
        if not report_config:
            print(f'Отчет {args.report} не найден. Используется average-gdp')
            report_config = REPORT_CONFIG['average-gdp']

        value = report_config['value']
        group_by = report_config['group_by']
        action = report_config['action']

        report_data = data_extraction(
            args.files, value, group_by)

        if action is not None:
            report_data = distribution_action(report_data, action)

        draw_a_table(report_data, value, group_by)

    else:
        print('Необходимо указать путь к обрабатываемому файлу')
        print('Введите команду следующего вида:')
        print('python main.py --files *путь* --report *название отчета*')


if __name__ == '__main__':
    start()
