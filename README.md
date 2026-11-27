ダウンロード後、必要パッケージをcmdでインストールする。
コマンド：pip install discord.py sqlalchemy aiosqlite pydantic-settings

https://discord.com/developers/homeにアクセスする。

アプリケーションに移動する。

新しいアプリケーションを押す。

アプリ名を入れて作成。

左メニューのBotをクリックし、トークンをリフレッシュする。

作成したトークンをbotフォルダのsrcと同じ階層に.envを作り、DISCORD_TOKEN=トークン　を記載して保存。

Bot下のPrivileged Gateway Intentsで、SERVER MEMBERS INTENTとMESSAGE CONTENT INTENTを選択する。

左メニューのOAuth2をクリックし、URL GeneratorでBot招待URLを作る。

Scopesでbotとapplications.commandsにチェック。

Bot Permissionsで、Manage Channels、Move Members、View Channels、Connect、Send Messages、Use Application Commands、Manage Rolesをチェックする。

URLが生成される。

生成されたURLをブラウザで開いて、認証を通す。

cmdでディレクトリをC:\Users\xxx\OneDrive\ドキュメント\discordbot\一時チャンネルbotに移動させてから、main.py 実行する（例：python -m src.main）。

Discordで/lobbyを入力して表示されれば成功。

