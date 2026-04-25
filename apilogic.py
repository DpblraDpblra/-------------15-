import requests
import json

def get_weather_by_city(city = 'Moscow', timeout=5):
    '''docs
    При ошибке функция возвращает None
    '''
    base_url = 'https://wttr.in/'
    url = ''.join([base_url, city])
    params = {"format" : "j1"}
    try:
        r = requests.get(url, params=params, timeout=timeout)
        r.raise_for_status()
        return _get_tiny_json(r.json())

    # КАк обрабатывать?
    # 1 в функции
    # вне функции
    except Exception as e:
        print(e)
        return None

def _get_tiny_json(res):

        example = {
        "current_condition": [
            {
            "temp_C": "15",
            "FeelsLikeC": "12",
            "weatherDesc": [{"value": "Sunny"}],
            "winddir16Point": "NW",
            "windspeedKmph": "20"
            }
        ]
    }
        tiny_res = {k: res["current_condition"][0][k] for k in example['current_condition'][0] }
        with open('tiny_weather.json', 'w') as f:
            json.dump(tiny_res, f, indent=2)
        
        return True


if __name__ == '__main__':


    get_weather_by_city()

    
