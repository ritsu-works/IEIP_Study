# 정보처리기사 실기 오답 노트

[日本語](README.md) · **한국어** · [검증 결과](https://github.com/ritsu-works/IEIP_Study/actions/workflows/check.yml)

2026년 제1회 정보처리기사 실기에서 틀린 여섯 문제를 복습했습니다. **2026년 제2회 실기에 합격했습니다.**

당시에 적어 둔 답과 실행 결과를 비교하고, 어느 단계에서 차이가 생기는지 추적했습니다. 각 노트에는 코드나 데이터를 조금 바꾼 확인 문제도 넣었습니다.

## 한 문제 먼저 보기

[12번 얕은 복사](review/2026-04-18_Python_Shallow_Copy.md#한국어)에서 기록한 답은 `4`였습니다. 안쪽 리스트를 갱신하는 식을 한 줄 바꾸면 이 값이 나옵니다.

| `copy = original[:]` 뒤에 실행한 연산 | `original`의 각 행 길이 | 합계 |
| --- | --- | ---: |
| `copy[i] += copy[i - 1]` | `1, 2, 3, 4` | **10** |
| `copy[i] = copy[i] + copy[i - 1]` | `1, 1, 1, 1` | **4** |

첫 번째 연산은 두 변수가 공유하는 내부 리스트를 늘립니다. 두 번째 연산은 새 리스트를 만들어 `copy`의 해당 칸만 교체합니다.

## 문제별 복습

| 번호 | 오답 노트 | 확인할 점 | 실행 예제 |
| --- | --- | --- | --- |
| 08 | [함수 포인터와 16진수](review/2026-04-18_C_Pointer.md#한국어) | 가리키는 원소와 출력 형식 구분하기 | [C](examples/08_pointer.c) |
| 09 | [DISTINCT와 COUNT](review/2026-04-18_SQL_COUNT_DISTINCT.md#한국어) | 반환 행 수와 집계값 구분하기 | [SQL](examples/09_distinct.sql) |
| 11 | [음수 간격 슬라이싱](review/2026-04-18_Python_List_Slicing.md#한국어) | 뒤에서 읽을 때의 시작 인덱스 찾기 | [Python](examples/11_list_slicing.py) |
| 12 | [얕은 복사와 +=](review/2026-04-18_Python_Shallow_Copy.md#한국어) | 같은 리스트를 가리키는 참조 찾기 | [Python](examples/12_shallow_copy.py) |
| 13 | [JOIN 이후의 행 수](review/2026-04-18_SQL_JOIN_COUNT.md#한국어) | 같은 부서의 직원도 한 명씩 세기 | [SQL](examples/13_join.sql) |
| 14 | [단어 뒤집기와 문자 제거](review/2026-04-19_Python_String_Slicing.md#한국어) | 단어 순서와 단어 안의 문자 순서 구분하기 | [Python](examples/14_string_slicing.py) |

## 실행 방법

Python 3.10 이상과 표준 라이브러리의 `sqlite3`를 사용합니다. 8번을 실행하려면 C17을 지원하는 GCC 또는 Clang이 필요합니다. Python 패키지를 따로 설치할 필요는 없습니다.

저장소 최상위 폴더에서 실행합니다. Windows에서는 `python3` 대신 `py -3`을 쓰면 됩니다. 환경 변수 `CC`로 컴파일러 실행 파일을 지정할 수 있습니다.

```sh
python3 study.py --quiz 11 14
python3 study.py
python3 -m unittest discover -s tests -v
```

1. 11번과 14번 코드를 보고 예상 출력을 입력합니다. `--quiz` 뒤에 번호를 생략하면 여섯 문제를 모두 풀 수 있습니다.
2. 전체 예제를 실행해 기록된 값과 비교합니다. `python3 study.py 9`처럼 한 문제만 골라도 됩니다.
3. [테스트](tests/)로 변형 문제와 SQL의 경계 조건을 확인합니다. SQL [예제 데이터](examples/fixtures/)는 매번 메모리에서 새로 만듭니다.

## 기록의 범위

시험 후 남긴 메모를 학습용으로 재구성했습니다. 문제 번호와 당시 답은 개인 기록을 따릅니다. 일본어 자격 명칭은 [일본 IPA의 한국 시험 제도 안내](https://www.ipa.go.jp/shiken/asia/mutual-recognition/korea.html)를 참고했습니다.

문장 정리, 번역, 예제 코드와 테스트 작성에 생성형 AI를 활용했습니다. 실행 결과는 [GitHub Actions](.github/workflows/check.yml)에서 확인할 수 있습니다. 기록만으로 알 수 없는 당시의 오답 원인은 단정하지 않았습니다.
