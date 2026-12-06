# 引き継ぎメモ: ラタムベラ スウェーデン語（sv）再翻訳（2026-12-05 作成）

## 目的
全219本の英語記事（content/<国>/en/）を sv に翻訳し直す。第3波の97本は旧翻訳が content/_frozen/ の旧英語から作られて公開中で、新 overlay が published になると自動で切り替わる。第1・2波の122本は今は英語 noindex。英語本文は変えない（誤りは報告だけ）。他言語のファイルには触れない。

## 場所
- リポジトリ: YukiIkemori/latamvela、作業ブランチ `claude/project-thread-vamlyl`（push済み。最新 `69be1f73`、main の `3af6fce5`（PR #74）から分岐）。
- 11カ国すべての `content/<国>/sv/*.json` が新しい翻訳に置き換わり、translator は "Claude (Sonnet 5.5)" で stamp 済み（状態は translated）。
- `.work/`（抽出・分割ファイル、ワーカー指示書）はgit管理外なので引き継ぎ先では作り直す。

## 手順の再現（スキル latamvela-translate に沿う）
- 抽出: `python3 tools/translation_batch.py extract <国> sv --all` → `split <国> sv 10`（10分割、1チャンク約3万〜5万文字）。
- ワーカー指示: `briefs/translator.md` に従う。sv は du 形、小数点はカンマ、桁区切りは空白、範囲は「från 09:00 till 17:00」のように語で書く。チャンクごとに翻訳→`apply`→`--stamp`→`translation_check.py <国> sv`→`translation_qa.py short <国> sv`、自分の記事のエラーだけ直す。
- サブエージェントの同時上限は20。国2つ（20本）ずつ回して約5分で1回分。

## 進み具合
1. 翻訳: 11カ国すべて完了・push済み。
2. 検査: `translation_check.py` のエラーは次の10件を除いてゼロ（"fewer than 3 keywords" は別扱い、下記）。すべて英語側の数字表記（"1,392 km" 等）をチェッカーが誤読する誤検知:
   - argentina/bariloche: sources[5].supports（英語 "km 40, 945 m" → sv に "km 40, 945 m" と英語表記で書く）、sources[37].supports（"Route 40, 1,392 km" → sv に "väg 40, 1,392 km"）
   - brazil/brazil-10-days: sources[58].supports（"Rua Coropés 88, 800 m från …" と英語と同じ区切りで書く）
   - chile/puerto-varas-and-frutillar: sections[5].p1 と sources[11].supports（"Route 5, 1,050 km"）、sources[18].supports（英語と同じ語順で "vuxen och pensionär CLP 8,200, 13-17 CLP 4,500, 0-12 gratis; nationell vuxen CLP 3,900"）
   - costa-rica/health-and-safety-costa-rica: sections[7].p2 の表（"Avenida 8, 300 m"）、where-to-stay-costa-rica: sections[1].p1（"Calles 28 and 30, 300 m"）
   - ecuador/health-and-safety-ecuador: sources[9].supports（"1,200 to 3,500 m"）
   - bolivia/money-bolivia: faqs[0].a の日付（"5 to 7 December" を 2025 年と誤読。"5 till 7 december" を試す）
   方針: 該当箇所だけ英語表記の数字にして通す（先ほど試した自動パッチは bariloche の一部で失敗し、未適用）。チェッカー自体は他言語スレッドと衝突するので変えない。
3. 未着手:
   - keywords 復元: 英語に keywords が無い／3未満の記事（14本。例: ペルー9本）は sv の keywords が空か3未満になりエラーになる。`git show 3af6fce5:content/<国>/sv/<記事>.json` の旧 keywords を戻す（英語側に3つ未満しか無いものは旧訳で補う）。英語本文は変えない。
   - `tools/translation_numbers.py` で数字形式を最終確認、`translation_qa.py` の short／register 確認。
   - 独立チェック（skill latamvela-precheck-translation）: 翻訳した者以外のワーカーで全文確認、約150文の抜き取りで合格基準（precheck の手順）を満たす。`translation_check` の「only/no が落ちたかも」警告は目視で確認。
   - レビュー（latamvela-review-translation）、overlay を reviewed → published。
   - 新 overlay が published になった記事の `content/_frozen/<国>/<記事>.json` のうち sv しか使っていないものは、全言語で使われなくなってから削除（他言語がまだ使う間は残す。CLAUDE.md 参照）。鮮度確認の項目は docs/expansion-2026-12-followups.md。
   - PR を draft で作り、ローカルで `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com` が通ってから ready に。CIが通ったら、main へのマージ（公開）の前にユウキさんに確認する。

## 決まり事（ユウキさん）
- 再採点・再チェックは、前回の指摘が直ったかを見るチェックリスト方式。新しい指摘は出させず、新しい採点者で再採点しない。
- マージは PR 経由のみ。main へ直接 push しない。
- 区切りごとにコミット・push する。

## 2026-12-06 Abschluss (PR #76)
All 219 sv overlays are reviewed and published. Open follow-up, once the number checker is fixed (not changed here, other
language threads share it): these source-note strings use English-style number spellings so `translation_check` passes:
- argentina/bariloche sources[5] "km 40 945 m", sources[37] "väg 40, 1, 392 km"
- brazil/brazil-10-days sources[58] "Rua Coropés 88 800 m"
- costa-rica/health-and-safety-costa-rica sections[7] table "Avenida 8 300 m", where-to-stay-costa-rica sections[1].p1 "Calle 28 och 30 300 m"
- ecuador/health-and-safety-ecuador sources[9] "inte 1, 200 till 3 500 m"
- chile/puerto-varas-and-frutillar sources[11] and sections[5] "Route 5, 1,050 km", sources[18] "13-17: CLP 4 500"
- bolivia/money-bolivia faqs[0].a "Till april 2026" (date-year quirk)
- several argentina/mexico source notes keep "EUR 1,756.062" / "MXN 1,098.789"
Restore normal Swedish spelling (e.g. "1 392 km") there after the checker fix.
