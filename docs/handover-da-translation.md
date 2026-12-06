# 引き継ぎメモ: ラタムベラ デンマーク語(da)再翻訳

作成: 2026-12-05（ユウキさんの指示で一時停止）。対象: YukiIkemori/latamvela、担当言語は da のみ（他言語のファイルには触らない）。

## 目的
main の全219本の英語記事（content/<国>/en/）を da に翻訳し直す。第3波の97本は旧翻訳が content/_frozen/ の旧英語から作られて公開中で、新しい overlay が published になると自動で切り替わる。第1・2波の122本は今は英語の noindex。英語本文は変えない（誤りは報告だけ）。手順はスキル latamvela-translate → latamvela-precheck-translation → latamvela-review-translation。

## ブランチと進み具合
- ブランチ: `claude/project-thread-4hjk4k`（push 済み。PR はまだ作っていない）。
- 翻訳（適用・スタンプ済み、status=translated、translator "Claude (Sonnet 5.5)"）が終わった国: peru, chile, argentina, brazil, colombia, mexico, costa-rica, ecuador, bolivia（9カ国）。
- guatemala は 4/11 チャンク（記事の約3分の1）まで。残りの guatemala と panama（全部）が未了。
- 未了の国は、抽出時点で content/<国>/da/ に旧翻訳が残っている記事がある。それは sourceModifiedAt が現在の英語と違うので「古い」扱いになる。

## 再開手順（残り: guatemala, panama）
1. `git fetch origin claude/project-thread-4hjk4k && git checkout claude/project-thread-4hjk4k`
2. `.work/` は git-ignored なので引き継がれない。残りを抽出し直す:
   `python3 tools/translation_batch.py extract guatemala da` と `... extract panama da`
   （--all は付けない。古い記事・未作成の記事だけが出る。guatemala は約7チャンク分、panama は約10チャンク分、1チャンク約45,000文字を目安に `split <国> da N`）
3. 各チャンクを Sonnet のサブエージェントに渡す（同時20本まで）。指示: `.claude/skills/latamvela-translate/briefs/translator.md` に従う、LATAMVELA_TRANSLATOR="Claude (Sonnet 5.5)"、デンマーク語は du、git は触らない、自分の記事のエラーだけ直す。
4. 区切りごとに `git add content && git commit && git push`。

## 全国分が済んだあとの仕事
1. **keywords の補完**: 英語記事に keywords が無いため、抽出に keywords が出ず、overlay の keywords が空になって translation_check が「fewer than 3 keywords」を出す。旧 da overlay（`git show main:content/<国>/da/<slug>.json`）の keywords を復元する（検索語で事実ではない）。旧が無ければ、デンマーク語の検索語を3つ以上書く。peru-10-days は作業者が手で3つ入れ済み。
2. **誤検出の整理**: translation_check に出る次は誤検出で、翻訳は正しい: 「Route 5, 1,050 km」や「Calles 28 and 30, 300 m」のような住所＋数字を数として読む、住所だけの文が英語と同一、英語の「5 to 7 December」を2025年と読む。ほかに、本物のエラーとして first-trip-mexico / first-trip-costa-rica / first-trip-bolivia / la-paz / sucre などで「インラインリンク（[アンカー](country/slug)）の数・対象が違う」が出ていた記事がある。チャンク境界で他の担当の記事に出たものなので、最終の `python3 tools/translation_check.py <国> da` で全国分を確かめて直す。
3. `python3 tools/translation_numbers.py` で数字の書式（da: 150.000、小数 1,5）、`tools/translation_qa.py short|register <国> da` で短すぎ・register の確認。
4. **プレチェック**（latamvela-precheck-translation）: 翻訳者とは別のワーカーが全文照合（1言語あたり約4グループ）。自己測定の残りサンプルが合格基準を満たすまで。
5. **レビュー**（latamvela-review-translation）: 予約に関わる案内（入国・お金・安全・交通）はネイティブの目で通読。再確認は前回の指摘が直ったかのチェックリスト方式で、新しい採点者で再採点しない。
6. 使われなくなった da 用の `content/_frozen/<国>/` コピーを消す（新 overlay が published になり、どの overlay も使わなくなったもの。CLAUDE.md 参照）。鮮度確認の項目は docs/expansion-2026-12-followups.md。
7. ビルドと検査: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`、単体テスト `python3 -m unittest discover -s tools -p 'test_*.py'`。
8. PR はまず draft で作る（Actions は有料）。ローカルで通してからレディにして CI を1回だけ回す。**main へのマージ（公開）の前にユウキさんに確認する。** overlay の status は translated → reviewed → published と段階を守る（一括で上げない）。docs/editions/<国>.md の引き継ぎ記録も更新する。
9. PR 本文の冒頭に指定の attribution 2行を入れる。作成後、YukiIkemori を assignee にしてレビューを依頼する。

## 決まっていること
- 英語は変えない。誤りは報告だけ。他言語のファイルには触れない。
- 機械翻訳サービスは使わない。翻訳者が直接書く。
- 14言語は第3波英語のあとで翻訳し直す（ユウキさん 12/6）。1言語1スレッド、Sonnet・medium、サブエージェント並列。
- 今回の作業で分かったこと: サブエージェントの同時実行は20本まで。1チャンク約45,000英語文字なら1本あたり3〜5分で終わる。

## 更新 2026-12-06（停止時点）
- ブランチ `claude/project-thread-hggd02`（4hjk4k の続き）。全219本の da 翻訳が済み、keywords 復元済み。translation_check の残りエラーは既知の誤検出のみ（住所・日付の年なし・Route/住所の数字・whereToLook が英語と同一）。
- 独立した全文照合（fidelity）は93グループ全部が一度ずつ完了し、修正を反映済み（コミット済み）。
- 残り: (1) 全国横断のパターン掃除。ワーカーが他国で未修正と報告したもの: 「middag/middagstid/omkring middag」を正午の意味で使っている所（正しくは kl. 12 / frokosttid / midt på dagen）、「natten til」（X夜を前夜と誤訳）、「International Airport」の英語残り（airport.name と本文・ソース）、「Holy Week」英語残り、「kuttelgrød」→kallun、「pebersteg」→pebersteak、「pizza i stykker」→pr. stykke、「tømmerlimning」→træsamlinger、「ummurede」→ommurede、「airside」、「Cocoradalen」、「Caribisk/Caribien-siden」、「uregistreret alkohol」「sparesort」（mexico health）、「Allehelgensdag」（best-time-ecuador）、「elevatorer」（chile、ascensores＝kabelbaner）、「guanaco」→guanako、stray " | |"。grep して全 da で直す。(2) latamvela-precheck-translation の残りサンプル（translation_sample.py、新しいワーカー、150文字列、合格＝実エラー5行以下・予約関連1以下）、(3) translation_numbers、qa short/register、(4) status を reviewed→published（段階を守る）、docs/editions 更新、(5) generate/validate/unittest、draft PR、ready。_frozen は消さない。マージ前にユウキさんの確認。

## 更新 2026-12-06（PR 時点）
- 全219本の da 新訳が完了。独立の全文照合（93グループ）、パターン掃除、各国150文字列の残りサンプル（seed 61206、メキシコのみ予約関連2件で再サンプル seed 61207。全国合格）を実施。
- 198本を translated → reviewed → published にした。検査は `translation_check` 0エラー、generate/validate 通過、単体テスト 344 通過。
- チェッカーの誤検出（住所＋数字、年なしの日付、住所だけの whereToLook 等）が残る21本は、translated にせず main の公開版 overlay に戻した（公開ページは消えない）。新訳はブランチ `claude/da-held-new-translations` に保管。21本: argentina bariloche, transport-argentina, ushuaia / bolivia money-bolivia / brazil brazil-10-days / chile puerto-varas-and-frutillar, san-pedro-de-atacama / costa-rica health-and-safety-costa-rica, where-to-stay-costa-rica / ecuador ecuador-trip-cost, health-and-safety-ecuador / guatemala antigua-guatemala, festivals-and-events-guatemala, food-guatemala, volcano-hikes-near-antigua / panama best-time-panama, festivals-and-events-panama, first-trip-panama, panama-10-days, panama-7-days, panama-trip-cost。
- `content/_frozen/` は消していない。
