# homepage-ai-app-studio

AI App Studio（AIでアプリを作る・公開する・見守る・直すサービス）の紹介サイト（Flask + PostgreSQL / Docker Compose）

## 構成
- `app.py` … Flask アプリ（トップページ `/`、問い合わせ送信 `POST /contact`、ヘルスチェック `/healthz`）
- `templates/index.html` … トップページ（はじめ方・できること・AI解析・比較・セキュリティ・FAQ・利用申請フォーム）
- `static/` … CSS / JS
- お問い合わせは PostgreSQL の `inquiries` テーブルに保存されます（初回送信時に自動作成）

## ローカル起動
```bash
docker compose up --build
# http://localhost:8080
```

## 環境変数
- `SECRET_KEY` … 本番では必ず設定してください
- `AAS_URL` … AI App Studio 本体の URL（例: `https://studio.example.com`）。設定すると「無料で登録」「ログイン」ボタンが本体の `/log-analysis/register`・`/log-analysis/login` に飛びます。未設定時はページ内の利用申請フォームへ飛びます
