from linebot.v3.messaging import Configuration, ApiClient, MessagingApi, TextMessage, PushMessageRequest

CHANNEL_ACCESS_TOKEN = 'w5WjSKXMNI6PfeSurUPFK5sWus2MUs60SY+voH/0uIvInxqJmam1KLjRBOFAkX/ukHwOUjnZ/MGXhJUoPtu45NiL6N+Ld9driyqI336R+wpE95igjWwLTgGT1oMuSh9o9dnBNx9FOfzw8RwYy3LJMQdB04t89/1O/w1cDnyilFU='
GROUP_ID = 'C71e394ffd71f9629dfce97c021fa161a'

# 設定 API 客戶端
configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)

def push_to_group(message_text):
    """
    向指定的 LINE 群組推播文字訊息
    """
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)

        try:
            line_bot_api.push_message(
                PushMessageRequest(
                    to=GROUP_ID,
                    messages=[TextMessage(text=message_text)]
                )
            )
            print(f"訊息已成功推播到群組！內容：{message_text}")
        except Exception as e:
            print(f"推播失敗：{e}")

# --- 執行推播功能 ---
if __name__ == "__main__":
    # 你想要推播的內容
    my_message = "嗨，大家好！這是一條由 Python 自動推播的訊息。"
    push_to_group(my_message)