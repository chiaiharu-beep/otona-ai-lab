---
name: post-analysis
description: "Threadsやnoteの反応データを分析し、投稿の改善、横展開、発信方針の見直しを行う場合に使用する。"
---

# 投稿分析・改善

## 目的

実測データと投稿の狙いを照らし合わせ、次の投稿で試せる改善を考える。

## 入力情報

- 投稿文
- 投稿日、表示回数、いいね数、コメント数、保存数、その他の反応データ（任意）

## 参照ファイル

以下はリポジトリルートからのパス。

- [`AGENTS.md`](../../../AGENTS.md)
- [`agents/analyst.md`](../../../agents/analyst.md)
- [`agents/threads-writer.md`](../../../agents/threads-writer.md)
- [`knowledge/concept.md`](../../../knowledge/concept.md)
- [`knowledge/customer-needs.md`](../../../knowledge/customer-needs.md)
- [`rules/content-criteria.md`](../../../rules/content-criteria.md)
- [`posts/post-history.md`](../../../posts/post-history.md)
- [`analysis/`](../../../analysis/)

過去の改善記録は `analysis/` にある場合に参照する。作業に必要な資料が未整備なら、その旨を報告する。

## 作業手順

1. 本人が提供した実測データを整理し、未提供の数値を「未取得」とする。商品需要を検証する投稿では、[商品につながる投稿テーマ](../../../products/product-theme-map.md)と[商品需要の検証記録](../../../analysis/product-validation.md)を参照し、無料体験への反応・購入意向・販売実績を分けて扱う。
2. 投稿目的、テーマ、書き出しを確認し、実測値やコメントから良かった点を整理する。
3. 反応につながった可能性がある要因を仮説として示し、改善点を整理する。
4. 横展開できる投稿ネタを3案出し、次に検証することを決める。

## 出力形式

- 投稿の基本情報
- 実測データ
- 良かった点
- 反応の要因に関する仮説
- 改善案
- 横展開案3つ
- 次の検証項目

## 注意事項

表示回数に加え、共感、読者との交流、投稿目的との一致を評価する。少数のデータから傾向を断定せず、実測と仮説を区別する。本人から記録を依頼された場合は、`posts/post-history.md` または `analysis/` 内の適切なファイルに保存する。
