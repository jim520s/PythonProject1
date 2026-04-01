import requests
from config import get_access_token


class ReportGenerator:
    def __init__(self):
        # 获取访问令牌
        self.access_token = get_access_token()
        # 文心一言的API地址
        self.api_url = f"https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions?access_token={self.access_token}"

    def generate(self, user_input):
        """
        调用文心一言API生成日报
        """
        # 构建请求的提示词
        prompt = f"""
        请根据以下今日工作要点，帮我生成一份结构清晰、语言专业的日报。
        日报应包含：今日完成工作、遇到的问题与解决方案、明日工作计划。

        我的工作要点：
        {user_input}
        """

        # 构建请求体
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        headers = {
            'Content-Type': 'application/json'
        }

        try:
            # 发送POST请求
            response = requests.post(self.api_url, headers=headers, json=payload)

            if response.status_code == 200:
                result = response.json()
                # 确保返回的是字符串，防止 result 为空
                return result.get('result', "API返回了空内容，请检查输入。")
            else:
                # 失败则返回错误信息
                return f"API调用失败: 状态码 {response.status_code}\n响应内容: {response.text}"

        except Exception as e:
            # 捕获网络错误等异常
            return f"程序执行出错: {str(e)}"