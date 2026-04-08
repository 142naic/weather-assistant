# api/index.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# 你的和风天气配置（完全和你本地一致）
API_HOST = "nf4nmu38pu.re.qweatherapi.com"
API_KEY = "72d523c4a02549ad9a968af80116e477"

# 函数1：根据城市名称获取城市ID（从对话框获取位置）
def get_location_id(city_name):
    try:
        url = f"https://{API_HOST}/geo/v2/city/lookup"
        params = {
            "location": city_name,
            "key": API_KEY
        }
        res = requests.get(url, params=params, timeout=10)
        data = res.json()
        if data.get("code") == "200" and len(data.get("location", [])) > 0:
            return data["location"][0]["id"]
    except Exception as e:
        print("获取城市ID失败：", e)
    return None

# 函数2：根据城市ID获取天气（输出天气信息）
def get_weather(location_id):
    try:
        url = f"https://{API_HOST}/v7/weather/now"
        params = {
            "location": location_id,
            "key": API_KEY
        }
        res = requests.get(url, params=params, timeout=10)
        data = res.json()

        if data.get("code") == "200":
            now = data["now"]
            return (
                f"实时天气\n"
                f"天气：{now['text']}\n"
                f"温度：{now['temp']} ℃\n"
                f"体感温度：{now['feelsLike']} ℃\n"
                f"湿度：{now['humidity']} %\n"
                f"气压：{now['pressure']} hPa"
            )

    except Exception as e:
        return f"获取天气失败：{str(e)}"
    return "天气获取失败"

# 接口：接收城市 → 返回天气
@app.route('/getWeather', methods=['POST'])
def weather_api():
    city = request.json.get('city', '').strip()
    if not city:
        return jsonify({"result": "请输入城市名称"})

    location_id = get_location_id(city)
    if not location_id:
        return jsonify({"result": "未找到该城市，请重新输入"})

    weather_info = get_weather(location_id)
    return jsonify({"result": weather_info})

if __name__ == '__main__':
    app.run()