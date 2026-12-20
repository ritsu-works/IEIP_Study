# 韓国の情報処理技師試験｜実技の復習ノート

**日本語** · [한국어](README.ko.md) · [検証結果](https://github.com/ritsu-works/IEIP_Study/actions/workflows/check.yml)

韓国の国家資格「情報処理技師（정보처리기사）」の実技試験に向けて、2026 年第 1 回で間違えた 6 問を振り返りました。**2026 年第 2 回の実技試験に合格しました。**

各ノートでは、当時の解答と実際の出力を比べ、どの操作で差が生じるかを追います。コードやデータを少し変えた確認問題も収録しています。

## まず 1 問

[12 番の浅いコピー](review/2026-04-18_Python_Shallow_Copy.md)で記録した解答は `4` でした。内側のリストを更新する式を 1 行変えると、この値を再現できます。

| `copy = original[:]` の後に行う操作 | `original` の各行の長さ | 合計 |
| --- | --- | ---: |
| `copy[i] += copy[i - 1]` | `1, 2, 3, 4` | **10** |
| `copy[i] = copy[i] + copy[i - 1]` | `1, 1, 1, 1` | **4** |

前者は共有しているリストを伸ばします。後者は新しいリストを作り、`copy` の要素だけを差し替えます。

## 6 問の索引

| 番号 | 復習ノート | 確認すること | 実行例 |
| --- | --- | --- | --- |
| 08 | [関数ポインタと 16 進数](review/2026-04-18_C_Pointer.md) | 参照先と表示形式を分けて追う | [C](examples/08_pointer.c) |
| 09 | [DISTINCT と COUNT](review/2026-04-18_SQL_COUNT_DISTINCT.md) | 結果の行数と集計値を区別する | [SQL](examples/09_distinct.sql) |
| 11 | [負のステップ](review/2026-04-18_Python_List_Slicing.md) | 末尾から読む場合の最初の添字を求める | [Python](examples/11_list_slicing.py) |
| 12 | [浅いコピーと +=](review/2026-04-18_Python_Shallow_Copy.md) | 同じリストを参照する箇所を探す | [Python](examples/12_shallow_copy.py) |
| 13 | [JOIN 後の行数](review/2026-04-18_SQL_JOIN_COUNT.md) | 同じ部署に属する社員を 1 人ずつ数える | [SQL](examples/13_join.sql) |
| 14 | [単語の反転と文字の除去](review/2026-04-19_Python_String_Slicing.md) | 単語の順序と文字の順序を区別する | [Python](examples/14_string_slicing.py) |

## 手元で試す

Python 3.10 以上と標準ライブラリの `sqlite3` を使います。8 番には C17 対応の GCC または Clang が必要です。追加の Python パッケージは不要です。

リポジトリのルートで次のコマンドを実行します。Windows では `python3` を `py -3` に読み替え、C コンパイラの実行ファイル名は環境変数 `CC` で指定できます。

```sh
python3 study.py --quiz 11 14
python3 study.py
python3 -m unittest discover -s tests -v
```

1. 11 番と 14 番のコードを読み、予想した出力を入力します。`--quiz` の後の番号を省略すると 6 問すべてに挑戦できます。
2. 全問を実行して、出力を記録済みの値と照合します。`python3 study.py 9` のように 1 問だけでも実行できます。
3. [テスト](tests/)で別の入力や SQL の境界条件を確かめます。SQL の[サンプルデータ](examples/fixtures/)は実行のたびにメモリ上に作成します。

## 記録の範囲

当時のメモをもとに学習用に再構成した例です。問題番号と解答は個人の記録に基づきます。日本語での資格名は [IPA の韓国試験制度の案内](https://www.ipa.go.jp/shiken/asia/mutual-recognition/korea.html)に合わせました。

文章の整理・翻訳・コードとテストの作成に生成 AI を利用しました。出力は [GitHub Actions](.github/workflows/check.yml) で再現し、記録から確かめられない誤答の理由は推測で補わないようにしています。
