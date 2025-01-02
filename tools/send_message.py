import os
import requests
import json
from common.paths import REPORT_DIR
from config.config import WECOM_CONFIG


class WeComSender:
    """
        使用企业微信发送消息
        corpid:"你的企业ID"
        corpsecret:"你的应用密钥"
        agentid:"你的应用ID"
    """
    def __init__(self, corpid, corpsecret, agentid):
        self.corpid = corpid
        self.corpsecret = corpsecret
        self.agentid = agentid
        self.access_token = self._get_access_token()

    def _get_access_token(self):
        url = f"https://qyapi.weixin.qq.com/cgi-bin/gettoken?corpid={self.corpid}&corpsecret={self.corpsecret}"
        response = requests.get(url)
        return response.json().get('access_token')

    def upload_media(self, media_type, media_file):
        upload_url = f"https://qyapi.weixin.qq.com/cgi-bin/media/upload?access_token={self.access_token}&type={media_type}"
        files = {'media': open(media_file, 'rb')}
        response = requests.post(upload_url, files=files)
        return response.json().get('media_id')

    def send_message_with_attachment(self, touser="@all", media_id=None):
        message = {
            "touser": touser,
            "msgtype": "file",
            "agentid": self.agentid,
            "file": {
                "media_id": media_id
            }
        }

        send_url = f"https://qyapi.weixin.qq.com/cgi-bin/message/send?access_token={self.access_token}"
        headers = {'Content-Type': 'application/json'}
        response = requests.post(send_url, headers=headers, data=json.dumps(message))
        return response.json()


if __name__ == '__main__':
    # 使用示例
    wecom_sender = WeComSender(WECOM_CONFIG.get('corpid'), WECOM_CONFIG.get('corpsecret'), WECOM_CONFIG.get('agentid'))
    media_id = wecom_sender.upload_media("file", os.path.join(REPORT_DIR,"reports/html"))
    response = wecom_sender.send_message_with_attachment(media_id=media_id)
    print(response)

