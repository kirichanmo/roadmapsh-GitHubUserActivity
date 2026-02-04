# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

GitHub User Activity CLI - GitHubユーザーの公開アクティビティを取得して表示するコマンドラインツール。

## Commands

```bash
# 依存関係のインストール
uv sync

# アプリケーションの実行
uv run python main.py
# 入力プロンプトで: github-activity <username>
```

## Architecture

シンプルな単一ファイル構成のCLIアプリケーション。

- `main.py`: エントリーポイント。標準入力から`github-activity <username>`形式でコマンドを受け取り、GitHub Events APIを呼び出してイベントタイプを出力する。
