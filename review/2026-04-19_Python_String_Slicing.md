# 14　単語を反転してから文字を取り除く

[一覧](../README.md) · [목록](../README.ko.md) · [Python](../examples/14_string_slicing.py) · [11 · スライス / 슬라이싱](2026-04-18_Python_List_Slicing.md)

**入力** `HumanDev`　**当時の解答** `HveDamu`　**実行結果** `veDamuH`

```python
words = [word[::-1] for word in text.split()]
joined = " ".join(words)
result = "".join(char for char in joined if char not in "ong")
```

| 操作 | 結果 |
| --- | --- |
| 空白で区切る | `["HumanDev"]` |
| 単語ごとに反転して連結する | `veDnamuH` |
| 小文字の `o`、`n`、`g` を除く | `veDamuH` |

**先頭の H も反転の対象です。** `[::-1]` は末尾の `v` から先頭の `H` まで進みます。`"ong"` は文字ごとに照合するので、ここでは `n` だけが消えます。

<details>
<summary>確認問題　入力が Hello World のとき、先頭に来る文字は？</summary>

`l` です。単語の順序を保ったまま `olleH dlroW` になり、小文字の `o` が 2 つとも消えて `lleH dlrW` が残ります。

</details>

## 한국어

**입력** `HumanDev`　**당시 답** `HveDamu`　**실행 결과** `veDamuH`

`split()`으로 단어를 나눈 뒤 각 단어에 `[::-1]`을 적용한다. `HumanDev`는 한 단어라서 맨 앞 `H`까지 뒤집혀 `veDnamuH`가 된다. `char not in "ong"`는 문자 하나씩 검사하므로 소문자 `n`만 빠진다.

**먼저 단어의 경계를 표시한다.** 단어 순서는 그대로이고, 각 단어 안에서 문자 순서가 바뀐다.

<details>
<summary>확인 문제　입력이 Hello World일 때 가장 먼저 출력되는 글자는?</summary>

소문자 `l`이다. `olleH dlroW`에서 소문자 `o` 두 개가 빠져 `lleH dlrW`가 된다.

</details>

```sh
python3 study.py 14
python3 examples/14_string_slicing.py "Hello World"
```

[参考・참고 · Python str.split](https://docs.python.org/3/library/stdtypes.html#str.split)
