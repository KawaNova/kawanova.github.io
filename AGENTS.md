# kawanova.github.io — 公開開発者ポータル規約 (AGENTS.md)

当リポジトリは KawaNova の公開 GitHub Pages ポータルサイト（`https://kawanova.github.io/`）。全 AI ツール共通の起動正本。

## 1. 絶対地雷 TOP 5
1. **`app-ads.txt` の誤削除・上書き禁止**: AdMob 収益・審査に直結するため、編集・削除前に必ず内容を確認する。
2. **秘密情報・個人情報の公開禁止**: パブリックリポジトリのため、API キー・本番 ID（AdMob 公開許可以外の秘密）・プライベートな下書きや認証情報を絶対に置かない。
3. **`index.html` の直編集より `build_portal.py` を確認**: 生成スクリプトがある箇所は `build_portal.py` と整合させたうえで `index.html` を更新する。
4. **公開リンク切れ・`sitemap.xml` / `robots.txt` 不整合禁止**: 各アプリやプライバシーポリシー（`/privacy-policy/`）へのリンク切れを残さない。
5. **未確認のまま本番 `push` 禁止**: 公開サイトに即時反映されるため、差分確認後にコミット・指示に従い push する。

## 2. 長期記憶インデックス (`database/memory/` — 各80行以内・上書き圧縮)

開始時は本ファイルのみ読み、作業に関係するトピックだけをオンデマンドで開く。

| ファイル | 主な対象テーマ | 参照タイミング |
| :--- | :--- | :--- |
| [portal_ops.md](database/memory/portal_ops.md) | `build_portal.py`・`app-ads.txt`・`sitemap.xml` 保守定石 | ポータル改修・公開ファイル更新時 |

- **やり取り中の知見外部化＆週次自動定着**: コミット時は原因・制約を1行含め、毎週日曜 22:15（`Asia/Tokyo`）の **`Weekly Memory Consolidate (All Depts)`** が排他ガード・`Memory-Consolidated: true` 起点取得・`[LOCKED]` 保護（最大8ファイル）の上で `database/memory/*.md`（各80行以内）を上書き圧縮し、限定コミット＆プッシュする。
