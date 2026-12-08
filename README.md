# homepage-ai-app-studio

AI App Studio のコーポレートサイト（Flask + PostgreSQL / Docker Compose）

## 構成
- `app.py` … Flask アプリ（トップページ `/`、問い合わせ送信 `POST /contact`、ヘルスチェック `/healthz`）
- `templates/index.html` … トップページ（サービス・強み・導入イメージ・開発の流れ・FAQ・お問い合わせ）
- `static/` … CSS / JS
- お問い合わせは PostgreSQL の `inquiries` テーブルに保存されます（初回送信時に自動作成）

## ローカル起動
```bash
docker compose up --build
# http://localhost:8080
```

本番では環境変数 `SECRET_KEY` を設定してください。
