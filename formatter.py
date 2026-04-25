from rich.pretty import pprint
import json

def pprint_by_json(path = r'tiny_weather.json'):
    
    with open(path, 'r') as f:
        data = json.load(f)

    data['weatherDesc'] =  data['weatherDesc'][0]['value'] 
    #pprint(data)

    mask = {
        'temp_C': 'Температура',
        'FeelsLikeC': 'Ощущается как',
        'weatherDesc': 'Погодные условия',
        'winddir16Point': 'Направление ветра',
        'windspeedKmph': 'Скорость ветра'
    }

    for k, v in data.items():
        pprint(': '.join([mask[k], v]))


    
if __name__ == '__main__':
    pprint_by_json()
