# homepage-ai-app-studio

AI App Studio（自分のサーバー・ドメインにアプリをかんたんに公開できるサービス）の紹介サイト（Flask + PostgreSQL / Docker Compose）

## 構成
- `app.py` … Flask アプリ（トップページ `/`、問い合わせ送信 `POST /contact`、ヘルスチェック `/healthz`）
- `templates/guide_github.html` … GitHubの登録方法マニュアル（`/guide/github`）
- `templates/index.html` … トップページ（お悩み・使い方4ステップ・できること・プラン・比較・安全への取り組み・FAQ・お問い合わせフォーム）
- `static/` … CSS / JS
- お問い合わせは PostgreSQL の `inquiries` テーブルに保存されます（初回送信時に自動作成）

## ローカル起動
```bash
docker compose up --build
# http://localhost:8080
```

## 環境変数
- `SECRET_KEY` … 本番では必ず設定してください
- `AAS_URL` … AI App Studio 本体の URL（既定: `https://ai-app-studio.jp`）。「無料で登録」「ログイン」ボタンが本体の `/log-analysis/register`・`/log-analysis/login` に飛びます
