# ラタムベラ イタリア語（it）再翻訳 引き継ぎメモ（2026-12-05）

## 場所
- リポジトリ: YukiIkemori/latamvela、ブランチ `claude/project-thread-p6tih1`（main の 3af6fce5 から。全作業はpush済み）。PRはまだ作っていない。
- 同じ内容をリポジトリの `docs/handover-it.md` にも置いた。

## 進み具合
- 11カ国（peru chile argentina brazil colombia mexico costa-rica ecuador bolivia guatemala panama）、全219本の `content/<国>/it/*.json` を現在の英語から翻訳し直して適用・stamp済み（status は `translated`）。
- `translation_batch.py extract <国> it` を11カ国全部で再実行して、翻訳待ちが0件であることを確認した。
- 翻訳はSonnet 5.5のサブエージェントが、国ごとに6チャンクで並列に行った（register は voi）。各担当が自分の記事だけ translation_check と translation_qa short を通している。

## 既知の translation_check エラー（誤検出または英語側。直さなくてよい）
- 英語のキーワードが3未満の記事（"fewer than 3 keywords"）。英語は変えない決まり。
- 「28 e 30, 300 m」「88, 800 m」「1,392 km」「4½ ore」「24 ore su 24」「年なしの日付」などを数値・通貨・日付と誤読するもの。
- 住所・店名・料理名が英語と同じになるもの。
- 要確認: 全国分を通した translation_check の結果は、まだ一度も確認していない。次に必ず全体を回すこと。

## 残り手順（latamvela-translate / precheck-translation / review-translation）
1. 全国で `python3 tools/translation_numbers.py` と `python3 tools/translation_check.py <国> it` を回し、本物のエラー（インラインリンクの欠落、数字の欠落など）を直す。`translation_qa.py short` も全国で。
2. `latamvela-precheck-translation`：翻訳していないワーカーによる全文の忠実度チェック（1言語あたり約4グループ）、数字の書式、残りの抜き取り検査。
3. `latamvela-review-translation`：レビュー。再確認は前回の指摘が直ったかのチェックリスト方式で、新しい採点者での再採点はしない。
4. レビュー後に overlay を `reviewed` → `published` にする。`site/country-policy.json` の `liveLanguages` には it が既に入っている。
5. 第3波97本の旧英語用 `content/_frozen/<国>/` は、it の overlay を使わなくなった分だけ消す（他言語がまだ使っている間は、ファイル自体は残す。CLAUDE.md参照）。
6. ビルド確認: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`。
7. PRはドラフトで作り、ローカルで通してから ready にして CI を1回だけ回す。main へのマージ（公開）の前に、ユウキさんに確認する。
8. `docs/editions/<国>.md` に it の stage・コミット・結果を書く。

## 決定事項
- 英語本文は変えない。誤りは報告だけ。
- 他言語のファイルには触れない（言語ごとに別スレッドで並行している）。
- 同時に動かせるサブエージェントは最大20。
- 作業用ファイル（`.work/translations/`）はコミットしない。必要なら `translation_batch.py extract <国> it --all` で作り直せる。

## 今の状態
- ユウキさんの指示（16:23）で作業を一旦停止。コミット・push済み。再開の指示待ち。
