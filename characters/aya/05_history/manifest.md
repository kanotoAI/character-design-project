# あや — 参照素材manifest

更新日：2026-11-13

## APPROVED_REFERENCE（ユーザーが2026-11-13に現時点の正式版として承認）
| 用途 | 正式パス | Git blob SHA | バイト数 | 参照範囲 |
|---|---|---|---:|---|
| キャラクターデザイン・三面図 | `characters/aya/04_documents/261111_あやのキャラクターデザイン資料.png` | `5fd04feb793adc6ffc5f00ac887c18e091c15577` | 2009831 | 顔・髪・配色・体型・三面図・アクセサリー |
| 表情バリエーション | `characters/aya/04_documents/261111_あやの表情バリエーション資料_v1.0.png` | `740bd9adfbf154fbdc97906534536059db32e190` | 1802519 | 表情9種、顔・髪・ヘアピンの同一人物性 |

- 上記はユーザーがプロジェクトソースからダウンロードしてGitHub `incoming/` にアップロードした2枚を正式版として指定したもの。GitHub blob SHAを変えずにコピーして登録。
- `incoming/` の原アップロードは移管確認用として残す。旧テスト6ポーズ画像はTRIALであり正式参照禁止。
- SHAは**Git blob SHA-1**。SHA-256の検証値ではない。画像の視覚的な独立照合はこの移管操作では未実施。
- この2枚は資料シートとしての承認済み参照。単体透過MASTER素材が存在することを意味しない。
- 頭身の確定数値は未設定。外見設定 `../01_settings/appearance.md` を参照。

## 2026-12-17 現行作画資料の登録
- `characters/aya/04_documents/aya_character_design_sheet_v2.png`：現時点の作画資料としてユーザー確定。三面図・基本表情・フラット描画の現行参照。既存正式参照の置換・MASTER登録は未実施。
- 構成素材（同フォルダ）：aya_front_flat_trial02.png／aya_side_flat_trial01.png／aya_back_flat_trial02.png／aya_basic_expression_normal.png／aya_hairpins_flat_trial01.png（透過素材）。
- 保存コミット：31719d63e6fba5a261b7459501e697d7d5f24e96（Museがアップロード担当）。
- 透過縁の色残りは未修正。原本のまま保存。
- Muse側承認済み表情9種（フラット／A仕上げ）は docs/connection-tests/final_20261215_*・finishingA_20261215_* に保存済み。2026-12-15承認、用途は当時の基準資料。今後の表情集は基本表情基準で作り直し、以前の表情画像は参照しない。履歴として保持。

## 2026-12-18 軽量版受け渡しの反映
- 現行6PNGは既存blobと同一のため再アップロードなし。
- 共通テンプレートv3を templates/character_body/v3/ へ保存（テキスト 0fb0e2d3、出力 ceb040c4）。
- 設定テキスト2点を 05_history/project_source_snapshots/2026-12-17/ へ保存。
- コーデ5枚と制作記録を 05_history/reference_archive_20261218/ へ参考履歴として保存（制服 1c54411f、細部未完 92435867）。
- 削除・承認取消・MASTER昇格は行っていない。
