from flask import Flask, request, abort
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import Configuration, ApiClient, MessagingApi, TextMessage, ReplyMessageRequest
from linebot.v3.webhooks import JoinEvent

app = Flask(__name__)

# 從 LINE Developers 後台取得
CHANNEL_SECRET = '73c69102108a689a8247b7ad8644712f'
CHANNEL_ACCESS_TOKEN = 'w5WjSKXMNI6PfeSurUPFK5sWus2MUs60SY+voH/0uIvInxqJmam1KLjRBOFAkX/ukHwOUjnZ/MGXhJUoPtu45NiL6N+Ld9driyqI336R+wpE95igjWwLTgGT1oMuSh9o9dnBNx9FOfzw8RwYy3LJMQdB04t89/1O/w1cDnyilFU='

configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)

@app.route("/", methods=['POST'])
def callback():
    # 取得 X-Line-Signature
    signature = request.headers['X-Line-Signature']

    # 取得請求內容
    body = request.get_data(as_text=True)

    try:
        # 處理 Webhook 事件
        handler.handle(body, signature)
    except InvalidSignatureError:
        print("Invalid signature. Please check your channel access token/channel secret.")
        abort(400)

    return 'OK'

@handler.add(JoinEvent)
def handle_join_event(event):
    # 這是您需要的群組 ID
    group_id = event.source.group_id
    print(f"新加入群組的 ID 是: {group_id}")

    # 選擇性：發送歡迎訊息
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=f'大家好，我的群組 ID 是 {group_id}.')]
            )
        )

if __name__ == "__main__":
    # 在本機運行
    app.run(host="0.0.0.0", port=5000)