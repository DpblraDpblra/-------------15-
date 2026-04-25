import apilogic
import formatter

print('Приложение погоды v.0.0.1')


def main():

    hi_str = 'Укажите город или выход'
    by_str = 'До новых встреч'
    out_str = 'exit'

    while(True):

        inp_str = input(hi_str + ' ').strip()

        if inp_str == out_str:
            print(by_str)
            break

        res = apilogic.get_weather_by_city(inp_str)
        if res:
            formatter.pprint_by_json()
        else:
            print('Что-то пошло не так! Потоврите ввод или завершите программу')
main()