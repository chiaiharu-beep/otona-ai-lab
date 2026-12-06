---
name: threads-post
description: "Threadsの投稿企画、投稿文作成、書き直し、過去投稿の横展開を行う場合に使用する。"
---

# Threads投稿作成

## 目的

本人の言葉と実体験を活かし、読者がAIを身近に感じられるThreads投稿を作る。

## 入力情報

- 投稿テーマまたは管理ID（任意）
- 投稿目的、本人の体験、希望する投稿数（任意）
- 書き直しや横展開の場合は、対象の投稿文または履歴

## 参照ファイル

以下はリポジトリルートからのパス。

- [`AGENTS.md`](../../../AGENTS.md)
- [`knowledge/concept.md`](../../../knowledge/concept.md)
- [`knowledge/content-pillars.md`](../../../knowledge/content-pillars.md)
- [`knowledge/persona.md`](../../../knowledge/persona.md)
- [`knowledge/customer-needs.md`](../../../knowledge/customer-needs.md)
- [`knowledge/customer-pain-map.md`](../../../knowledge/customer-pain-map.md)（必要に応じて）
- [`knowledge/ras-keywords.md`](../../../knowledge/ras-keywords.md)（企画や書き出しに必要な場合）
- [`knowledge/personal-story.md`](../../../knowledge/personal-story.md)
- [`knowledge/lessons-learned.md`](../../../knowledge/lessons-learned.md)
- [`agents/threads-writer.md`](../../../agents/threads-writer.md)
- [`agents/reader-reviewer.md`](../../../agents/reader-reviewer.md)
- [`rules/writing-style.md`](../../../rules/writing-style.md)
- [`rules/content-criteria.md`](../../../rules/content-criteria.md)
- [`rules/quality-checklist.md`](../../../rules/quality-checklist.md)
- [`rules/feedback-log.md`](../../../rules/feedback-log.md)
- [`posts/post-ideas.md`](../../../posts/post-ideas.md)
- [`posts/topic-map.md`](../../../posts/topic-map.md)
- [`posts/post-backlog.md`](../../../posts/post-backlog.md)と[`posts/initial-posting-plan.md`](../../../posts/initial-posting-plan.md)（投稿ネタの選定・進捗確認）
- [`posts/post-purpose-map.md`](../../../posts/post-purpose-map.md)（投稿目的を選ぶとき）
- [`posts/topic-clusters.md`](../../../posts/topic-clusters.md)と[`posts/publishing-sequences.md`](../../../posts/publishing-sequences.md)（シリーズ・連続投稿）
- [`posts/post-history.md`](../../../posts/post-history.md)
- [`posts/post-examples.md`](../../../posts/post-examples.md)
- [`posts/awareness-post-examples.md`](../../../posts/awareness-post-examples.md)（認知投稿の作成に必要な場合）
- [`posts/hook-library.md`](../../../posts/hook-library.md)（書き出しを考えるときに必要な場合）
- [`posts/post-templates.md`](../../../posts/post-templates.md)（本文型と既存テンプレート）
- [`posts/successful-posts.md`](../../../posts/successful-posts.md)

必要に応じて投稿見本から口調や改行を参考にし、投稿目的に合うテンプレートを選ぶ。書き出しや選択肢、結果の見せ方を考える際は、必要に応じて[`research/competitor-content-elements.md`](../../../research/competitor-content-elements.md)を参照し、抽出した構成を一要素ずつ試す。見本の採用・公開状況を確認し、丸ごとの使い回しを避ける。反応の良かった投稿記録は、実測データがある場合のみ分析に使う。書き直しでは、必要に応じて修正記録を確認する。作業に必要な資料が未整備なら、その旨を報告する。

## 作業手順

1. 投稿テーマと目的を確認する。管理IDが指定されたら `posts/topic-map.md` の該当企画を参照する。テーマもIDも未指定なら、`knowledge/content-pillars.md` の初期投稿配分を参考に、テーママップから候補を選ぶ。目的が未指定ならテーマに合う目的を示し、投稿数が未指定なら1案を作る。シリーズ・連続投稿では上記の2ファイルを参照し、投稿順が指定されたら該当する投稿テーマIDと顧客心理IDを確認する。

   短い指示で投稿ネタを選ぶ場合は、必要に応じて進捗一覧と初期発信計画を参照する。承認済みの発信順序、進捗、投稿履歴を照合して、目的・内容の重複を避け、制作負担と事前確認を見て候補を選ぶ。既存作品や実体験を優先し、認知・教育・信頼・改善へ展開する。公開条件が残る場合は必要な準備を提示し、投稿効果が未検証なら明記する。

   必要に応じて投稿目的マップを参照し、投稿ごとの主目的を一つ決める。認知は気軽に楽しめる体験、教育・実践は一つの実践や制作工程、信頼は本人の確認済みの実体験を軸にする。需要検証では無料体験への反応と購入意向を分ける。
2. 関連するナレッジと実体験を読み、読者の興味や悩みに合う切り口と書き出しを選ぶ。共感投稿やミニ診断では、必要に応じて `knowledge/customer-pain-map.md` の生活場面・悩みの仮説と関連投稿テーマIDを参照する。`posts/post-history.md` で公開状況を確認し、未公開の投稿を公開済みとして扱わない。同じ内容の繰り返しを避け、前の投稿の実測データや本人の感想があれば活用する。横展開では関連IDを使い、一つの制作物から体験、共感、制作方法、実践記録、改善、需要検証へつなげる。既存の制作物の活用を優先する。

   企画や書き出しを考える際は、必要に応じて `knowledge/ras-keywords.md` を参照し、投稿テーマIDと顧客心理IDに関連する語を優先する。読者の生活場面・興味・本音に合わせて必要な言葉だけを選び、同じ書き出しの繰り返しを避ける。本人の実体験と読者心理の仮説を区別し、投稿結果をもとに言葉を見直す。

   書き出しを作るときは必要に応じてフック集を参照し、投稿目的・テーマ・顧客心理に合い、本文と一致する書き出しを選ぶ。本人の自然な口調と確認済みの実体験を優先し、短く印象に残る案も検討する。フックや語尾の使い回しを避け、実際の投稿結果や本人の修正指示を活かす。未検証の見本は候補として扱う。

   認知投稿では必要に応じて、認知投稿見本集から目的とテーマに合う見本を選び、構成・口調・読者に届ける価値を参考に、新しい投稿を作る。本人の修正指示と確認済みの実体験を優先する。未公開の見本は下書きとして参照し、見本の改善には実際の投稿結果を使う。
3. 投稿担当の指示と文体ルールに沿って、自然な50代女性の口調で書く。

   本文作成時は必要に応じて `posts/post-templates.md` を参照し、主目的に合う本文型（BF-01〜BF-06）を選ぶ。フックと本文を一致させ、中心メッセージは一つ、教育は一つの実践に絞る。CTAや問いかけは必要に応じて使い、文字数や型は目安とする。本人の自然な口調、確認済みの体験や修正指示、読者に届ける価値を優先し、作業に必要なナレッジを選んで参照する。
4. 読者目線担当の観点で見直し、公開前チェックリストに基づいて修正する。
5. 本人がコピーして使える完成文を提示する。

## 出力形式

- 投稿テーマ
- 投稿目的
- 完成した投稿文
- 未確認事項（ある場合のみ）

## 注意事項

本人の言葉を優先し、提供されていない体験は書かない。未実践の内容を本人の体験として扱わない。無理な販売誘導は避ける。投稿の公開は本人が行う。
