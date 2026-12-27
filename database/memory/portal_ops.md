# KawaNova 公開ポータル運用の定石

対象: `kawanova.github.io`（`build_portal.py` / `index.html` / `app-ads.txt` / `robots.txt` / `sitemap.xml`）
運用ルール: **追記禁止・上書き圧縮（最大80行以内）**

## サイト保守・公開前チェック
- **公開リポジトリ前提**: `KawaNova/kawanova.github.io` は完全公開（public）。`.env`・非公開 URL・開発中メモを残さない。
- **`build_portal.py` と静的ファイル**: アプリ増減時は `build_portal.py` の `APPS`（現在 14 本）・`templates/top.html`・`apps/index.html` を合わせて更新し、`python build_portal.py` で `index.html` を再生成して崩れを検証する。
- **拡張ハブ (`/extensions/`)・広告・クローラー設定**: Chrome 拡張の公開ハブ（日英 `/extensions/`・`/extensions/en/`）および公開アイコン（`extensions/assets/`）は孤立した `pages.dev` ではなく当サイト配下へ集約する。`app-ads.txt` は Play / AdMob 認証の正本のため触らず、`robots.txt` と `sitemap.xml` は新規ページ追加・削除と同期させる。
- **プライバシーポリシー**: 個別アプリのポリシー本体は `privacy-policy` リポジトリ（`https://kawanova.github.io/privacy-policy/<slug>.html`）が担うため、ここへ重複配置しない。
