# 12　浅いコピーの後でリストに += を使うと何が変わるか

[一覧](../README.md) · [목록](../README.ko.md) · [Python](../examples/12_shallow_copy.py)

**当時の解答** `4`　**実行結果** `10`

```python
original = [[1], [2], [3], [4]]
copy = original[:]
for i in range(1, len(copy)):
    copy[i] += copy[i - 1]
print(sum(len(row) for row in original))
```

`original is copy` は `False` ですが、コピー直後の `original[1] is copy[1]` は `True` です。リストの `+=` は左辺のリスト自体を伸ばすので、`original` からも変化が見えます。

| 操作後 | 更新した内側のリスト | `original` の各要素の長さ | 合計 |
| --- | --- | --- | ---: |
| コピー直後 | — | `1, 1, 1, 1` | 4 |
| `i = 1` | `[2, 1]` | `1, 2, 1, 1` | 5 |
| `i = 2` | `[3, 2, 1]` | `1, 2, 3, 1` | 7 |
| `i = 3` | `[4, 3, 2, 1]` | `1, 2, 3, 4` | 10 |

**前の反復で伸びたリストが、次に追加される。** これが 1、2、3、4 と長さが増える理由です。

<details>
<summary>確認問題　ループの中を copy[i] = copy[i] + copy[i - 1] に替えると？</summary>

`+` は新しいリストを作り、`copy[i]` だけがそれを参照します。`original` の合計は当時の解答と同じ `4` になります。実行例の `in_place=False` で確認できます。

</details>

## 한국어

**당시 답** `4`　**실행 결과** `10`

`original[:]`은 바깥 리스트만 새로 만든다. 복사 직후 `original[1]`과 `copy[1]`은 같은 리스트를 가리킨다. 리스트에 `+=`를 쓰면 공유 중인 리스트 자체가 늘어난다.

처음에 `[2]`가 `[2, 1]`이 된다. 다음 반복에서는 **바로 앞에서 늘어난 리스트 전체**를 붙이므로 `[3, 2, 1]`이 된다. 마지막에는 `[4, 3, 2, 1]`까지 만들어져 길이의 합이 `1 + 2 + 3 + 4 = 10`이다.

<details>
<summary>확인 문제　반복문의 연산을 copy[i] = copy[i] + copy[i - 1]로 바꾸면?</summary>

`+`는 새 리스트를 만든다. `copy[i]`가 이 새 리스트를 가리키게 되므로 `original`의 합은 당시 답인 `4`가 된다. 실행 예제의 `in_place=False`로 비교할 수 있다.

</details>

```sh
python3 study.py 12
```

[参考・참고 · Python copy](https://docs.python.org/3/library/copy.html)
