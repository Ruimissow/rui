from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)
# 模板目录
app.template_folder = "templates"

base_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(base_dir, "data.json")

with open(json_path, 'r', encoding='utf-8') as f:
    all_data = json.load(f)

cities = [
    "西安市", "榆林市", "延安市", "宝鸡市", "咸阳市",
    "渭南市", "铜川市", "汉中市", "安康市", "商洛市"
]

@app.route('/')
def index():
    return render_template('index.html', cities=cities)

@app.route('/api/city/<city>')
def get_city_data(city):
    city_data = [d for d in all_data if d.get('city') == city]
    return jsonify(city_data)

if __name__ == '__main__':
    # 关键修改：host 改为 0.0.0.0，允许局域网访问
    app.run(
        debug=True,
        host="0.0.0.0",   # 👈 这里改了
        port=5000,
        use_reloader=False
    )