#!/usr/bin/env python3
"""KawaNova ポータルトップ生成スクリプト。

templates/top.html を index.html に書き出す。
デザインは /apps/ と同じ「駅の案内板×問題集の索引」。
アプリが増減したら APPS と templates/top.html、apps/index.html を合わせて直す。
app-ads.txt には触れない。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 2027-01-01 更新の製品版16本
APPS = [
    ("資格・語学", "FP3級 過去問528問", "com.kawanova.fp3trainer"),
    ("資格・語学", "簿記3級 仕訳ドリル", "com.kawanova.bokijournal"),
    ("資格・語学", "ITパスポート過去問1500問", "com.kawanova.itpassport"),
    ("資格・語学", "基本情報技術者 科目A 過去問ドリル641問", "com.kawanova.fekamokua"),
    ("資格・語学", "基本情報技術者 科目B 過去問・アルゴリズム特訓", "com.kawanova.fedrill"),
    ("資格・語学", "クラウドプラクティショナー問題集 for AWS(非公式)", "com.kawanova.awsclfdrill"),
    ("資格・語学", "Python3 基礎試験 模擬問題集", "com.kawanova.python3basic"),
    ("資格・語学", "Python3 実践試験 模擬問題集", "com.kawanova.python3practical"),
    ("資格・語学", "Python3データ分析試験 模擬問題集", "com.kawadev.python3basicdata"),
    ("資格・語学", "生成AIパスポート 突破ドリル - 400問一問一答", "com.kawanova.genaipassportdrill"),
    ("資格・語学", "英検準2級プラス 対策ドリル", "com.kawanova.eikenpre2plusdrill"),
    ("資格・語学", "衛生管理者ドリル｜703問", "com.kawanova.eiseikanrishadrill"),
    ("資格・語学", "JFT-Basicドリル｜日本語基礎テスト対策", "com.kawanova.jftbasicdrill"),
    ("暮らし・その他", "暇つぶしミニゲーム56選", "com.kawanova.arcade"),
    ("暮らし・その他", "ズボラFit AI", "com.kawanova.lazyfitnessai"),
    ("暮らし・その他", "犬の散歩 気温・路面温度チェック｜わんぽ", "com.kawanova.wanpo_alert"),
]


def main() -> None:
    template = ROOT / "templates" / "top.html"
    html = template.read_text(encoding="utf-8")
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    assert (ROOT / "app-ads.txt").exists(), "app-ads.txt が見つからない"
    print(f"index.html を生成しました（製品版 {len(APPS)} 本）")


if __name__ == "__main__":
    main()
