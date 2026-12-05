# ラタムベラ英語 第3波 引き継ぎメモ（2026-12-05 19:40 JST 停止）

ユウキさんの停止指示（12/5 19:19 JST）と、週の利用上限（解除は 12/12 17:00 JST）で止まった。14言語の再翻訳はしない（ユウキさん 12/2）。

## ブランチ

- `claude/latamvela-wave3-179645885725264` @ 65a72599: 公開用。main 274d2db0（第2波公開）から切った。下の「完了」4カ国と、他7カ国の「修正済み」までの作業が入っている。未公開で、PR はまだない。
- `claude/latam-wave3-wip` @ 1f556829（上の子）: 停止時の途中作業。マージ禁止。再開時はここから続け、上のブランチへ fast-forward してよい。

## 対象と手順

第3波は 97本（各国の itinerary 2本 + transport / money / health-and-safety / best-time / festivals / food / solo-female-travel）。目標は `docs/expansion-2026-12.md`、残りの項目は `docs/expansion-2026-12-followups.md`。

各国とも次の順で進めた。
1. 書く（4班）
2. 事実確認（`tools/claims.py` の台帳、`docs/precheck/<c>/english-claims.json`）
3. ブラインド採点（編集者2人）
4. 書き手の修正
5. 再チェック（修正分の検証 + 第1・2波記事との整合）

## 国ごとの段階

| 国 | 段階 | 残り |
|---|---|---|
| チリ・ペルー・コロンビア・ブラジル | 5まで完了（台帳 0 problems） | なし |
| メキシコ・エクアドル | 5の途中。台帳は整合（0 problems）しているが、第1・2波記事への整合修正が途中の可能性あり | 再チェックの残り |
| ボリビア・アルゼンチン・コスタリカ・グアテマラ | 4まで完了。5は台帳の再抽出だけ（未判定: BO 132 / AR 214 / CR 163 / GT 199件） | 再チェック全体 |
| パナマ | 3まで完了（10日 8.0、7日 7.4、transport 8.0、money 7.5、health 8.2、best 8.3、fest 7.6、food 8.2、solo 7.4）。4は未着手 | 修正 → 再チェック |

## 再開の手順

1. **再チェック**: 6カ国（メキシコ、エクアドル、ボリビア、アルゼンチン、コスタリカ、グアテマラ）。指示書は `docs/wave3-state/c3/rc-<国>.md`（各国の整合リスト付き）。止まったエージェントは12/12以降に SendMessage で続きから動かせる。新しく立てる場合も同じ指示書を使う。
2. **パナマの修正**: 共通メモ `docs/wave3-state/ed/e3-panama-common.txt` と `e3-panama-A.txt` / `-B.txt` を使う。
   - 共通メモの中身: Casco Antiguo とフランスの勧告の共通文言、確定運賃（バン US$40.95、Old Bank US$9、private US$34）、日付付きニュースの削除、実用記事に宿名を出さない。
   - 修正の後、Chile 版の指示書から rc-panama.md を作り（整合リストは wave3-agents.txt の PANAMA 行）、再チェックする。
3. **仕上げ**:
   - 編集ログ `docs/editions/<c>.md` を更新する。
   - STATUS.md と followups（鮮度の項目）を更新する。
   - `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com` を実行し、ユニットテストも通す。
   - PR を1本作る（draft → ready → CI → squash merge → 公開確認）。
   - 国ごとに出すなら、完了した4カ国だけを main に載せる方法もある。`content/<c>`、`docs/precheck/<c>`、`site/calendar.json`、`site/stay-boxes.json` を checkout して載せる。

## 決めたこと（再チェックで守る）

- **運賃の読み方**:
  - KAYAK や航空会社の最安値カレンダーの運賃は、12/2 の読みで全記事をそろえる。
  - 事業者の料金表やメニューは 12/5 の読みを使う。
- **メキシコ**: フランスの Centro 勧告は共通文言（`ed/e3-mexico-common.txt`）を使う。Madero を「歩行者天国」と書かない。
- **エクアドル**: ガラパゴスの暖かい季節は12〜5月（CDF の旅行者ページ）。
- **ボリビア**:
  - 10日 / 9泊。中級は2人で BOB 21,380。
  - 10泊目の La Paz は追加扱い（2人で約 BOB 2,290）。
  - 造幣局の支払いは「QR, the only method the mint lists」。
- **グアテマラ**:
  - 7日プランの帰国便は夕方のみ。17:30ごろより早い便なら、6泊目は空港近くに泊まる。
  - マラリアはペテンのみ。
  - INGUAT の番号は 1500 / +502 2290-2800。
  - Santo Tomás は4泊（2027年12月19〜23日）。
- **site/ 側の変更**（コミット済み）:
  - calendar.json: Candelaria 2027/1/30〜2/9、Oruro 2/6〜7、Gran Poder 5/22、Parintins 6/25〜27。
  - stay-boxes.json: vallenato の行を削除。

## 鮮度チェックに回すもの

- SKY ペルーの運賃（2027年は USD 129〜、記事は 92 / 85）と KAYAK の運賃のずれ。
- Volaris の 12/2 の読みは12月前半の旅行が対象。
- エクアドルの非常事態は 12/10 に終わる（記事は日付付きで書いている）。
- コロンビア: Monserrate を朝に勧める best-time と、午後に訪ねる itinerary の食い違い（小さい）。

## 未決

- 旧翻訳を index したまま残すかの判断カードに、ユウキさんがまだ答えていない。
- 14言語は英語の noindex で代わりに出している。

作業用の全ファイル（エージェントの記録 wave3-agents.txt、指示書、採点所見）は `docs/wave3-state/` にある。
