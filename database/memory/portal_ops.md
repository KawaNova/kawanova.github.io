# KawaNova 公開ポータル運用の定石

対象: `kawanova.github.io`（`build_portal.py` / `index.html` / `app-ads.txt` / `robots.txt` / `sitemap.xml`）
運用ルール: **追記禁止・上書き圧縮（最大80行以内）**

## サイト保守・公開前チェック
- **公開リポジトリ前提**: `KawaNova/kawanova.github.io` は完全公開（public）。`.env`・非公開 URL・開発中メモを残さない。
- **`build_portal.py` と静的ファイル**: ポータルページの構造や掲載一覧を更新する際は `build_portal.py` を確認し、出力 `index.html` と `assets/` に崩れがないか検証する。
- **広告・クローラー設定**: `app-ads.txt` は Play / AdMob 認証の正本。`robots.txt` と `sitemap.xml` は新規ページ追加・削除と同期させる。
- **プライバシーポリシー**: 個別アプリのポリシー本体は `privacy-policy` リポジトリ（`https://kawanova.github.io/privacy-policy/<slug>.html`）が担うため、ここへ重複配置しない。
