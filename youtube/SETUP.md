# One-time setup: free YouTube API (about 10 minutes)

Use the Google account that owns the channel (vinodinajmer@gmail.com).

1. Open https://console.cloud.google.com/projectcreate, name the project `vkvsir-youtube`, and click **Create**.
2. Open https://console.cloud.google.com/apis/library/youtube.googleapis.com and click **Enable**.
3. Open https://console.cloud.google.com/auth/branding (the "OAuth consent screen"):
   - App name `VKV Sir YouTube tool`; your email as the support and contact email
   - Audience: **External**
   - Under **Audience → Test users**, add your own email
   - Leave it in **Testing**; it doesn't need to be published
4. Open https://console.cloud.google.com/auth/clients and click **Create client**:
   - Application type: **Desktop app**, name `vkvsir-pc`
   - Click **Download JSON**
5. Save the downloaded file as:
   `C:\Users\Vinod\Documents\vkvsir-testlab\youtube\client_secret.json`
6. Tell Claude "done". On the first run a browser tab opens. Sign in, choose the channel, and click **Allow**.
   Google will warn "Google hasn't verified this app". That is normal for your own private tool: click **Continue**.

The client file and the saved token stay on your computer only. They are excluded from git, so they never reach GitHub.
