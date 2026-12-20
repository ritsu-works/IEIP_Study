# 09　SQL の DISTINCT と COUNT で何を数えるか

[一覧](../README.md) · [목록](../README.ko.md) · [SQL](../examples/09_distinct.sql) · [データ / 데이터](../examples/fixtures/09.sql)

**当時の解答** `3, 200, 100`　**正解** `200, 3, 1`

`student` は学生 1 人につき 1 行です。コンピュータ学科が 50 人、電算科が 100 人、電気科が 50 人で、計 200 人です。

```sql
SELECT dept FROM student;

SELECT DISTINCT dept FROM student;

SELECT COUNT(DISTINCT dept) FROM student WHERE dept = '電算科';
```

| 問い合わせ | 返る行数 | 各行の内容 |
| --- | ---: | --- |
| 1 | 200 | 学生ごとの学科名。電算科は 100 回現れる |
| 2 | 3 | 重複を除いた学科名が 1 種類ずつ |
| 3 | 1 | 電算科の学生 100 人に含まれる学科名の種類数 `1` |

**結果の行数と、その行に入る集計値を分けて読む。** 3 番目の式を `COUNT(*)` に替えると、返るのは同じ 1 行でも、中の値は `100` になります。

ここでの `COUNT(DISTINCT dept)` は `NULL` を除いて異なる値を数えます。条件に合う学生が 0 人でも、`GROUP BY` のないこの集計は値 `0` を 1 行返します。

<details>
<summary>確認問題　学科が NULL の学生を 2 人追加し、全員を対象にするとどうなるか。</summary>

`SELECT DISTINCT dept` は `NULL` を 1 行含む計 4 行を返します。`COUNT(DISTINCT dept)` の値は 3、`COUNT(dept)` は 200、`COUNT(*)` は 202 です。

</details>

リポジトリのルートで `python3 study.py 9` を実行すると、元のデータで確認できます。

## 한국어

**당시 답** `3, 200, 100`　**정답** `200, 3, 1`

`student`에는 학생 한 명당 한 행이 있다. 컴퓨터학과(`コンピュータ学科`) 50명, 전산과(`電算科`) 100명, 전기과(`電気科`) 50명으로 총 200명이다.

| 위 쿼리 | 반환 행 수 | 각 행의 내용 |
| --- | ---: | --- |
| 1 | 200 | 학생별 학과명. 전산과만 100번 나온다. |
| 2 | 3 | 중복을 제거한 학과명이 하나씩 나온다. |
| 3 | 1 | 전산과 학생 100명의 학과명이 몇 종류인지 센 값 `1`이 나온다. |

**반환된 행 수와 그 안에 든 집계값을 따로 읽는다.** 세 번째 쿼리에서 `COUNT(*)`를 쓰면 한 행에 `100`이 담긴다. `COUNT(DISTINCT dept)`는 `NULL`을 제외하고 서로 다른 학과명을 센다. 조건에 맞는 학생이 없어도 이 쿼리는 `GROUP BY` 없이 집계하므로 한 행에 `0`을 반환한다.

<details>
<summary>확인 문제　학과명이 NULL인 학생 두 명을 추가하고 전체 학생을 조회하면 어떻게 될까?</summary>

`SELECT DISTINCT dept`는 `NULL` 한 행을 포함해 4행을 반환한다. `COUNT(DISTINCT dept)`는 3, `COUNT(dept)`는 200, `COUNT(*)`는 202다.

</details>

저장소 루트에서 `python3 study.py 9`를 실행하면 원래 데이터로 확인할 수 있다.

[参考・참고 · SQLite aggregate functions](https://www.sqlite.org/lang_aggfunc.html)
