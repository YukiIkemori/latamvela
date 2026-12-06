# 引き継ぎメモ: ラタムベラ 全219本の英語→オランダ語(nl)再翻訳

作成: 2026-12-05（ユウキさんの指示で作業を一時停止）。ブランチ `claude/project-thread-7qzv7p`（リポジトリ YukiIkemori/latamvela、main から分岐、PR 未作成）。

## 目的と決定事項
- 第3波の英語（content/<国>/en/）全219本を nl に翻訳し直す（第3波97本の旧翻訳は content/_frozen/ の旧英語から作られ公開中。新しい overlay が published になると自動で切り替わる）。
- 手順はスキル latamvela-translate → latamvela-precheck-translation → latamvela-review-translation。英語本文は変えない（誤りは報告のみ）。再採点は前回の指摘が直ったかを見るチェックリスト方式。
- 全 nl 記事が新しくなったら content/_frozen/ の使われなくなった nl 分を削除（CLAUDE.md参照）。鮮度確認は docs/expansion-2026-12-followups.md。
- PR を作り CI を通したら、main へのマージ（公開）前にユウキさんへ確認。PR はドラフトで作り、ローカルで build/validate してから ready にする（Actions 課金）。
- 翻訳者表記: LATAMVELA_TRANSLATOR="Claude (Sonnet 5.5)"。モデルは Sonnet、エフォート medium、サブエージェント並列（同時20まで）。

## 進み具合（翻訳・適用・stamp 済み = 状態 translated）
- 完了（各国6チャンク全て）: peru, bolivia, panama, ecuador, argentina, brazil, chile, guatemala, costa-rica, colombia の1〜4・6、いずれも translation_qa short は0。
- colombia part-05: `.work/translations/colombia/nl-part-05.out.json` は存在するが、担当エージェントが報告なしで終了。適用済みか未確認（.work は git 対象外なので、新しい環境では再 extract から）。確認方法: colombia の該当記事（part-05 に含まれる記事）の overlay が新英語から作られているか。
- mexico: part-01・02 は完了。part-03〜06 は未着手（同時20制限で起動できず）。
- 注意: .work/ はコミットされない。続きは `python3 tools/translation_batch.py extract <国> nl`（既定で未翻訳・古い overlay だけ）→ `split <国> nl 6` → 各チャンクを Sonnet に `.work/nl-task.md` 相当の指示で翻訳 → apply → `--stamp` → translation_check / translation_qa short。タスク指示の文面: 各チャンクの out.json を作り、apply、stamp、自分の記事のエラーを直す、keywords 不足は無視、他チャンクに触らない、git は実行しない。

## 残り手順
1. colombia part-05 の確認、mexico part-03〜06 の翻訳。
2. keywords の復元: 英語記事に keywords が無く、新 overlay も keywords が空のため translation_check が「fewer than 3 keywords」エラーを出す（全記事）。旧 overlay（git の元コミット main）の keywords を戻す方針（`git show origin/main:content/<国>/nl/<slug>.json` の keywords）。ユウキさんに確認してもよい。
3. チェッカー誤検知の整理（翻訳は正しいが検査が通らない）:
   - 「1,050」「1,392」「Route 40, 945 m」のような千位区切りと別数字の隣接を、英語側の数値解析が誤って分割（peru/chile/argentina/ecuador の health-and-safety、bariloche、transport-argentina、puerto-varas、brazil-10-days、costa-rica の where-to-stay・health-and-safety）。
   - 「Tuesday 2 March」を 2028 と解釈（panama-trip-cost, first-trip-panama）。英語は変えず、チェッカーまたは waiver で対応する案を報告。
   - 他チャンク完了後に残る inline link エラーは、全チャンク適用後に再確認（途中は他チャンクの旧 overlay が原因）。
4. precheck（独立の全文照合、about 4グループ）→ 国ごとの自己計測サンプル → review-translation。翻訳した者とは別のワーカーで。
5. 全国 translation_check 0 errors、build + validate（`cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`）、unittest。
6. docs/editions/<国>.md の更新（stage translated、ブランチ、コミット）。
7. 使われなくなった content/_frozen/<国>/ の nl 用コピーの整理は、nl が published になってから（他言語の frozen が同じファイルを使うため、全言語分が揃うまで消さない可能性あり）。CLAUDE.md の記述を確認。
8. ドラフトPR → ready → CI → ユウキさんの確認 → マージ。

## 実装上の注意（エージェントから出た知見）
- 説明文は50〜170字、タイトルは80字以内。VIP は大文字で書くとローマ数字扱いされる。「jaren 1980」のように年代を数字で書くとチェックが通る。
- 用語統一: Colcacanyon、middenklasse、Panama-Stad、Guna Yala、Goede Week、Nationaal Park Vulkaan Arenal 等。

## 2026-12-06 status (finished)
- All 219 nl overlays retranslated; independent fidelity review of every country, residual samples (seed 11) on argentina, chile, mexico, peru all passed (2, 2, 4, 3 of 150, 0 booking-critical).
- 209 overlays `published`. 10 stay at main's published overlay because `translation_check` has false positives on them (English "1,050" read as 1 and 50, "MXN 700–800", "Tuesday 2 March" read as 2028): bariloche, transport-argentina, brazil-10-days, puerto-varas-and-frutillar, health-and-safety-costa-rica, where-to-stay-costa-rica, health-and-safety-ecuador, mexico-city, first-trip-panama, panama-trip-cost. Their new translations (status translated) are on branch `claude/nl-held-overlays`; publish them when the checker is fixed. `content/_frozen/` nl copies are kept (4 still used).
- No indexable page of main is lost (compared built output).

## Acceptance samples (150 long strings, native proofreaders that did not translate or review)
Seed 11: argentina 2, chile 2, mexico 4, peru 3. Seed 21: brazil 2, colombia 0, costa-rica 5 (of 140 current rows; 10 rows came from the two held, stale overlays), ecuador 0, bolivia 0, guatemala 2, panama 0 (6 stale rows excluded). All PASS (at most 5, 0 booking-critical). Note: the sample packet pairs strings with the current English, not the `_frozen` copy, so rows of frozen guides need comparing against the frozen file.
