# 엠블렘 오브 건담 (NDS) 비공식 한글패치

NDS 일본판 **エンブレム オブ ガンダム (Emblem of Gundam, YEGJ)** 비공식 한국어 패치입니다. 이 저장소에는 제작 도구와 기술 문서만 있고, 패치 파일(xdelta)은 [Releases](../../releases)에서 받을 수 있습니다. 게임 원본·일본어 원문·번역 대본은 포함하지 않습니다.

![타이틀](docs/images/01_title.png)

## 게임 소개

『엠블렘 오브 건담』은 반다이남코 게임스가 2008년 5월 1일에 발매한 닌텐도 DS용 드라마틱 시뮬레이션 게임입니다. 일년전쟁부터 그리프스 전역까지, 「기동전사 건담」·「제08MS소대」·「0080 주머니 속의 전쟁」·「0083 스타더스트 메모리」·「기동전사 Z건담」의 이야기를 다룹니다. 스테이지 사이에 「역사의 바통」을 누구에게 넘길지 골라 연방과 지온, 에우고와 티탄즈의 시점을 오가고, 전투에서는 팀 단위로 맞붙는 최대 100대 100의 대규모 전투가 벌어집니다.

## 적용 방법
1. 아래 해시와 일치하는 **원본 ROM** `Emblem of Gundam (Japan).nds` 를 준비합니다.
   - PowerShell: `Get-FileHash -Algorithm MD5 -LiteralPath '.\Emblem of Gundam (Japan).nds'`
2. xdeltaUI 같은 도구로 xdelta를 적용합니다. (Patch = xdelta, Source File = 원본 ROM, Output File = 새 파일명)
   - 명령줄:
     ```
     xdelta3 -d -s "Emblem of Gundam (Japan).nds" Emblem_of_Gundam_NDS_KO_v1.0.xdelta "Emblem of Gundam (Korean).nds"
     ```
3. 만들어진 ROM을 DeSmuME 등 NDS 에뮬레이터에서 실행합니다.

| 항목 | 값 |
| --- | --- |
| 원본 ROM 크기 | 67,108,864 바이트 |
| 원본 ROM MD5 | `990fd103c824efb5afa09d36c4e2ad54` |
| 원본 ROM SHA-1 | `c60906c2084281daf2c948b17443c25040f3d365` |
| xdelta 크기 | 5,022,769 바이트 |
| xdelta SHA-256 | `309430df372aee733b5de6cbe69e0cce038ea9f5d612e999b145d0de4ea9ed54` |
| 결과 ROM 크기 | 56,012,424 바이트 |
| 결과 ROM MD5 | `1cded86951803fc3fcea085668bb90b7` |
| 결과 ROM SHA-256 | `7deaee145011ad1a789d3360c5c5eb66a7491fb05de7bfaa9bbbbef821dd6908` |

## 주의
- 원본에서 만든 **상태저장(세이브 스테이트)** 은 불러오지 마세요. 글자가 깨집니다.
- 일본판에서 만든 게임 내 세이브는 호환을 확인하지 않았습니다. 새로 시작하는 것을 권합니다.
- xdelta는 압축하지 않은 형식이며, **원본 ROM**에 적용해야 합니다.

## 한글화 내용
- 이벤트·전투 대사, 내레이션, 튜토리얼, 승패 조건 등 11,500여 개 문장 전체 직접 번역 (외부 기계 번역 미사용)
- 캐릭터·유닛·스킬·무기·지명·부대 이름, 메뉴와 도움말, 시나리오 차트, 음악 제목
- 그림 글자: 스테이지 제목, 버튼, 전투 결과, 정보 화면, 작품 로고 등 (원본 위치와 크기에 맞춤)
- 스태프롤의 직무·회사 이름
- 타이틀 로고 아래 작은 한글 제목 (로고는 그대로)

## 그대로 둔 것
- 타이틀 로고, 원본부터 영어인 글자(MISSION CLEAR, No Data 등), 음성
- 스태프롤의 사람 이름 (정확한 독음을 알 수 없는 한자 이름)
- 0083 작은 로고 안의, 원본에서도 읽을 수 없는 크기의 글자

## 검증 범위
전투를 자동으로 끝내는 시험용 ROM으로 DeSmuME에서 처음부터 엔딩까지 여러 경로를 반복해 진행하며 화면을 확인했습니다. 두 번째와 세 번째 순회의 16개 경로는 모두 멈춤 없이 엔딩과 스태프롤에 도달했고, 에우고·티탄즈 엔딩과 우주군·지상군, 홍콩·동남아시아 갈림길을 모두 지났습니다. 이 경로들에서 나오지 않은 「삼파전」 스테이지는 따로 띄워 확인했습니다. 배포용 ROM에서는 세이브와 불러오기, 출격 준비와 강화 메뉴, 팀 이동, 전투, 부록, 클리어 데이터 불러오기를 직접 조작해 확인했습니다. 치트 없이 처음부터 끝까지 정상 플레이로 완주한 것은 아니며, 모든 화면을 사람이 하나하나 읽은 것도 아닙니다. NDS 실기와 melonDS에서는 확인하지 않았습니다. 문제를 발견하면 Issues에 알려 주세요.

## 스크린샷
| | | |
| --- | --- | --- |
| ![승패 조건](docs/images/02_condition.png)<br>승패 조건 | ![전투 튜토리얼](docs/images/03_tutorial.png)<br>전투 튜토리얼 | ![내레이션](docs/images/04_narration.png)<br>내레이션 |
| ![역사의 바통](docs/images/05_baton.png)<br>역사의 바통 | ![이벤트 대화](docs/images/06_event.png)<br>이벤트 대화 | ![전투 중 대화](docs/images/07_maptalk.png)<br>전투 중 대화 |
| ![출격 준비 메뉴](docs/images/08_menu.png)<br>출격 준비 메뉴 | ![팀 정보와 명령](docs/images/09_team.png)<br>팀 정보와 명령 | ![캐릭터 배속](docs/images/10_chara.png)<br>캐릭터 배속 |
| ![유닛 구입](docs/images/11_unit.png)<br>유닛 구입 | ![팀 이동](docs/images/12_move.png)<br>팀 이동 | ![전투 개시](docs/images/13_start.png)<br>전투 개시 |
| ![전투 연출](docs/images/14_battle.png)<br>전투 연출 | ![전투 결과](docs/images/15_result.png)<br>전투 결과 |  |

## 문서
- [CHANGELOG.md](CHANGELOG.md) — 변경 기록
- [docs/TECHNICAL.md](docs/TECHNICAL.md) — 파일 형식과 한글화 방법
- [docs/BUILD.md](docs/BUILD.md) — 직접 빌드하는 방법
- [docs/FONT_CREDITS.md](docs/FONT_CREDITS.md) — 글꼴
- [RIGHTS.md](RIGHTS.md) — 권리 및 외부 자료
