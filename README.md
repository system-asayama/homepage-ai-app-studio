# homepage-ai-app-studio

AI App Studio（AIで自分のアプリを作れるサービス）の紹介サイト（Flask + PostgreSQL / Docker Compose）

## 構成
- `app.py` … Flask アプリ（トップページ `/`、問い合わせ送信 `POST /contact`、ヘルスチェック `/healthz`）
- `templates/index.html` … トップページ（使い方・機能・作れるアプリ・比較・FAQ・申し込みフォーム）
- `static/` … CSS / JS
- お問い合わせは PostgreSQL の `inquiries` テーブルに保存されます（初回送信時に自動作成）

## ローカル起動
```bash
docker compose up --build
# http://localhost:8080
```

本番では環境変数 `SECRET_KEY` を設定してください。
