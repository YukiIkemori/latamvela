# ラタムベラ pt（ポルトガル語）再翻訳 引き継ぎメモ（2026-12-05）

## 目的
全11カ国・219本の現在の英語（content/<国>/en/）を pt に訳し直す（ユウキさん依頼）。手順はスキル latamvela-translate → latamvela-precheck-translation → latamvela-review-translation。英語本文は変えない（誤りは報告だけ）。

## 場所
- リポジトリ YukiIkemori/latamvela、ブランチ `claude/project-thread-uqlsb7`（main 3af6fce5 から。PRはまだ作っていない）。
- 作業用ファイルは `.work/translations/<国>/pt-part-NN(.out).json` と `.work/pt-worker.md`（git管理外。別アカウントでは tools/translation_batch.py extract/split で作り直せる。overlay自体は content/<国>/pt/ にコミット済み）。

## 進み具合
- 翻訳: 66/66チャンク（11カ国×6）すべて Sonnet サブエージェントで翻訳・apply・stamp 済み（translator "Claude (Sonnet 5.5)"、状態は translated）。qa short は全チャンク 0。
- 直近の translation_check ERROR 数（国別）: argentina 17, bolivia 3, brazil 1, chile 2, colombia 0, costa-rica 6, ecuador 2, guatemala 3, mexico 4, panama 2, peru 9。多くは次の2種類で、翻訳側では直せない:
  1. 「keywords 3個未満」: 英語側が keywords を2個または0個しか持たない記事（多数）。英語は変えない決まりなので、ユウキさんに報告して判断をもらう（英語にキーワードを足す／checkを緩める）。
  2. checker の誤判定: 英語の「Route 40, 1,392 km」「Calles 28 and 30, 300 m」「Tuesday 2 March（年なし→2028と解釈）」「back on day 4, and MXN 6」などを数字・日付として誤読する。訳文は正しい。承認するかcheck側の修正をユウキさんに相談。
- ただし argentina 17 / peru 9 には上記以外の本物のエラーが残っている可能性あり。最新の check を国別に再実行して確認すること。

## 残りの手順
1. `python3 tools/translation_check.py <国> pt` を11カ国で実行し、上記以外のERRORを直す。`tools/translation_numbers.py` で数字表記（pt: 1500 / 15 000 / 小数カンマ）を確認（ワーカーによっては自分で変換済み、未変換のものあり）。
2. tu形の洗い出し: Escolhe/podes/teu/tua/tens/vais など。grep で3ファイルが該当（`grep -rlE "\b(Escolhe|podes|teu|tua|tens)\b" content/*/pt`）。você 形に直す。ブラジル語彙（ônibus, trem, celular, café da manhã）も確認。
3. 用語統一の掃除: "Instituto Costa-Riquenho de Turismo"/"costa-riquenho"（一部 "Costarriquenho" や英語のまま "Costa Rican Tourism Board" が残る）、"FCDO do Reino Unido"、ペルー地名（Cânion do Colca, Vale Sagrado, Caminho Inca, lago Titicaca）、cerro 小文字、など。
4. skill latamvela-precheck-translation（独立の全文忠実度チェック。訳したワーカーとは別のサブエージェントで）→ latamvela-review-translation（booking-critical の guides は特に）。再確認は前回指摘が直ったかのチェックリスト方式で、新しい採点者で再採点しない。
5. docs/editions/<国>.md に pt の段階を記録（translated→reviewed）。
6. 全記事が新しくなったら、第3波97本の content/_frozen/<国>/ のうち pt 用に使われなくなったコピーを消す（ただし他言語がまだ使っている間は残す。frozen は言語ごとではなく記事ごとなので、14言語すべてが新overlayになるまで消せない可能性が高い。generate/validate の挙動を確認すること）。
7. ビルド・検証: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`、`python3 -m unittest discover -s tools -p 'test_*.py'`。
8. PR は draft で作る（CI課金のため）。CI を通したら main へのマージ（公開）の前にユウキさんに確認する。PR本文の先頭には所定の attribution 2行を付ける。

## 決定事項・注意
- pt は ヨーロッパ・ポルトガル語、você 形（tu 形は不可）。
- 第3波97本は旧翻訳が frozen から公開中。新overlayが published になると自動で切り替わる。第1・2波の122本は今は英語noindex。
- 公開（published）にするのは review 後。ステータスを一括で flip しない。
- サブエージェントの同時数は20。1チャンク約70K字、1本5〜7分。
- ワーカー指示書の要点: translator.md に従い、você 形、previousTranslation は用語の参考のみ、gitは触らない。
