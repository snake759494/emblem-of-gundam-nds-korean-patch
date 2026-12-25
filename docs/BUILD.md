# 직접 빌드하기

## 준비물
- 원본 ROM `Emblem of Gundam (Japan).nds` (README의 해시와 일치)
- Python 3.12 이상, `pip install pillow numpy ndspy` (검수용 `py-desmume`)
- 글꼴: `docs/FONT_CREDITS.md` 참고
- 번역 대본 `work/tr/` (저장소 미포함)

번역 대본이 없으면 저장소만으로 같은 ROM을 만들 수는 없습니다. 도구는 구조를 참고하는 용도입니다.

## 순서
1. `tools/` 의 스크립트를 작업 폴더에 복사하고, 원본 ROM을 `jp.nds` 로, `EZ_DAT.BIN`·`EZ_TBL.BIN` 을 `dat.bin`·`tbl.bin` 으로 둡니다.
2. `python arc.py` 로 묶음을 풀어 `res.pkl` 을 만들고, `python extract.py` 로 번역 단위를 뽑고 `python face.py` 로 얼굴 아이콘 대사창을 분류합니다.
3. `python mkimg.py` 로 그림 글자를 만들고 `python build.py` → `kr.nds`
4. xdelta: `xdelta3 -e -0 -S none -s "Emblem of Gundam (Japan).nds" kr.nds Emblem_of_Gundam_NDS_KO_v1.0.xdelta`

## 주요 도구
- `build.py` 전체 빌드, `text.py`·`wrap.py` 글자 배정과 줄바꿈, `bbq.py` 스크립트 형식, `arc.py` 묶음 파일
- `img9.py`·`imgbg.py`·`imgobj.py`·`imgstaff.py` 그림 글자
- `tour.py`·`tp.py` 전 스토리 순회 시험용 ROM과 자동 진행(검수용)
