import requests
import os
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()

# 获取API密钥
API_KEY = os.getenv()
SECRET_KEY = os.getenv()

# 文心一言的授权URL，用于获取访问令牌
AUTH_URL = "https://aip.baidubce.com/oauth/2.0/token"

def get_access_token():
    """
    使用API Key和Secret Key获取访问令牌(access_token)
    """
    params = {
        "grant_type": "client_credentials",
        "client_id":"CyFOET2v0K0JZFn4IxEqJVZt",
        "client_secret":"xKQyAAztUOydw0aTbveUcZhKz8dH3w2J"
    }
    response = requests.post(AUTH_URL, params=params)
    return response.json().get("access_token")