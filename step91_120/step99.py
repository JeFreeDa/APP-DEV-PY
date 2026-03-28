from flask import Flask
import psutil
import datetime

app = Flask(__name__)


@app.route("/")
def home():
    cpu_percent_value = psutil.cpu_percent(interval=1)

    memory_info = psutil.virtual_memory()
    memory_total_gb_value = round(memory_info.total / (1024 ** 3), 2)
    memory_used_gb_value = round(memory_info.used / (1024 ** 3), 2)
    memory_percent_value = memory_info.percent

    disk_info = psutil.disk_usage("/")
    disk_total_gb_value = round(disk_info.total / (1024 ** 3), 2)
    disk_used_gb_value = round(disk_info.used / (1024 ** 3), 2)
    disk_percent_value = disk_info.percent

    current_time_value = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""
    <h1>99단계 - 서버 성능 모니터링 앱</h1>
    <p>조회 시각: {current_time_value}</p>

    <table border="1" cellpadding="10">
        <tr>
            <th>항목</th>
            <th>값</th>
        </tr>
        <tr>
            <td>CPU 사용률</td>
            <td>{cpu_percent_value}%</td>
        </tr>
        <tr>
            <td>메모리 전체</td>
            <td>{memory_total_gb_value} GB</td>
        </tr>
        <tr>
            <td>메모리 사용</td>
            <td>{memory_used_gb_value} GB</td>
        </tr>
        <tr>
            <td>메모리 사용률</td>
            <td>{memory_percent_value}%</td>
        </tr>
        <tr>
            <td>디스크 전체</td>
            <td>{disk_total_gb_value} GB</td>
        </tr>
        <tr>
            <td>디스크 사용</td>
            <td>{disk_used_gb_value} GB</td>
        </tr>
        <tr>
            <td>디스크 사용률</td>
            <td>{disk_percent_value}%</td>
        </tr>
    </table>
    """


if __name__ == "__main__":
    app.run(debug=True)