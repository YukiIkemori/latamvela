# 引き継ぎメモ：ラタムベラ ノルウェー語(no)再翻訳（2026-12-05 16:30 UTC 時点）

## 目的
YukiIkemori/latamvela の main（全11カ国・219本の英語記事 `content/<国>/en/`）を、ノルウェー語(no)だけ翻訳し直す。
手順はスキル `latamvela-translate` → `latamvela-precheck-translation` → `latamvela-review-translation`。
英語本文は変えない（誤りは報告だけ）。他言語のファイルには触れない。ユウキさんの指示で一時停止中。

## ブランチと状態
- ブランチ: `claude/latamvela-translate-no`（main の 3af6fce5 = PR #74 から分岐）。PRはまだ無い。
- 翻訳済み（status `translated`、stamp済み）: argentina, bolivia, brazil, chile, colombia, costa-rica, ecuador, guatemala, mexico の9カ国全記事。
- パナマ: where-to-stay, panama-7-days, panama-10-days の3記事のみ済み（chunk 01-03）。
- ペルー: 未着手。
- 全体で133チャンク中、約125チャンクが済み。残りはパナマの8チャンク＋ペルーの11チャンク程度（パナマの残り記事＋ペルー全18記事）。
- 検査はまだ。`translation_check.py` の ERROR の多くは「他国・他チャンクの未翻訳」ではなく、チャンク間の inline link 不一致（下記）。

## 残り手順
1. 作業用ファイルは `.work/`（git-ignored）なので引き継げない。作り直す:
   ```
   python3 tools/translation_batch.py extract panama no     # 未翻訳/古い記事だけ抽出される
   python3 tools/translation_batch.py extract peru no
   python3 tools/translation_batch.py split <国> no <N>      # 1チャンク約42,000字で分割（panama 8、peru 11 目安）
   ```
2. チャンクごとにサブエージェント（Sonnet、medium、同時実行上限は環境で20）へ。指示は `.claude/skills/latamvela-translate/briefs/translator.md`
   に従い、`LATAMVELA_TRANSLATOR="Claude (Sonnet 5.5)"` で `apply` → `--stamp` → `translation_check.py` → `translation_qa.py short`。`previousTranslation` は無視（英語が書き直し済み）。
3. 全国が終わったら検査:
   - `python3 tools/translation_check.py <国> no` を11カ国で。ERRORを直す。`translation_numbers.py` も。
   - `translation_qa.py short/register`、抜き取りの独立チェック（スキル `latamvela-precheck-translation`、チェックリスト方式、新しい採点者で再採点しない）。
   - 英語の `keywords` が2個の記事（argentina-7/10-days, where-to-stay-argentina, best-time-argentina, el-calafate, solo-female-travel-argentina, food-colombia, festivals-and-events-costa-rica, food-costa-rica ほか）は「3個未満」のERRORが出る。英語は変えないので、ユウキさんに報告する（直すかは本人判断）。
4. チェッカーの癖で、`sources[].supports` の数字を英語式に残した箇所（例: `1,756.062`、`COP 150,000`、`MXN 1,098.789`、`GTQ 7.64909`）や、日付に年を足した箇所（2027など）がある。読みにくい例: health-and-safety-ecuador sources[9] の「ikke 1, 200 til 3 500 m på én dag」（正しくは「ikke fra 1 200 til 3 500 m」）、bariloche sources[5],[37] の数字、brazil-10-days sources[58] の「88,800 m」（要書き直し）。レビューで直す。
5. `content/_frozen/<国>/` の no 用の使われなくなったコピーを消す（CLAUDE.md参照。第3波97本の旧英語。他言語の overlay がまだ使っていれば残す）。
6. ビルドと検証: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`、`python3 -m unittest discover -s tools -p 'test_*.py'`。
7. PRはドラフトで作成→ローカル検証→Ready（CI 1回）。CIが通ったら、**main へのマージ（公開）の前にユウキさんに確認**。

## 決定事項（ユウキさん）
- ラタムベラ第3波の英語を、14言語ごとに翻訳し直す（12/5）。no は専用スレッド。
- 第3波の97本は旧翻訳が `content/_frozen/` から公開中。新しい overlay が published になると自動で切り替わる。第1・2波の122本は今は英語のnoindex。
- 再チェックは前回の指摘が直ったかを見るチェックリスト方式。新しい指摘は出させない。
- 区切りごとにコミット・push。コミットメッセージ末尾に Co-Authored-By と Claude-Session 行。
- 登録は no の register: du-form（ブークモール）。

## 更新 2026-12-06 06:15 UTC（コーディネーターの指示で一時停止）
- 翻訳は全219本完了（panama・peru も済み）。ブランチ `claude/project-thread-le2jka`（`claude/latamvela-translate-no` の続き）に push 済み。
- 忠実度チェック: 19グループ全て完了、修正適用済み。`translation_qa short` は bolivia の1件のみ（where-to-stay-bolivia の note、短いが原文も短い）。
- 用語の一括修正済み: Sugarloaf→Sukkertoppen、frambrudd→frembrudd、byddag→bydag、vicekonge→visekonge、førcolumbian→førkolumbian。
- ステータス: `--mark reviewed` / `--mark published` を全11カ国で実行。checker のERRORがある記事は昇格されず `translated` のまま（92本 published、127本 translated）。
  原因は主に偽陽性: 英語 keywords が2個（3個未満）、英語式の数字・日付（1,050 / 2028-03-02 / 8300 / 30300）、sources[].supports の「identical to English」。英語・チェッカーは変えない方針なので、ユウキさんの判断待ち（keywords を英語側で増やすか、チェッカーを緩めるか）。
- 残り: 上の判断後に残りを published へ、ビルド・validate・unittest、ドラフトPR作成→ready、マージ前にユウキさん確認。
- 再開はコーディネーターの連絡があるまで待つ。
