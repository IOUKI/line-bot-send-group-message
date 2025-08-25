# Line bot 推播特定群組

## Line bot 建立與設定
1. 至 https://developers.line.biz/console/ 建立Providers
2. 進入剛建立的 Provider 頁面，Channels分頁下方點選 Create a Messaging API channel 創建 channel
3. 進入創建頁面後，點選創建Line官方帳號，依照表單填寫資料，填寫完畢點選確認，第二頁也是點選確認，看到第三頁代表官方帳號申請完畢
4. 進入 https://manager.line.biz/ 官方帳號管理後台，點選剛創建的帳號，點選同意直到進入後台
5. 點選右上角設定，功能切換底下點選「接受邀請加入群組或多人聊天室」
6. 點選左側欄「回應設定」，啟用「Webhook」選項，點選左側欄 Messaging API，點選「啟用Messaging API」，選擇指定的 Provider，然後按同意直到結束
7. 回到 https://developers.line.biz/console/ 進入Provider畫面，到 Basic settings 複製 Channel secret 更新 app.py CHANNEL_SECRET 內容，到 Message API 複製 Channel access token
 更新 app.py CHANNEL_ACCESS_TOKEN 內容 (如果尚未建立token，請點選Issue)
8. 啟用 app.py 後，下載 https://ngrok.com/downloads/windows ngrok 並開啟外網連結，將連結複製到line bot 後台的 Webhook 網址上並點選儲存
9. 把 line bot 加入群組內就可以看到group id，將group id與Channel access token更新到test.py 並執行後即可看到訊息發送成功