# 繰り返し作業のスキル

市場調査の整理、投稿の見直し、公開後の振り返りなど、AIと繰り返し行う作業手順の置き場所です。

手順をまとめるときは、使う場面、用意するもの、作業の順番、完了時に確認することを書きます。AIに任せる役割ごとの指示は[役割別のAI指示書](../../agents/README.md)で管理します。

## スキル一覧

| スキル | 使用目的 |
| --- | --- |
| [Threads投稿作成](threads-post/SKILL.md) | 投稿企画、本文作成、書き直し、過去投稿の横展開 |
| [note記事制作](note-writing/SKILL.md) | Threads投稿や本人の体験をもとにした記事の分析、企画、制作、編集 |
| [投稿分析・改善](post-analysis/SKILL.md) | Threadsやnoteの反応の振り返り、改善案と横展開案の提案 |
| [AI情報リサーチ](ai-research/SKILL.md) | AIの機能や仕様、スマホでの活用方法、市場や競合の調査 |
| [商品企画](product-planning/SKILL.md) | 無料・有料note、プロンプト集、ワークブックなどの企画 |

## スマホからの依頼例

リポジトリを選択したCodexのチャットに、スキル名と依頼内容を入力します。

- 「threads-postを使って、家族写真をAIでイラストにした体験からThreads投稿を1案作って」
- 「note-writingを使って、このThreads投稿のnote記事企画を作って。今回は企画まで」
- 「post-analysisを使って、下に貼った投稿文と反応を分析して」
- 「ai-researchを使って、このAI機能がAndroidで使えるか調べて」
- 「product-planningを使って、AI初心者向けの体験ワークブックを企画して」

自動認識されない場合は、リポジトリルートからのパスを添えます。たとえば「`.agents/skills/threads-post/SKILL.md` を読み、その手順でThreads投稿を1案作って」と依頼してください。SNSやnoteの公開は本人が行います。
