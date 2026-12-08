import os
import logging

from flask import Flask, render_template

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or "dev-secret-change-me"

# AI App Studio 本体の URL（既定: https://ai-app-studio.jp）。
# 「無料で登録」「ログイン」ボタンはここの登録・ログイン画面へ飛ぶ。
AAS_URL = (os.environ.get("AAS_URL") or "https://ai-app-studio.jp").rstrip("/")
log = logging.getLogger(__name__)


# 無料モニター（先着10名・レビュー協力者限定）の残り枠。
# 枠が埋まったら環境変数 MONITOR_SLOTS_LEFT を減らす（0 で「受付終了」表示）。
try:
    MONITOR_SLOTS_LEFT = max(0, int(os.environ.get("MONITOR_SLOTS_LEFT", "10")))
except ValueError:
    MONITOR_SLOTS_LEFT = 10

# 申し込み・お問い合わせはこの外部フォームで受け付ける
CONTACT_URL = "https://tax-lawyer.biz/contact/"

BLOG_URL = "https://note.com/systemz_eirishi"
# ConoHa VPS のアフィリエイト（もしもアフィリエイト）
CONOHA_AFF_URL = "https://af.moshimo.com/af/c/click?a_id=5969097&p_id=2540&pc_id=5631&pl_id=52639"
CONOHA_AFF_PIXEL = "https://i.moshimo.com/af/i/impression?a_id=5969097&p_id=2540&pc_id=5631&pl_id=52639"
XSERVER_AFF_URL = "https://px.a8.net/svt/ejp?a8mat=4BILSZ+GDF5O2+CO4+25FF82"
XSERVER_AFF_PIXEL = "https://www13.a8.net/0.gif?a8mat=4BILSZ+GDF5O2+CO4+25FF82"


@app.context_processor
def inject_links():
    links = {
        "blog_url": BLOG_URL,
        "contact_url": CONTACT_URL,
        "monitor_slots_left": MONITOR_SLOTS_LEFT,
        # エックスサーバーVPS のアフィリエイト（A8.net）
        "xserver_aff_url": XSERVER_AFF_URL,
        "conoha_aff_url": CONOHA_AFF_URL,
        "conoha_aff_pixel": CONOHA_AFF_PIXEL,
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


@app.route("/guide/manual")
def guide_manual():
    return render_template("guide_manual.html")


@app.route("/guide/build")
def guide_build():
    return render_template("guide_build.html")


@app.route("/guide/dns-firewall")
def guide_dns():
    return render_template("guide_dns.html")


@app.route("/healthz")
def healthz():
    return "ok"
