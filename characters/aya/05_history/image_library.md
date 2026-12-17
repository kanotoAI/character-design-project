# あや画像ライブラリ台帳（試験運用 v0.1）

更新日：2026-11-14

## 目的・原則
- GitHubを画像原本と履歴の保存先とする。正式資料・試作・比較画像を混同しない。
- **GitHubに実在することを確認したものだけ**に repository_path を付ける。会話中の添付画像は、保存前に「未登録」とする。
- 画像生成時にGitHub上の画像を参照できるか、局所編集に使えるかは別途検証する。ファイルの存在だけでi2i参照成功とみなさない。
- ユーザーの明示的な採用判断なしに試作を正式資料へ昇格しない。
- 比較画像は実画像から非生成的に組み立て、同一縮尺の根拠がないときは注記する。比較シートの生成画像は実験結果として扱わない。

## 確認済みGitHub画像（2026-11-14 API一覧確認）
| ID | 種別 | 状態 | repository_path |
| --- | --- | --- | --- |
| AYA-REF-3VIEW-20261111 | キャラクターデザイン資料 | GitHub実在確認／従来の資料 | `characters/aya/04_documents/261111_あやのキャラクターデザイン資料.png` |
| AYA-REF-EXPR-20261111 | 表情バリエーション資料 | GitHub実在確認／承認状態は別途確認 | `characters/aya/04_documents/261111_あやの表情バリエーション資料_v1.0.png` |

※既存の `characters/aya/README.md` の「未配置」という記述は現在の `04_documents/` 実体と食い違う。ファイルの有無を今回確認したが、正本照合・承認状態まで一括更新したわけではない。

## 会話内の試作（GitHub未登録・原本未照合）
| ID | 役割 | 現状 | 備考 |
| --- | --- | --- | --- |
| AYA-TRIAL-05 | 顔試作 | 未登録 | 顔の柔らかさと色味を評価 |
| AYA-STYLE-A | 比較シート由来の参考候補 | 未登録 | 独立した原本と区別 |
| AYA-STYLE-A01 | 単独生成の候補 | 未登録 | ユーザー高評価 |
| AYA-ROUND-02 | **現在の顔バランス作業基準候補** | 画像本体はGitHub未登録／会話添付の原本候補を検査済み | JPEG 1254×1254、427KB前後、SHA-256 `b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924`。目・口の位置変更は不採用。桜ヘアピン縮小が次の局所編集課題 |
| AYA-PIN-M-TRIAL | 小ぶりな桜2輪の参考試作 | 未登録 | ユーザーはサイズ感を好評。ROUND-02の局所編集成立とはみなさない |

## 画像登録時に記録する項目
- ID、ファイル名、repository_path、Git blob SHA、元画像の由来、生成／編集／比較の区別
- ベース画像ID、変更対象と非変更対象、ユーザー評価、承認状態、作成日
- 可能なら画像サイズとSHA-256。比較画像は素材IDと配置条件も記録

## 次の検証手順
1. 添付されたROUND 02単独画像を原本候補として、GitHubの専用 `characters/aya/03_trials/` へ登録する。**この台帳の作成時点ではまだ画像自体は未登録**。
2. 登録したPNG/JPEGの Git blob SHA とダウンロード可能性を確認し、再取得した画像のバイト一致を検証する。
3. 同じ画像を局所編集の入力にできるか検証する。ヘアピン以外の画素が変化しないことを必要条件とする。
4. 成功した編集画像と非生成的な比較画像を保存し、ユーザー評価後に台帳更新する。

## 運用上の注意
- GitHubコネクタはテキストの作成更新に加えGit blob/tree/commit操作を提供するが、**画像のローカルバイト列をコネクタに渡す経路と、バイナリ再取得の動作は未検証**。実際に成功するまで画像の自動登録を「対応済み」と表示しない。
- 既存の正式資料を上書きせず、試作は新規ファイルとして保存する。

## 2026-11-14 実行結果：画像アップロード経路
- ユーザー添付のROUND 02候補をローカルで読み込み、JPEG 1254×1254、SHA-256 `b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924` と確認。
- GitHubコネクタは `create_blob` (base64文字列)、`create_tree`、`create_commit`、`update_ref` を提供。ただしこのセッションではローカルファイルのバイナリをコネクタ呼び出しの文字列へ安全に渡す経路がないため、**GitHubへの画像本体アップロードは未実施**。テキスト台帳の更新は成功。
- コンテナからGitHubへの直接接続はDNS解決不可で失敗。GitHub上に画像があると誤認しないこと。
- 次の選択肢：ユーザーが `characters/aya/03_trials/AYA-ROUND-02_source_candidate.jpg` に画像を手動アップロード後、コネクタで存在・Git blob SHAを検証する。またはファイル参照を直接受け付けるバイナリアップロード連携を導入する。

## 2026-11-14 登録経路の実地確認
- ROUND 02として再添付された JPEG をローカルで確認：1254×1254 px、436,348 bytes、SHA-256 `b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924`。
- 登録予定パス：`characters/aya/03_trials/AYA_ROUND_02_source_candidate.jpeg`（**未登録**）。
- GitHubコネクタには `create_blob(base64)` 等の書き込み機能があるが、この実行環境のローカル添付ファイルのバイト列をそのコネクタへ直接受け渡す手段を確認できず、画像のGitHubへの書き込みは未実施。
- 手動アップロード用に原本候補とREADMEをZIPにまとめた。GitHub上で画像を登録した後、実在・SHA・再取得を改めて検証する。
- 現時点で「画像の直接アップロード成功」「再取得成功」「局所編集成功」とは扱わない。

## 2026-11-14 バイナリ接続試験
- GitHub `create_blob(encoding=base64)` に1×1 PNGのテストデータを渡し、blob SHA `cffdebd7ecc353f58f7bdc82ab1b3bb6496e411f` を取得。**Gitオブジェクト作成のみ成功**。これはブランチ上のファイル登録ではない。
- `fetch_blob` で同SHAの読み出しを試したが、`UnicodeDecodeError`（PNGバイナリをUTF-8として解釈）で失敗。**GitHubコネクタ単独での画像再取得は未成立**。
- 会話添付のROUND 02（JPEG 1254×1254、約427KiB）は作業環境に存在するが、作業環境のファイルバイト列をGitHubコネクタに直接受け渡す機能は確認できず、**画像本体は未アップロード**。テキストの台帳だけがリポジトリに存在する。
- 次は画像バイト列を安全にGitHubへ転送できる別経路（GitHub API認証付きアップロード可能な環境や対応コネクタ）を検討し、実画像のコミットと再取得の両方を確認する。

## 2026-11-14 検証ブランチでの小画像登録・読み戻し成功
- メインブランチの同時更新競合を回避するため、検証専用ブランチ `test/aya-image-binary-pipeline-20261114` を作成。
- 32×32 pxのROUND 02由来JPEG検証用縮小画像を `characters/aya/03_trials/_pipeline_probe/aya_round02_32px_probe.jpg` にコミット。Git blob SHA `0322749d2d20357ffb8c26684e8df7797dae85ee`。
- GitHub `fetch_file` に `ref` と `encoding=base64` を指定すると、同一SHAでBase64内容を取得できた。`fetch_blob` はUTF-8デコードエラーとなるため、バイナリ読み出しには `fetch_file(...,encoding=base64)` を使用する。
- **検証画像は原本ではない。** 元画像1254×1254 pxのJPEG（SHA-256 `b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924`）はGitHub未登録。ローカル原本バイト列をコネクタへ自動転送する方法と、読み戻しデータを編集環境へ受け渡す方法は引き続き未確立。
- 検証ブランチはmainへ未マージ。正式資料への昇格・上書きなし。

## 2026-11-14 ROUND 02 原本GitHub登録・同一性確認
- ユーザーが `characters/aya/03_trials/AYA_ROUND_02_source_candidate.jpeg` に原本候補を手動アップロード。
- GitHub Contents API一覧で **436,348 bytes**、Git blob SHA **`e6bd1e827f098df923d59fc219517cb80a780d30`** と確認。
- 会話添付の原本候補（`AYA_ROUND_02_source_candidate.jpeg`）の **436,348 bytes**、SHA-256 **`b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924`**、Git blob SHA **`e6bd1e827f098df923d59fc219517cb80a780d30`** と一致。**GitHubに登録されたファイルは添付原本とバイト単位で同一と判定**。
- GitHub `fetch_file(..., encoding=base64)` による登録原本の読み戻しと、画像生成ツールへの受け渡しは**未検証**。正式資料への昇格ではなく作業基準候補の原本登録。

## 2026-11-14 ROUND 02 原本のGitHub読み戻し試験
- `fetch_file(repository_full_name=kanotoAI/character-design-project, path=characters/aya/03_trials/AYA_ROUND_02_source_candidate.jpeg, encoding=base64)` が**成功**。Git blob SHA `e6bd1e827f098df923d59fc219517cb80a780d30` を取得、Base64 JPEGデータ（改行含む591,497文字）を確認。
- この結果はGitHubコネクタから原本の**符号化データを読み出せる**ことの確認。Git blob SHAは登録時と一致。
- 一方、画像編集環境へのバイナリファイルとしての引き渡しは**未達成**。GitHubからコンテナへの直接HTTPSダウンロードはDNS解決エラー。コネクタの返すBase64をローカル画像ファイルへ受け渡す仕組みが必要。
- したがって「GitHub画像を指定して自動的に画像生成ツールの参照入力にする」経路は未検証。現時点では会話添付原本を使った画像編集は可能だが、それはGitHub経由の入力成功を意味しない。

## 2026-11-14 GitHub→編集環境ブリッジ検証（追加）
- ローカル原本をPythonで直接検査し、436,348 bytes、SHA-256 `b345525922e339443b35ec949a65f3dd1022d490983b7585d462ed861f281924`、Git blob SHA `e6bd1e827f098df923d59fc219517cb80a780d30` の3点一致を確認。
- `characters/aya/05_history/verify_round02_source.py` を追加。GitHub公開原本のダウンロード後に3点一致を検証し、**検証成功後だけ**ファイル保存する。`--source` 指定時はローカルファイルを照合できる。
- この実行環境から `raw.githubusercontent.com` への直接HTTPアクセスはDNS解決エラー。**GitHubからの直接ダウンロード実行は未成功**。ローカル原本を使った検証器の動作は成功。
- GitHubコネクタでのBase64読み戻しは別途成功済み。ただしそのデータを画像編集ツールの入力ファイルへ転送する橋渡しは未確立。GitHubから直接編集に使用できたとはまだ扱わない。


## 2026-11-18 — ROUND 02過去作業ログの復元（スクリーンショット・ユーザー説明）
本節は会話スクリーンショットとユーザーによる経緯の補足から復元した記録。過去の実行コード・マスク・出力原本・ツール入力ログは未回収のものがあり、当時の画素差分値や処理方式は今回独立検証していない。以前の「局所編集は未実施・未確認」という推測は、本節の復元結果で訂正する。

### 選定と承認の範囲
- STYLE A → A/01 → 丸み比較ROUND 01～03と進み、ユーザーがROUND 02の顔バランスを選択。目・口を下げたLOWER A～Cより元のROUND 02を好むと明示した。
- ROUND 02は顔造形の暫定作業基準候補。正式三面図・表情資料の差し替え、APPROVED_REFERENCE・MASTER昇格ではない。
- PIN Mのサイズ感は好評だったが、顔・髪まで変化した全体生成結果は局所編集の成功例ではない。
- 部分合成で配置4案を比較。Cを基に小さい花を離したC+20pxを選択し、その後大きい花を右12px・上12pxへ移動した配置をユーザーが了承。当該pxは当時の作業座標系の記録であり、スクリーンショットから再計測した値ではない。
- その後ヘアピンをいったん除去し、髪の補修を先に完成させる方針へ移行。装飾の正式仕様自体は廃止していない。

### 試行済みの方法と結果
| 方法 | 当時の報告・観察 | 判定 |
| --- | --- | --- |
| 元の花を切り出し、縮小・移動して合成 | 顔等を保持できたとの報告。花びらの欠け・旧花の跡・影が残存 | 完成不採用 |
| 非生成の自動補完・ぼかし（telea名の成果物あり） | 除去できても髪の線・陰影がぼける | 完成不採用 |
| 補修箇所への細い毛束線の追加 | 局所だけ線密度・方向・陰影が不自然 | v5不採用 |
| 無傷の髪を原本から複製・移植 | 細部は残るが流れ・方向と境界が合わない | 移植3案等は不採用 |
| 自動補完・毛束転写・移植の7案比較 | 花や影の残骸、継ぎ目が残存 | 完成候補なし |
| 花と影を含めた範囲拡張・局所修復 | 有望とされた候補にも耳上の髪と境界に違和感 | 未完成 |
| 生成した花・髪部分を切り出して原本へ合成 | 花の改善はあるが髪の補修跡、質感の不一致が残る | 正式採用なし |
| ヘアピンなしで全体を新規生成 | 髪は自然になる一方、ROUND 02の顔・線・塗りが大きく変化 | ユーザーが再現不足を指摘 |

### 成果物名の手掛かり（原本実在・保存先は未確認）
- AYA_ROUND_02_pin_small_local_trial.png
- AYA_PIN_C_gap_12_TRIAL.png / AYA_PIN_C_gap_20_TRIAL.png
- AYA_ROUND_02_C20_repair_TRIAL.png
- AYA_ROUND_02_NO_PINS_telea_TRIAL.png
- AYA_ROUND02_C20_polished_v1_detail.png / AYA_ROUND02_C20_refined_v4_detail.png
- AYA_ROUND02_NO_PINS_hair_local_repair_v5_detail.png
- AYA_ROUND02_NO_PINS_transplant_v1_TRIAL.png
- AYA_ROUND02_NO_PINS_wider_alpha_TRIAL.png
これらの名前がスクリーンショットにあることと、現在原画像を再取得できることは別。GitHubに保存済みとは扱わない。

### 復元資料への入口
- [顔バランス維持・ヘアピン見直しの経緯](https://chatgpt.com/library?file_id=libfile_c2fc290bb38c81919a9919c4dd5d98bf&account_id=personal)
- [局所縮小と補修跡の報告](https://chatgpt.com/library?file_id=libfile_e5f461c0ec5c8191afb84ad25c2a7c24&account_id=personal)
- [非生成補修から毛束移植への試行](https://chatgpt.com/library?file_id=libfile_9e89c4deb54881918006fb43522dc390&account_id=personal)
- [7案比較・不採用と範囲拡張の提案](https://chatgpt.com/library?file_id=libfile_2068589763cc8191be6aafeff10705cb&account_id=personal)
- [新規生成への切替と再現不足の指摘](https://chatgpt.com/library?file_id=libfile_0cf86c36ad1881919681779c69ac4aef&account_id=personal)

### 現在の障害と次の確認
- 局所編集の範囲外保持と修復箇所の自然さは別。問題は範囲外保持だけでなく、髪の流れ・線・陰影・継ぎ目の品質。
- ユーザーは生成画像のGitHubアップロード問題が未解決であり、保存できなかった途中画像が参照不能になったと説明。原本1枚の手動登録・Base64読出し成功を、生成→保存→再取得→編集入力の全経路成功へ読み替えない。
- 長いチャットの移行後に経緯を追えなくなったことはユーザー報告。絵柄変化の原因がチャット移行だけだったとは断定しない。実際の原画像入力・プロンプト等は未確認。
- 今後はA-006の順に原本・保存・再取得・入力・比較記録を確認する。同じ補完・移植・合成の再実行を「未試行の新方式」と呼ばない。新方式の選定時は過去との差と実行可否を示す。

## 2026-12-17 登録
| ID | 種別 | 状態 | repository_path |
|---|---|---|---|
| AYA-SHEET-V2-20261217 | 作画資料シート | 現時点の作画資料としてユーザー確定 | `characters/aya/04_documents/aya_character_design_sheet_v2.png` |
| AYA-3VIEW-FLAT-20261217 | 三面図フラット | 現行参照、透過縁色残り未修正 | `characters/aya/04_documents/aya_front_flat_trial02.png` ほか側面・背面 |
| AYA-BASIC-EXPR-20261217 | 基本表情 | 表情集作り直しの基準 | `characters/aya/04_documents/aya_basic_expression_normal.png` |
| AYA-HAIRPINS-FLAT-20261217 | ヘアピン単体 | 透過素材、装着最終承認は未 | `characters/aya/04_documents/aya_hairpins_flat_trial01.png` |
- 保存コミット 31719d63e6fba5a261b7459501e697d7d5f24e96。画像アップロードはMuse担当。
