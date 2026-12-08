import os
import logging

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or "dev-secret-change-me"

DATABASE_URL = os.environ.get("DATABASE_URL")
# AI App Studio 本体の URL（既定: https://ai-app-studio.jp）。
# 「無料で登録」「ログイン」ボタンはここの登録・ログイン画面へ飛ぶ。
AAS_URL = (os.environ.get("AAS_URL") or "https://ai-app-studio.jp").rstrip("/")
log = logging.getLogger(__name__)


def _db():
    import psycopg2

    return psycopg2.connect(DATABASE_URL, connect_timeout=5)


def save_inquiry(name, email, company, message):
    """お問い合わせを DB に保存する。DB が無い環境ではログに残すだけ。"""
    if not DATABASE_URL:
        log.warning("DATABASE_URL 未設定のため問い合わせをログのみに記録: %s <%s>", name, email)
        return True
    try:
        with _db() as conn, conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS inquiries (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    company TEXT,
                    message TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
                )
                """
            )
            cur.execute(
                "INSERT INTO inquiries (name, email, company, message) VALUES (%s, %s, %s, %s)",
                (name, email, company, message),
            )
        return True
    except Exception:
        log.exception("問い合わせの保存に失敗しました")
        return False


BLOG_URL = "https://note.com/systemz_eirishi"
XSERVER_AFF_URL = "https://px.a8.net/svt/ejp?a8mat=4BILSZ+GDF5O2+CO4+25FF82"
XSERVER_AFF_PIXEL = "https://www13.a8.net/0.gif?a8mat=4BILSZ+GDF5O2+CO4+25FF82"


@app.context_processor
def inject_links():
    links = {
        "blog_url": BLOG_URL,
        # エックスサーバーVPS のアフィリエイト（A8.net）
        "xserver_aff_url": XSERVER_AFF_URL,
        "xserver_aff_pixel": XSERVER_AFF_PIXEL,
    }
    if AAS_URL:
        links["register_url"] = AAS_URL + "/log-analysis/register"
        links["login_url"] = AAS_URL + "/log-analysis/login"
    else:
        links["register_url"] = "#contact"
        links["login_url"] = None
    return links


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/guide/github")
def guide_github():
    return render_template("guide_github.html")


@app.route("/guide/xserver")
def guide_xserver():
    return render_template("guide_xserver.html")


@app.route("/guide/conoha")
def guide_conoha():
    return render_template("guide_conoha.html")


@app.route("/guide/ai-tools")
def guide_ai():
    return render_template("guide_ai.html")


@app.route("/guide/build")
def guide_build():
    return render_template("guide_build.html")


@app.route("/guide/dns-firewall")
def guide_dns():
    return render_template("guide_dns.html")


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    company = request.form.get("company", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or "@" not in email or not message:
        flash("お名前・メールアドレス・お問い合わせ内容を正しく入力してください。", "error")
        return redirect(url_for("index") + "#contact")
    if len(name) > 100 or len(email) > 200 or len(company) > 200 or len(message) > 5000:
        flash("入力が長すぎます。", "error")
        return redirect(url_for("index") + "#contact")

    if save_inquiry(name, email, company, message):
        flash("送信ありがとうございます。担当者よりご連絡いたします。", "success")
    else:
        flash("送信に失敗しました。時間をおいて再度お試しください。", "error")
    return redirect(url_for("index") + "#contact")


@app.route("/healthz")
def healthz():
    return "ok"
