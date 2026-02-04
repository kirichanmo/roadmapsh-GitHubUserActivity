# GitHub User Activity

[roadmap.sh](https://roadmap.sh) のプロジェクト課題の成果物です。

**課題URL:** https://roadmap.sh/projects/github-user-activity

## 概要

GitHubユーザーの公開アクティビティを取得して、PushとPullRequestの数を表示するCLIツールです。

## 使い方

```bash
# 依存関係のインストール
uv sync

# 実行
uv run python main.py
```

プロンプトが表示されたら、以下の形式で入力:

```
github-activity <username>
```

## 出力例

```
˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙ ˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙
octocat's Outputs💫
 - 5 Pushes🚀
 - 2 PullRequests📦️
˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙ ˚ ༘ ♡ ⋆˙ ꒰ა ♡ ໒꒱ ˚ ༘ ♡ ⋆˙
```
