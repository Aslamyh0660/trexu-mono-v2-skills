# External skill bundle · unclejobs-ai/motion-video-skill

| | |
|---|---|
| Source | https://github.com/unclejobs-ai/motion-video-skill (branch `main`) |
| Licence | MIT |
| Copyright | Copyright (c) 2026 unclejobs-ai |
| Fetched | 2026-12-26 (shallow clone) |
| Pipeline step | Motion (plan → build → verify; reference analysis; QA) |
| Mode | vendored text, unmodified, under the licence above |

> **Precedence:** `STYLE_MONO_V2.md`, `TASTE.md`, `CHANNEL.md` and Hossein's rules always override anything below. Use this for technique, process, QA and code — never to change the look (strictly 2D paper/ink, ONE accent, no 3D/shaders/glow, Persian RTL, voice-first audio, real licensed music only, thumbnail §0.6).

## Contents

- `skills/motion-video-production` — https://github.com/unclejobs-ai/motion-video-skill/tree/main/skills/motion-video-production


---

## SKILL `skills/motion-video-production`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/SKILL.md

---
name: motion-video-production
description: Plan, build and verify 15–90 second motion graphics, promo and character videos. Take a reference video apart with OpenCV into measured targets, then produce through gated stages (story, character, keyframes, clips, voice and music, assembly) on a bundled engine, Remotion (carry oracle, one-word cut template) or HyperFrames, and judge the rendered mp4 against the targets. Voice via ElevenLabs or Fish Audio through the composio CLI, a procedural score, mix and verify. Use for video production, reference matching, keyframes, character consistency and motion graphics assembly. 모션 그래픽·홍보 영상·캐릭터 영상 제작과 레퍼런스 영상 분석에 사용한다.
---

### 모션 그래픽·영상 제작 스킬 (motion-video-production)

이 스킬은 모션 그래픽과 영상(예: 한 명의 캐릭터가 나오는 30~90초 영상)을 만드는 순서와 점검 기준을 제공합니다.
이 스킬을 따라가면 레퍼런스 분석(`ref/ANALYSIS.md`, `ref/targets.json`), STORY.md, 캐릭터 시트, 키프레임, 장면 영상, 음악·목소리, 최종 mp4를 얻어가십니다. 화면은 스킬에 들어 있는 엔진(Remotion 또는 HyperFrames)으로 만들고, 완성된 mp4를 숫자로 판정합니다.

편집·카메라·질감 용어(매치 컷, 휩 팬, 푸시 인, 얕은 심도 등)는 `references/glossary.md`에 한국어와 영어로 정리돼 있습니다.

모든 답변은 사용자의 언어(기본 한국어)로 합니다. 도구를 대신 로그인하거나 결제하지 않습니다. 로그인·결제·대용량 다운로드가 필요한 시점에서는 사용자에게 먼저 묻습니다.

#### 실행 환경과 경로

이 스킬은 Agent Skills 형식의 공통 지침입니다. Codex, Claude Code 및 다른 스킬 지원 런타임에서 같은 폴더를 사용합니다. 특정 모델의 API나 생성 도구 연결을 포함하지 않습니다. 목소리 자동화는 사용자가 연결한 composio CLI 계정이 있을 때만 씁니다.

- 런타임이 알려 준 이 `SKILL.md`의 실제 경로에서 부모 폴더를 `SKILL_ROOT`로 정합니다. `~/.claude/skills` 같은 특정 설치 경로를 가정하지 않습니다. 아래 `references/`, `templates/`, `harness/`, `scripts/`, `engines/`는 모두 이 폴더 기준입니다.
- 산출물 폴더의 절대 경로를 `PROJECT_ROOT`로 정합니다. 두 경로를 구분하고, 스크립트는 `python3 "$SKILL_ROOT/harness/gate.py" <단계> "$PROJECT_ROOT"`처럼 절대 경로로 실행합니다. 보조 스크립트는 산출물 폴더에서 `bash "$SKILL_ROOT/scripts/<파일>.sh" ...`로 실행합니다.
- Python 3, ffmpeg, ffprobe가 필요합니다. `.sh` 스크립트에는 Bash가 필요합니다(macOS/Linux 또는 Windows의 WSL). 엔진에는 Node.js 24 이상이 필요합니다. 레퍼런스 분석에는 `scripts/requirements-ref.txt`의 OpenCV를 가상환경에 설치합니다.
- 엔진(`engines/remotion`, `engines/hyperframes`)은 스킬 폴더 안에서 설치하지 않습니다. 스킬 폴더는 여러 런타임이 함께 쓰는 사본입니다. `cp -R "$SKILL_ROOT/engines/<엔진>" "$PROJECT_ROOT/engine"`으로 복사한 뒤 그 안에서 `npm ci`를 실행합니다.
- 시작할 때 실제로 제공된 파일 읽기·터미널·이미지 보기·생성 도구를 확인합니다. 생성 도구가 없으면 프롬프트와 저장 위치를 제공하고 사용자가 만든 파일을 받아 이어갑니다. 구독만으로 API 접근이나 자동 생성을 할 수 있다고 가정하지 않습니다.
- 이미지를 볼 수 없는 런타임은 사용자의 실제 눈 검수 결과를 요청합니다. 보지 않은 프레임의 검수 기록을 대신 만들지 않습니다. 검사 스크립트 실행이 불가능하면 명령을 전달하고 실제 종료 코드·보고서를 받은 뒤에만 결과를 판단합니다.
- `STORY.md`는 제공된 템플릿의 한국어 항목명과 표 구조를 유지하고, 내용은 사용자 언어로 채웁니다. 게이트가 이 항목명을 읽습니다. 한국어 외의 `character.txt`에는 색 이름과 함께 `#RRGGBB` 색상 코드를 적습니다(현재 색 검사에서 인식 가능).

#### 0. 시작하기 전에 정할 것

작업을 시작할 때 아래 6가지를 사용자에게 한 번에 묻고 `STORY.md` 맨 위에 기록합니다.

1. 공개 방식: 비공개 시안인가, 상업적으로 공개하는 최종본인가. (공개 방식이 비용 규칙을 정합니다. `references/cost-rules.md`)
2. 길이와 화면비: 15~90초(기본 30~90초), 16:9.
3. 사용 가능한 도구와 구독 상태: 이미지 생성, 영상 생성, 음악, 목소리 도구 중 어떤 것을 쓸 수 있는지.
4. 금지 사항: 영상에 넣지 않을 요소(예: 로고, 실존 인물, 읽히는 글자).
5. 레퍼런스 영상: "이런 느낌으로" 따라갈 영상이 있는가. 있으면 0단계를 먼저 합니다.
6. 엔진: Remotion 또는 HyperFrames. 정하기 어려우면 아래 "엔진 선택"의 기준으로 추천합니다.

#### 제작 6단계

각 단계는 산출물이 있고, 아래 Harness의 게이트가 종료 코드 0으로 끝나야 다음 단계로 넘어갑니다. 작업 전에 아래 Gotchas(함정 목록)를 먼저 읽습니다.

| 단계 | 하는 일 | 쓰는 도구(예시) | 산출물 |
|---|---|---|---|
| 0. 레퍼런스 분석 | 레퍼런스 영상을 OpenCV로 분해해 편집 리듬·움직임·블러·심도·그레인·질감을 숫자로 남기고, 계획이 그 숫자를 인용하게 함 | `scripts/ref-analyze.py` | `ref/ANALYSIS.md`, `ref/targets.json` |
| 1. 스토리·장면 기획 | 한 줄 줄거리, 장면 목록(시간·장소·행동·대사), 음악 싱크 지점 확정 | 현재 에이전트 | `STORY.md`, 장면 목록 |
| 2. 캐릭터 시트 | 정면·측면·표정·의상을 한 장에 고정한 기준 이미지 | 이미지 생성 도구 | 캐릭터 시트 PNG, 외형 고정문 |
| 3. 키프레임 | 장면마다 시작 화면 1장씩 생성 | 이미지 생성 도구 | 키프레임 PNG |
| 4. 영상 변환 | 키프레임을 시작 화면으로 고정하고 3~6초 클립 생성 | 영상 생성 도구 | 장면별 mp4 |
| 5. 음악·목소리 | 음악 1곡, 캐릭터 목소리 1개(ID 고정), 대사 음성 | 음악·음성 도구 | 음악 wav/mp3, 대사 wav |
| 6. 조립 | 박 격자(beat grid)에 맞춰 컷 배치, 자막·타이틀·엔드카드 모션 그래픽, 믹스, mux | 엔진(Remotion 또는 HyperFrames), ffmpeg | 최종 mp4 |

#### Gotchas (먼저 읽을 것)

자주 생기는 함정 8가지입니다. 전체 29가지(증상, 원인, 예방, 하네스 검사 ID)는 `references/gotchas.md`에 있습니다.

1. 클립은 시작 화면이 같아도 1~2초 뒤에 옷, 안경, 머리가 바뀝니다. 0초만 보고 통과시키지 말고 0, 1.0, 1.5, 2.0, 3.0초를 한 줄에 놓고 봅니다. (G01)
2. SSIM 같은 숫자로는 인물 변형을 잡을 수 없습니다. 정상 클립도 움직이면 값이 떨어집니다. 시작 화면 일치만 숫자로 막고 나머지는 눈으로 봅니다. (G02)
3. 외형 고정문은 파일에서 그대로 붙입니다. 손으로 다시 쓰면 달라집니다. 옷 색을 적습니다. (G03)
4. 컷 길이는 초가 아니라 박의 배수로 정하고, 시작 프레임은 누적 시간에서 한 번만 반올림합니다. (G11, G12)
5. 대사 길이를 먼저 재고 컷 길이를 정합니다. 대사가 컷보다 길면 입이 잘립니다. (G13)
6. 파이프(`| tail`)로 검사 출력을 자르면 종료 코드가 사라집니다. 판정은 하네스의 종료 코드와 보고서 파일로 합니다. (G21)
7. 프레임 수를 읽을 때 `ffprobe -of csv=p=0`을 쓰면 `30,`처럼 읽혀 정상 영상이 막힐 수 있습니다. `-of default=nw=1:nk=1`을 씁니다. (G27)
8. 렌더가 끝난 것은 통과의 근거가 아닙니다. 프레임 수를 세고, 컨택트 시트를 직접 봅니다. (G08, G28)

#### Harness (단계 게이트)

단계의 산출물은 `harness/gate.py`가 측정해서 종료 코드로 판정합니다. 게이트가 통과(종료 코드 0)하기 전에는 다음 단계로 넘어가지 않고, 완료라고 보고하지 않습니다.

```
python3 "$SKILL_ROOT/harness/gate.py" <단계> "$PROJECT_ROOT"
```

| 제작 단계 | 게이트 | 하는 검사 |
|---|---|---|
| 0. 레퍼런스 분석 | `ref` | 계획 전: ANALYSIS.md 빈칸, targets.json 형식. 렌더 후: 렌더 분석을 지표마다 목표값과 비교(목표, 값, 차이 %, 허용 범위) |
| 1. 스토리·장면 기획 | `story` | STORY.md 빈칸, BPM, 음악 싱크 지점 표(시간이 숫자인지), 장면 표 |
| 2. 캐릭터 시트 | `character` | character.txt(1개 문단 평문, 색 표현), 시트 이미지 |
| 3. 키프레임 | `keyframes` | 중복 파일, 클립과의 화면비 |
| 4. 영상 변환 | `clips` | 길이, 프레임 수, 시작 화면 일치, 프레임 스트립 생성, 눈 검수 기록과 클립별 판정 |
| 5. 음악·목소리 | `audio` | 음성 ID 1개, 대사 파일 |
| 6. 조립 전 | `edit` | 박 격자(컷 경계), 컷 연결, 반복 컷, 대사 길이, src 클립과 사용 구간 |
| 6. 조립 후 | `final` | 프레임 수, 해상도, fps, 오디오 길이, 라우드니스, true peak, 눈 검수 기록 |

- 프로젝트 폴더 규칙은 `harness/gate.py` 첫머리에 있습니다. (`STORY.md`, `character.txt`, `voices.json`, `edit.json`, `sheet/`, `key/`, `clip/`, `out/final.mp4`, `qa/`) 클립 이름, 키프레임 이름, `edit.json`의 `clip:<이름>@<시작초>`는 같은 이름을 씁니다.
- 게이트는 `qa/gate-<단계>.txt`에 보고서를 남깁니다. 보고할 때는 이 파일의 `BLOCK`, `WARN` 줄을 그대로 인용합니다.
- 눈으로 봐야 하는 검사는 기록 파일을 요구합니다. 에이전트가 프레임 스트립과 컨택트 시트를 실제로 보거나 사용자의 실제 검수 결과를 받은 뒤에만 아래 줄을 씁니다.
  - `qa/clips-review.md`: `REVIEWED: <이름> <YYYY-MM-DD>` 줄과, 클립마다 `<클립 이름>: ok|trim|redo|replace` 줄. `redo`, `replace`가 남아 있으면 통과하지 못합니다. 키프레임이 없는 클립은 `nokey: <클립 이름>` 줄로 허용합니다.
  - `qa/review.md`: `REVIEWED: <이름> <YYYY-MM-DD>` 줄과, 본 결과를 적은 줄. 최종본(`out/final.mp4`)보다 나중에 작성해야 합니다.
- 임계값은 환경 변수로 바꿉니다. (`GATE_REF_TOL_SCALE`, `GATE_SSIM_START`, `GATE_LUFS`, `GATE_LUFS_TOL`, `GATE_TP_MAX`)
- 게이트는 엔진을 가리지 않습니다. `ref`와 `final`은 완성된 mp4만 잽니다. `ref/` 폴더가 없으면 `ref` 게이트는 WARN 한 줄을 남기고 건너뜁니다.
- 게이트를 고치거나 새 검사를 더하면 `bash "$SKILL_ROOT/harness/selftest.sh"`가 종료 코드 0으로 끝나야 합니다. 막아야 할 사례를 합성 프로젝트로 실제로 막는지 확인하는 셀프테스트이고, 새 검사에는 막아야 할 사례를 함께 추가합니다.

#### 단계별 상세

##### 0단계. 레퍼런스 분석
- 사용자가 레퍼런스 영상을 주면 계획 전에 분해합니다. 레퍼런스 파일과 그 프레임은 저장소에 커밋하지 않고 숫자만 남깁니다.
- `python3 -I "$SKILL_ROOT/scripts/ref-analyze.py" <레퍼런스.mp4> -o "$PROJECT_ROOT/ref/analysis.json" --targets "$PROJECT_ROOT/ref/targets.json"` (OpenCV가 설치된 가상환경의 python3로 실행)
- `templates/ANALYSIS.md`를 `ref/ANALYSIS.md`로 복사해 숫자와 그 숫자가 이번 작품에 주는 뜻을 채웁니다. `gate.py ref`가 통과해야 1단계로 넘어갑니다.
- 1단계 이후의 계획(컷 길이, 홀드, 전환, 블러, 질감)은 ANALYSIS.md의 숫자를 인용합니다. 렌더한 뒤에는 같은 스크립트로 최종본을 분석해 `qa/render-analysis.json`에 쓰고 `gate.py ref`로 비교합니다.
- 지표의 뜻, 재는 방법, 다를 때 고칠 것, 실제 예시는 `references/reference-analysis.md`에 있습니다.

##### 1단계. 스토리·장면 기획
- `templates/STORY.md`를 복사해 채웁니다. 장면마다 시간대, 장소, 캐릭터 행동 1개, 감정 1개를 적습니다.
- 한 장면에는 행동을 1개만 넣습니다. 영상 생성 모델은 한 클립에 여러 행동이 있으면 손·소품이 변형됩니다.
- 시간대와 장소가 논리적으로 이어지는지 확인합니다. 아침 출근 장면 뒤에 일출 장면이 오면 시간이 거꾸로 갑니다.
- 음악 싱크 지점(드롭, 마지막 히트)은 기획 단계에서 초 단위로 정하고 이후 바꾸지 않습니다.

##### 2단계. 캐릭터 시트
- `templates/CHARACTER_SHEET.md`로 시트를 점검합니다. 시트·키프레임·클립 프롬프트 틀은 `templates/PROMPTS.md`에 있습니다.
- 시트가 확정되면 **외형 고정문**(머리, 안경, 의상, 색상을 한 문단으로 쓴 문장)을 `character.txt` 파일로 저장합니다. 이후 모든 프롬프트에 이 파일의 문장을 그대로 붙입니다.

##### 3단계. 키프레임
- 모든 키프레임 생성에 같은 캐릭터 시트를 참조 이미지로 넣고, 외형 고정문을 그대로 붙입니다.
- 생성한 이미지는 시트와 나란히 놓고 얼굴·머리·안경·의상을 대조한 뒤 통과한 것만 사용합니다.
- 이미지 생성 도구가 같은 이미지를 두 번 저장하는 경우가 있으므로(G09) 해시(md5)로 중복 파일을 거릅니다.

##### 4단계. 영상 변환
- 키프레임을 영상의 **시작 화면**으로 고정하고, 캐릭터 시트를 참조 이미지로 함께 넣습니다.
- 클립 길이는 3~6초로 짧게 잡습니다. 길수록 뒤쪽에서 얼굴이 녹거나 소품이 사라집니다.
- 생성한 클립은 `bash "$SKILL_ROOT/scripts/clipsheet.sh" <클립.mp4>`로 프레임 시트(클립의 모든 프레임, 기본 `qa/sheets/`)를 만들어 눈으로 확인하고, 결함이 있는 구간은 잘라 내고 쓸 수 있는 구간만 사용합니다. (`templates/SCENE_AUDIT.md`에 기록)
- 초록 배경으로 생성한 클립에서 캐릭터만 떼어 합성하는 경우 `scripts/key-plate.sh`를 사용합니다.

##### 5단계. 음악·목소리
- 음악 BPM을 먼저 확정하고 `references/beat-grid.md`의 계산으로 컷 길이를 박 단위로 맞춥니다.
- 목소리는 도구에서 음성 1개를 골라 그 ID만 모든 대사에 씁니다. 대사를 합성한 뒤 받아쓰기(whisper)로 대본과 일치하는지 확인합니다.
- 유명인·정치인·저작물 캐릭터의 목소리 복제 모델은 사용하지 않습니다.

##### 엔진 선택
화면을 만드는 엔진은 둘 중 하나를 고릅니다. 두 엔진 모두 스킬에 들어 있고, 버전이 고정돼 있습니다. 자세한 비교와 명령은 `references/engines.md`에 있습니다.
- **Remotion** (`engines/remotion/`): React로 프레임마다 값을 계산합니다. 경계마다 무언가가 살아남는지(carry)를 렌더 전에 숫자로 재는 검사, 단어 하나를 한 자리에 두고 장면이 넘겨받는 wordcut 템플릿이 여기에만 있습니다. 직원 4명 이상 영리 조직은 Remotion Company License가 필요합니다.
- **HyperFrames** (`engines/hyperframes/`): 평범한 HTML/CSS 페이지를 GSAP으로 움직여 mp4로 렌더합니다. 재료가 웹페이지·문서일 때, HTML을 아는 사람이 바로 고쳐야 할 때 좋습니다. Apache-2.0입니다. 선언한 track이 없어서 carry 점수는 내지 못하고, 움직임은 `gate.py ref`가 mp4에서 잽니다.
- 정하기 어려우면 Remotion으로 시작하고, 라이선스 조건이 맞지 않으면 HyperFrames를 씁니다.

##### 6단계. 조립
- 엔진 폴더를 작업 폴더로 복사하고 `npm ci`로 설치합니다(스킬 폴더 안에서 설치하지 않음).
- **carry가 기본 경계입니다.** carry는 이 스킬의 용어로, 경계를 넘어 살아남는 요소입니다. 비트 경계마다 화면에 있던 요소가 살아남아 다음 비트로 움직이거나 커집니다. 아무것도 남지 않는 장면 교체(하드 컷, 디졸브, 와이프)는 몰아치기(몽타주) 안이나 엔드카드로 갈 때만 씁니다. 어휘는 `references/art-direction.md`에 있습니다.
- Remotion: 모션은 `motions/`의 순수 함수로, 작품별 기하는 순수 `scene(t)`로 씁니다. 화면과 `track.ts`가 같은 `scene(t)`를 읽습니다. 렌더 전에 `node pipeline/probe.mjs productions/<id>`로 carry를 재고(0.5 미만 FAIL), 스틸(`node pipeline/render.mjs <id> --stills 0.5 1.5 3.0`)을 직접 본 뒤 영상을 렌더합니다(`renders/<id>/`). `productions/carry-demo/`가 모든 파일의 예시입니다.
- 비트 시트는 `templates/BEATSHEET.md`로 `timing.ts`와 함께 씁니다. 모든 경계에 살아남는 요소를 적습니다.
- 단어 하나를 여러 장면이 넘겨받는 영상(매치 컷, graphic match cut)은 `productions/wordcut/`의 `data.ts`만 바꿔서 만듭니다. 레퍼런스가 있으면 `node productions/wordcut/plan.mjs "$PROJECT_ROOT/ref/analysis.json" <초>`로 타이밍을 뽑고, `node productions/wordcut/drift.mjs`가 단어가 한 자리에 있는지 픽셀로 잽니다(0.5px 초과면 종료 코드 1). 첫 프레임은 페이지가 아니라 미드숏(medium shot)입니다. 단어가 가운데, 단어 줄만 선명한 초점 띠(얕은 심도, shallow depth of field), 0프레임부터 렌즈 질감(RGB 분리, 그레인, 비네트), 페이지 크롬 없음, 하이라이트만 색. `node productions/wordcut/frame0.mjs --check`가 확인합니다. 첫 프레임만이 아닙니다. 모든 장면에서 단어 하나만 선명하고, 위아래 줄은 단어 줄에서 멀수록 더 흐려집니다. 장면마다 각도(책상 위 종이, 손에 든 휴대폰, 정면), 확대(가까이, 더 가까이, 아주 가까이), 심도, 바닥, 빛과 그레인을 바꾸고, 이웃한 두 장면이 같은 각도+확대+심도 조합을 쓰지 않습니다(`timing.ts`의 `shots`). `node productions/wordcut/focus.mjs --check`가 장면마다 착지 프레임의 초점 비율을 재고 2 미만이면 종료 코드 1을 냅니다.
- 목소리는 대사를 먼저 생성하고 길이를 잰 뒤 타이밍을 정합니다(`pipeline/vo.mjs`, `pipeline/vo-assemble.mjs`, composio CLI. `references/providers.md`). 크레딧이 드므로 생성 전에 사용자에게 알립니다.
- 음악은 `node pipeline/score.mjs productions/<id>`의 기본 스코어로 시작하거나, `templates/MUSIC_BRIEF.md`로 워커에게 맡깁니다.
- 믹스와 mux는 `bash "$SKILL_ROOT/scripts/mix-mux.sh" <picture.mp4> <fps> <초> <music.wav> <vo.wav|-> <out.mp4>`로 합니다. 프레임 수가 맞을 때만 mux하고, 대사가 나올 때 음악을 낮춥니다.
- 최종 확인은 `bash "$SKILL_ROOT/scripts/verify.sh" <mp4> --project "$PROJECT_ROOT"`로 합니다. Remotion은 `PRODUCTION=productions/<id>`를 더하면 carry도 함께 검사합니다. 테스트 → 계획 → 기존 미디어 게이트 → 이음새 그림 → LOOK 순서의 표와 영상 옆 `qa/VERIFY.md`가 생깁니다. 새 검사는 observe로 시작하며 WARN·SKIP은 통과 근거가 아닙니다. LOOK 이미지를 실제로 보고 검수 기록을 남긴 뒤 `gate.py final`을 실행합니다. 레퍼런스가 있으면 `gate.py ref`도 비교합니다. 계획 형식과 모드·한계는 `references/verification.md`에 있습니다.

##### 타임라인 편집기 (조립 뒤 사람이 직접 고칠 때)
- 만든 영상을 사용자가 타임라인으로 보고 고치게 하려면 `node "$SKILL_ROOT/timeline/serve.mjs" "$PROJECT_ROOT"`를 실행합니다. 브라우저에 영상·텍스트·목소리·음악 네 트랙이 뜹니다. Node 표준 라이브러리와 ffmpeg만 씁니다(설치 없음).
- 기준 파일은 `edit.json` 하나입니다. 게이트가 읽는 `cuts`에 선택 트랙 `text`(자막)와 `audio`(목소리·음악: `file`, `t`, `in`, `d`, `gain` dB, `fadeIn`, `fadeOut`, 음악의 `duck`)를 더합니다. 형식은 `timeline/README.md`에 있습니다. 목소리 항목의 `id`는 `voices.json`의 대사 id와 같게 씁니다.
- 에이전트도 같은 코어로 고칩니다: `node "$SKILL_ROOT/timeline/apply.mjs" "$PROJECT_ROOT" ops.json`(인자 없이 실행하면 타임라인과 문제 목록 출력). 열린 편집기는 2초 안에 바뀐 내용을 받습니다. 사용자가 편집기에서 고친 뒤에는 `apply.mjs`로 다시 읽고 이어갑니다.
- 결과물은 `node "$SKILL_ROOT/timeline/build.mjs" "$PROJECT_ROOT"`(편집기의 Build 버튼과 같음)로 `out/final.mp4`를 만듭니다. 컷은 소스에서 프레임 단위로 자르고, 오디오는 항목마다 위치·게인·페이드를 적용해 섞고(음악은 목소리 아래로 낮춤), 텍스트는 화면에 새기고(libass 필요. macOS는 `brew install ffmpeg-full`, 빌드가 자동으로 찾음) `out/captions.srt`도 씁니다. libass가 없거나 `--no-burn`이면 자막 트랙으로만 넣습니다. 그다음 `gate.py edit`, `gate.py final`을 돌립니다.
- 첫 저장 때 원래 `edit.json`을 `qa/timeline/`에 복사해 둡니다.

##### 브랜드 소개 영상과 홈페이지 (레시피)
"우리 가게 소개 영상을 홈페이지에 넣고 싶다"는 요청은 이 순서로 만듭니다. 새 엔진 없이 wordcut 템플릿과 `templates/homepage-intro.html`을 씁니다. 자세한 순서와 예시는 `references/brand-intro.md`에 있습니다.
1. 레퍼런스를 읽고(있으면 0단계) 장면 목록을 4줄 이하로 씁니다. 한 줄 = 프레임 범위, 화면, 빌려 오는 레퍼런스.
2. 이미지 프롬프트와 마무리를 정하는 키워드 3~6개를 고릅니다. 하나는 wordcut의 단어가 됩니다.
3. 마무리 이미지를 생성합니다. 화면비는 영상과 같게, 단어 자리는 비워 둡니다.
4. wordcut으로 컷을 만듭니다. `data.ts`의 `closing`에 마무리 이미지를 넣으면 마지막 비트가 그 이미지에서 멈춥니다.
5. 홈페이지 한 장: 히어로는 t=0 프레임이 영상의 마무리 이미지인 Three.js 장면입니다. 9:16 영상은 휴대폰에서만 짧은 카드로 보여 주고 데스크톱에서는 숨깁니다. 유튜브 오프닝에서 영상 끝을 사이트 첫 프레임으로 잇는 매치 컷은 페이지가 아니라 영상 편집에서 만듭니다. 출발점은 `templates/homepage-intro.html`이고, reduced motion이나 WebGL이 없으면 포스터(마지막 프레임)와 일반 페이지만 보여 줍니다. 간격, 섹션 배치, 외부 라이브러리 규칙도 `references/brand-intro.md`에 있습니다.

#### 캐릭터 일관성 7가지

캐릭터 시트, 외형 고정문, 키프레임 시작 화면, 목소리 고정(같은 음성 ID), 대사와 입 모양 타이밍, 음악 박자, 품질 검수가 모두 맞물려야 장면이 바뀌어도 얼굴과 목소리가 같습니다. 항목별 문제와 맞추는 방법은 `references/consistency-7.md`에 있습니다.

#### 비용 분기 규칙

무료 플랜으로 시안을 만들고, 상업 공개용 최종본의 음악·목소리만 유료 플랜에서 다시 생성합니다. 유료 대량 생성 전에는 예상 크레딧을 알리고 승인을 받습니다. 전체 규칙은 `references/cost-rules.md`, 현재 약관은 `references/licensing.md`에 있습니다.

#### 검수 원칙

- 눈으로 보지 않은 것을 통과로 보고하지 않습니다. "렌더가 끝났다"는 통과의 근거가 아닙니다.
- 측정할 수 있는 것은 측정합니다: 프레임 수, 길이, 라우드니스(LUFS), true peak, 받아쓰기 일치 여부. 하네스가 있는 단계는 하네스의 종료 코드로 판정합니다.
- 직접 들어 보지 않은 오디오를 들었다고 보고하지 않습니다. 받아쓰기와 라우드니스로 확인했다고 보고합니다.
- 결과 보고에는 측정 수치, 고친 것, 남은 결함, 산출물 위치와 검사하지 못한 것(WARN·SKIP·눈 검수 여부)을 포함합니다. 같은 검사에서 세 번 고쳐도 실패하면 시도한 것과 남은 실패를 사용자에게 보고합니다.

하네스 검사가 없는 실수는 `references/pitfalls.md`, 도구별 사용법은 `references/providers.md`를 참고합니다.

#### 스크립트 (모두 `scripts/` 아래, 프로젝트 폴더에서 실행)

| 파일 | 용도 |
|---|---|
| `ref-analyze.py` | 레퍼런스(또는 렌더) 영상을 OpenCV로 분해해 JSON 하나로 (`requirements-ref.txt`) |
| `dupcheck.py` | 같은 키프레임을 쓰는 반복 컷 검출 |
| `clipsheet.sh` | 프레임 시트(클립의 모든 프레임을 6x5 칸으로 배치) |
| `key-plate.sh` | 초록 배경 -> 투명 PNG |
| `mix-mux.sh` | 음악·대사 믹스와 프레임 수 게이트 mux |
| `verify.sh` | 기존 미디어 게이트·carry·오버레이 검사를 한 표로, 컨택트 시트·마지막 프레임과 VERIFY.md |
| `beat-grid.py` | BPM 기준 박 길이·스냅 계산 |
| `../harness/gate.py` | 단계별 통과 여부를 종료 코드로 판정 |
| `../timeline/serve.mjs`, `apply.mjs`, `build.mjs` | 타임라인 편집기, 에이전트용 편집 CLI, edit.json → mp4 빌드 |

엔진 폴더의 스크립트(`pipeline/render.mjs`, `probe.mjs`, `score.mjs`, `vo.mjs`, `vo-assemble.mjs`, `productions/wordcut/*.mjs`)는 `references/engines.md`에 정리돼 있습니다.

### reference `skills/motion-video-production/references/art-direction.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/art-direction.md

### 아트 디렉션: carry, 모션 어휘, 스타일

영상 하나에는 스타일 하나를 정하고 끝까지 지킵니다. 색, 글꼴, 이징은 제품의 디자인 토큰에서 가져옵니다.
모션은 `(t, params) → 스타일` 순수 함수로 씁니다. 엔진 폴더의 `motions/`(`iris`, `_lib/ease.ts`)가 예시입니다. 아래 동작 중 모듈이 없는 것은 먼저 그 작품의 `scene.ts`에 순수 함수로 쓰고, 두 번째 작품에서 또 필요하면 골든 값 테스트와 함께 `motions/<모듈>/`로 올립니다.

#### Carry: 기본 경계

영상은 한 테이크처럼 흘러갑니다. 비트 경계마다 이미 화면에 있던 무언가가 살아남아 다음 비트로 눈에 띄게 움직이거나 커집니다. carry 검사(`pipeline/carry.ts`)는 살아남은 요소가 화면 대각선의 2% 이상 움직이거나 10% 이상 커지면 **carried**, 화면의 3% 이상 크기로 그대로 있으면 **anchored**(절반 점수), 아무것도 안 남으면 **bare**로 셉니다. 점수 = (carried + anchored/2) ÷ 경계 수, 0.5 미만 FAIL, 0.7 미만 WARN.

잘 되는 carry
- **정체성으로**: 한 요소가 다음 비트의 주인공이 됩니다. 누른 버튼이 결과가 되고, 단어가 위로 올라가며 작아져 다음 줄의 라벨이 됩니다(`productions/carry-demo`).
- **크기로**: 카메라가 카드 안으로 밀고 들어가 카드가 곧 장면이 됩니다. 아이리스는 빈 페이지 위가 아니라 살아남은 요소에서 열립니다.
- **원인으로**: 손이 다음 선택지를 끌어오고, 포물선으로 다음 칸에 뛰어듭니다.
- **로고로 접기**: 끝에서 등장 요소들이 로고로 모입니다.
- **한 자리에 고정**: 단어 하나가 같은 픽셀에 머물고 그 밑의 장면만 바뀝니다(`productions/wordcut`, 측정 드리프트 0.11px 이하).
- 커서·손은 가장 싼 운반체입니다. 자신이 일으킨 경계를 넘는 동안 화면에 남겨 둡니다.

carry가 아닌 것(bare로 셈): 각 페이지가 움직여도 페이지 다음 페이지, 숨김·표시 전환, `@remotion/transitions`의 장면 교체, 결과를 미리 보여 주고 원래 화면으로 돌아오기. bare는 몰아치기(1.5초 안에 큰 변화 3번 이상) 안이나 엔드카드로 갈 때만 씁니다.

#### 리듬

컷 길이는 4배 이상 차이 나게 하고 같은 길이를 반복하지 않습니다. 완전히 멈춘 구간(프레임의 25% 이상, 1초 이상 한 번)이 있어야 움직임이 착지합니다. 같은 방식으로 끝나는 컷을 두 번 연달아 두지 않습니다. 레퍼런스가 있으면 숫자는 `ref/targets.json`이 정합니다(`references/reference-analysis.md`).

#### 깔끔한 제품 스타일 (기본)

- 평평한 브랜드 팔레트, 행동 색 하나는 "지금 해 보세요" 순간에만. 크기 단계가 분명한 큰 글자, 숫자는 브랜드 고정폭 글꼴.
- 움직임: 살짝 블러가 낀 상승, 도착에만 오버슈트, 실제 숫자의 카운트업, 인용 근거 위의 형광펜, 결과 막대 상승.
- 카메라: 비트 안에서 느리게 밀기, 공개 직전 블러 줌. 영상 전체에 카메라 하나.

#### 애니메이션 PV 스타일 ("애니처럼")

컷은 적고 길게, 컷 안에서 일이 더 많이 일어납니다. 예비 동작 → 동작 → 여운 → 정지.
- 큰 순간 뒤의 **집중선**은 2프레임마다 다시 그립니다.
- **임팩트 프레임**: 큰 타격마다 2프레임 반전.
- **슬램**: 글자·로고가 넘쳤다가 눌렸다가 자리 잡고, 안쪽 레이어만 흔듭니다.
- **정지**: 극적인 대사 뒤 모든 움직임을 멈추고 채도를 빼고(`saturate(0) brightness(.6)`) 음악도 끊습니다.
- **더치 앵글**(−2~−4°), 캐릭터 대사는 **말풍선**.
- **패럴랙스**: 같은 물체를 크기·속도·블러가 다른 3겹으로.
- **동작에서 컷**: 충돌 프레임에서 정확히 컷(bare이므로 몰아치기 안에서만).

#### bare 경계 (몰아치기와 엔드카드에만)

중간 지점을 비트에 맞춥니다. 어느 엔진에서나 `t`로 계산하는 스타일입니다.

| 경계 | 방법 |
|---|---|
| 아이리스 | 다음 레이어 `clip-path: circle(0% at x y) → circle(75~150% at x y)`, 0.4초 (`motions/iris`) |
| 커튼 | 다음 레이어 `clip-path: inset(0 0 100% 0) → inset(0)` |
| 차오름 | 다음 레이어 `clip-path: inset(100% 0 0 0) → inset(0)` |
| 밀기 | 이전 레이어가 화면 폭만큼 나가고 새 레이어가 들어옴 |
| 스미어 | 어두운 판이 `skewX(-25deg)`로 화면을 쓸고 지나감 |

이 위에 두 레이어를 넘어 움직이는 요소가 하나 있으면 carry가 됩니다(carry-demo가 아이리스로 그렇게 합니다).

#### 자막

읽히는 문구 = 말하는 대사(또는 그 압축), 한 언어. 제목 줄 영역에는 배경 질감(실제 제목, URL)을 두지 않습니다. 흰 카드 위 흰 글자는 사라집니다.

### reference `skills/motion-video-production/references/beat-grid.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/beat-grid.md

### 박 격자: 음악 BPM에 맞춰 컷 길이 정하기

#### 계산

- 1박 길이(초) = 60 / BPM
- 144 BPM이면 1박 = 0.4167초, 4박(1마디) = 1.6667초
- 컷 길이는 박 수 x 1박 길이로 정합니다. 예: 144 BPM에서 4박 컷 = 1.667초, 6박 컷 = 2.5초

`scripts/beat-grid.py`가 계산을 대신합니다.

```
python3 scripts/beat-grid.py grid 144 90          # 1박·1마디 길이
python3 scripts/beat-grid.py snap 144 1.7 26.0    # 초 값을 가까운 박 위치로 맞춤
```

#### 조립 규칙

1. 컷의 시작 시간은 박 위치(정수 박)에 놓습니다.
2. 음악의 큰 변화(드롭)와 마지막 히트 시간은 기획 단계에서 정하고, 그 지점에 컷 전환을 둡니다.
3. 컷을 자르거나 늘려서 길이가 바뀌면 이후 모든 컷의 시작 시간을 다시 계산합니다.
4. 장면 속도를 조정할 때는 0.9~1.1배 안에서만 합니다. 이 범위를 넘으면 동작이 부자연스럽게 보입니다.
5. 생성한 음악의 실제 BPM은 생성 도구가 표기한 값과 다를 수 있습니다. 파형에서 박 17개(간격 16개)가 걸린 시간을 재고 BPM = 16 × 60 ÷ 걸린 초로 계산합니다. 어긋나면 `atempo`로 속도를 보정한 뒤 격자에 올립니다.

#### 음악을 격자에 조립할 때 (ffmpeg)

음악 일부 구간을 잘라 목표 시간에 놓는 기본 형태입니다.

```
ffmpeg -i music.mp3 -filter_complex \
 "[0:a]atrim=<시작>:<끝>,asetpts=PTS-STARTPTS,aresample=48000,adelay=<ms>|<ms>[s0]; \
  [s0]amix=inputs=1:normalize=0,apad=whole_dur=<총길이>,asetpts=N/SR/TB,atrim=0:<총길이>[out]" \
 -map "[out]" -ac 2 -ar 48000 music_grid.wav
```

`asetpts=N/SR/TB`가 없으면 `adelay`가 무시되어 출력이 `총길이`보다 짧아지고 음악이 0초에서 시작합니다. (ffmpeg 9.0.2 기준)

여러 구간을 이어 붙일 때는 구간마다 `[s0]`, `[s1]`을 만들고 `amix=inputs=N`으로 합칩니다. 구간 경계에는 0.03초 안팎의 `afade`를 넣어 클릭 소리를 막습니다.

### reference `skills/motion-video-production/references/brand-intro.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/brand-intro.md

### 브랜드 소개 영상을 홈페이지에 넣기

레퍼런스 몇 개를 받아 짧은 브랜드 소개 영상을 만들고, 그 영상이 재생되는 홈페이지 HTML 한 장까지 만드는 순서예요. 새 엔진은 없어요. Remotion 엔진의 wordcut 템플릿과 `templates/homepage-intro.html`을 써요. 아래 예시 가게("동네빵집 모퉁이")는 지어낸 것이에요. 편집 용어는 `references/glossary.md`에 있어요.

산출물은 두 개예요. `media/intro.mp4`(소리 없는 짧은 영상, 마지막 장면이 마무리 이미지)와, 그 마무리 이미지에서 시작하는 홈페이지 `index.html` 한 장이에요.

#### 1. 레퍼런스를 읽고 장면 목록 쓰기 (4줄 이하)

레퍼런스 영상이 있으면 0단계(`references/reference-analysis.md`)로 숫자를 먼저 뽑아요. 그다음 장면 목록을 4줄 이하로 써요. 한 줄 = 프레임 범위, 화면, 어느 레퍼런스에서 빌려 오는지.

| 프레임 | 화면 | 빌려 오는 것 |
|---|---|---|
| 0-120 | "빵"이 한 자리에 머물고 메뉴판, 영수증, 메모가 차례로 넘겨받음 | 레퍼런스 A의 휙 넘김(휩 팬) 속도 |
| 120-240 | 몰아치기(몽타주): 0.13초마다 장면이 바뀜 | 레퍼런스 A의 짧은 컷 구간 |
| 240-450 | 교과서 문장에서 글자가 흩어지고 단어가 사전 표제어가 됨 | 레퍼런스 B의 긴 홀드 |
| 450-600 | 마무리 이미지(진열대)로 넘어가 멈춤 | 레퍼런스 C의 마지막 장면 구도 |

#### 2. 키워드 3~6개

이미지 프롬프트와 마무리를 정하는 단어예요. 예: `아침`, `갓 구운`, `진열대`, `이웃`. 단어 하나는 wordcut의 주인공(`data.ts`의 `word`)이 되고, 나머지는 장면 문구와 마무리 이미지 프롬프트에 들어가요.

#### 3. 마무리 이미지 만들기

이미지 생성 도구로 마무리 이미지 한 장을 만들어요(`references/providers.md`). 화면비는 영상과 같게(9:16이면 1080x1920) 하고, 단어 자리(화면 높이 44% 부근)는 비워 둬요. 단어가 그 위에 남기 때문이에요. 사람이 만든 사진처럼 보이게 꾸미지 않고, 생성 이미지라는 표시가 필요하면 페이지에 적어요.

#### 4. wordcut으로 컷 만들기

1. 엔진을 복사해 설치해요(`references/engines.md`).
2. `productions/wordcut/data.ts`에 단어, 장면 문구, 끝 문구를 키워드로 채워요.
3. 마무리 이미지를 엔진 폴더의 `public/closing.jpg`로 두고 `data.ts`의 `closing`을 `'closing.jpg'`로 바꿔요. 마지막 2초에 이미지로 넘어가 멈추고, 단어는 같은 자리에 남아요. 이미지가 페이지를 덮는 경계는 carry 검사에서 bare로 세져요. 데모에서는 세지는 경계가 이것 하나뿐이라 carry 점수가 0.00(FAIL)이에요. 단어가 같은 자리에 그대로 남으면 carry로 세지지 않으니, 이 경계에서 단어를 움직이거나 키워 carry로 바꿔야 FAIL을 벗어나요.
4. 레퍼런스 분석이 있으면 `node productions/wordcut/plan.mjs ref/analysis.json <초>`로 타이밍을 뽑아요.
5. `node productions/wordcut/render.mjs video 9x16`로 렌더하고, `drift.mjs`와 `verify.sh <mp4> --project "$PROJECT_ROOT"`로 재요. 검증 표의 LOOK 이미지를 실제로 본 뒤 `gate.py final`도 통과해야 해요(`references/verification.md`). 레퍼런스가 있으면 `gate.py ref`로 비교해요.

#### 5. 홈페이지 한 장

##### 영상이 놓이는 자리

한 단어 소개 영상은 페이지의 부품이 아니라 마케팅 조각이에요. 놓이는 자리가 셋이에요.

- **유튜브 오프닝**: 영상의 마지막 장면에서 사이트의 첫 프레임으로 매치 컷(graphic match cut)해요. 단어나 마무리 이미지가 같은 자리에 남은 채 사이트 화면으로 넘어가요. 이 컷은 영상 편집에서 만들고, 페이지에서 흉내 내지 않아요.
- **페이지 히어로**: 영상이 아니라 Three.js 장면이에요. 장면의 t=0 프레임이 영상의 마무리 이미지와 같아서, 영상을 보고 들어온 사람에게는 영상이 이어지는 것처럼 보여요.
- **휴대폰에서만 짧은 카드**: 9:16 영상은 휴대폰 폭에서만 짧은 카드 하나로 보여 주고, 데스크톱에서는 숨겨요. 넓은 화면 가운데에 좁은 세로 띠가 끼면 페이지와 따로 노는 것처럼 보여요.

`templates/homepage-intro.html`은 아직 히어로 카드에서 영상을 재생하는 최소 형태예요. 위 배치로 바꿀 때의 출발점으로 써요.

```bash
mkdir -p site/media
cp "$SKILL_ROOT/templates/homepage-intro.html" site/index.html
cp renders/wordcut/wordcut-9x16.mp4 site/media/intro.mp4
ffmpeg -sseof -0.1 -i site/media/intro.mp4 -frames:v 1 -q:v 3 site/media/poster.jpg   # 마지막 프레임 = 포스터 = 히어로의 t=0
```

- 템플릿에서는 영상이 Three.js 장면 안의 카드에 텍스처로 재생돼요. 카드는 포인터를 살짝 따라 기울고 천천히 숨 쉬듯 움직여요.
- 영상은 `muted loop playsinline`이라 자동 재생돼요. 자동 재생이 막히면 포스터를 그대로 보여 줘요.
- `prefers-reduced-motion`이 켜져 있거나 WebGL이 없으면 Three.js를 불러오지 않고, 포스터 이미지와 일반 페이지만 보여 줘요.
- Three.js는 `three@0.170.0`(MIT)을 jsDelivr에서 고정 버전으로 불러와요. 오프라인으로 배포하려면 같은 버전 파일을 옆에 두고 import map 주소만 바꿔요.
- 문구, 색(`:root` 변수), 버튼 링크를 가게 것으로 바꿔요. 주 버튼은 읽는 흐름의 끝(오른쪽)에 둬요.

##### 간격 기준

<!-- 비전 QA 뒤에 숫자를 채워요. 모든 섹션이 이 한 가지 간격 단계만 써요. -->
페이지 전체가 간격 단계 하나를 같이 써요. 숫자는 아직 정하지 않았어요.

##### 단조로움 피하기

- 지그재그: 섹션마다 글과 그림의 좌우를 바꿔요. 이번 섹션에서 글이 왼쪽이면 다음 섹션에서는 오른쪽이에요.
- 섹션 패턴을 섞어요: 화면 끝까지 차는 띠(full-bleed band), 카드, 모자이크, 한 문장(statement line).
- 이웃한 두 섹션은 같은 패턴을 쓰지 않아요.

##### 외부 라이브러리

템플릿에 없는 라이브러리도 쓸 만한 이유가 있으면 더해요. 예: GSAP + ScrollTrigger(스크롤 연동 모션), Lenis(부드러운 스크롤), Motion(motion.dev), Floating UI(툴팁·팝오버 위치).

- CDN에서 정확한 버전으로 고정해요(`three@0.170.0`처럼). `@latest`나 범위 버전은 쓰지 않아요.
- `prefers-reduced-motion`을 지켜요. 켜져 있으면 스크롤 연동과 부드러운 스크롤을 끄고 정지 화면을 보여 줘요.
- 레이아웃이 밀리지 않게 해요. 스크립트가 불러와지기 전과 후에 요소의 자리와 크기가 같아야 해요.
- 한 가지 일에 라이브러리 하나만 써요. 스크롤 모션에 GSAP을 썼으면 같은 일에 Motion을 겹쳐 쓰지 않아요.

#### 확인한 것 (2026-10-25)

wordcut 데모 렌더를 `media/intro.mp4`로 넣고 로컬 서버에서 열었어요. Google Chrome(헤드리스)에서 영상이 WebGL 카드 위에서 재생됐어요(`paused=false`). reduced motion과 WebGL 끔 상태에서는 Three.js를 부르지 않고 포스터만 보였어요. 포스터는 카드와 같은 자리, 같은 크기, 같은 흰 테두리로 놓여서 두 상태를 오가도 그림이 움직이지 않아요. 폭 390px과 1280px에서 확인했어요.

확인할 때 주의할 점이 두 가지 있어요. Playwright의 Chromium 헤드리스 셸은 H.264를 재생하지 못해서 포스터에 머물러요(VP9 사본으로는 재생돼요). 헤드리스 Google Chrome은 창 폭을 500px 아래로 줄이지 못해서, 390px 스크린샷이 500px 레이아웃을 잘라 낸 것이 돼요. 휴대폰 폭은 헤드리스 셸이나 실제 기기로 확인해요.

### reference `skills/motion-video-production/references/consistency-7.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/consistency-7.md

### 캐릭터 일관성 7가지: 안 맞을 때 생기는 문제와 맞추는 방법

도구를 하나씩 잘 쓰는 것보다 도구 사이의 이음새가 맞아야 장면이 바뀌어도 얼굴과 목소리가 같습니다.

| 번호 | 맞춰야 하는 것 | 안 맞을 때 생기는 문제 | 맞추는 방법 |
|---|---|---|---|
| 1 | 캐릭터 시트 (정면, 측면, 표정 세트) | 장면마다 얼굴이 달라집니다 | 모든 이미지 생성에 같은 캐릭터 시트를 참조 이미지로 넣습니다 |
| 2 | 외형 고정문 (`character.txt`) | 안경, 옷, 머리색이 바뀝니다 | 머리, 안경, 의상, 색상을 한 문단으로 적은 외형 고정문을 `character.txt`에 저장하고 모든 장면 프롬프트에 그대로 붙입니다 |
| 3 | 키프레임 시작 화면 | 영상의 첫 프레임과 뒤 프레임의 인물이 달라집니다 | 장면 키프레임 이미지를 영상 생성의 시작 화면으로 고정합니다 |
| 4 | 목소리 고정 (같은 음성 ID) | 장면마다 다른 사람 목소리가 나옵니다 | 음성 도구에서 음성 1개를 고르고 그 음성 ID만 모든 대사에 씁니다 |
| 5 | 대사와 입 모양 타이밍 | 대사가 끝난 뒤에도 장면이 이어지거나, 대사 도중에 장면이 잘립니다 | 대사 음성의 길이를 먼저 재고, 그 길이로 장면 길이를 정합니다 |
| 6 | 음악 박자 (예: 144 BPM) | 장면 전환이 음악과 어긋납니다 | 모든 컷 길이를 박 단위로 맞춰 조립합니다 (`beat-grid.md`) |
| 7 | 품질 검수 (장면 점검표, 프레임 시트, 길이·라우드니스 측정) | 틀린 부분을 모른 채 완성본이 나옵니다 | 장면마다 점검표를 통과해야 다음 단계로 넘어갑니다 |

#### 장면 점검표에서 보는 결함 유형

영상 생성 모델의 클립에서 반복적으로 나타나는 결함입니다. 프레임 시트(`scripts/clipsheet.sh`)에서 확인합니다.

- 사물이 거꾸로 움직임: 노트북이 열렸다가 닫히고 다시 열림
- 손·손가락 변형: 타이핑 중 손가락이 키보드 위에 떠서 떨림
- 외형 변화: 클립 중간에 안경이 생기거나 사라짐, 눈 색이 바뀜
- 형태 녹아내림: 후드·소매가 몸에서 떨어진 천처럼 흐물거리며 계속 변형됨
- 인물·소품 소실: 앞쪽 인물의 손이나 머리가 사라졌다 나타남
- 갑작스러운 조명 변화
- 시간·장소 점프: 직전 컷과 시간대·배경이 맞지 않음
- 동작 불일치: "낚아채기"를 요청했는데 손으로 누르고만 있음

#### 결함 발견 시 처리 순서

1. 쓸 수 있는 구간이 있으면 그 구간만 잘라 사용합니다 (예: 클립 1.2초 지점부터 0.8초).
2. 쓸 수 있는 구간이 부족하면 더 단순한 동작 프롬프트로 재생성합니다. 예: "노트북이 닫힌 상태로 시작하고, 주인공이 양손으로 뚜껑을 한 번 열고, 뚜껑은 열린 채로 유지하며 다른 동작은 없음".
3. 재생성도 실패하면 장면 자체를 다른 키프레임으로 교체합니다.
4. 컷을 자르면 음악 싱크 지점 앞뒤 컷 길이를 다시 맞춥니다.

### reference `skills/motion-video-production/references/cost-rules.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/cost-rules.md

### 비용 분기 규칙: 무료 먼저, 유료는 필요한 곳만

요금과 플랜 조건은 자주 바뀝니다. 아래 표는 구조(역할별 선택 기준)이고, 현재 가격과 약관은 `references/licensing.md`의 출처 링크에서 작업 직전에 다시 확인합니다.

#### 역할별 도구 선택

| 역할 | 예시 도구 | 시안(무료로 시도) | 최종본(상업 공개) |
|---|---|---|---|
| 캐릭터 시트·키프레임 | ChatGPT 이미지 생성, Grok Imagine 이미지 | 이미 구독 중인 서비스를 사용 | 구독 약관의 생성물 이용 조건 확인 |
| 영상 변환 | Grok Imagine (SuperGrok 구독) | 구독 중이면 웹·CLI에서 직접 생성 | 구독 약관의 생성물 이용 조건 확인 |
| 음악 | Suno | 무료 플랜으로 시안 제작 | 상업 공개에는 유료 플랜 (무료 플랜은 비상업용) |
| 목소리 | ElevenLabs, Fish Audio | 무료 플랜으로 대사 시안 | 상업 공개에는 유료 플랜 |
| 모션 그래픽 조립 | Remotion | 개인·직원 3명 이하 영리 조직·비영리는 무료 | 4명 이상 영리 조직은 Company License |

#### 분기 규칙

1. **시안은 무료로**: 대본, 음성 톤, 음악 분위기를 정하는 단계는 무료 플랜의 크레딧 안에서 끝냅니다.
2. **최종본은 공개 방식으로 결정**: 영상을 상업적으로 공개하는지(광고, 수익 채널, 판매 페이지) 먼저 정합니다. 상업 공개라면 음악과 목소리 도구의 유료 플랜을 올린 뒤 최종 음원·음성을 다시 생성합니다. 무료 플랜에서 만든 파일을 나중에 유료 플랜으로 올려도 소급 적용된다고 가정하지 않습니다. 해당 도구의 약관에서 확인합니다.
3. **구독과 API는 별개**: 웹 구독이 있어도 API·자동화 연결에는 별도 결제나 별도 키가 필요할 수 있습니다. 자동화가 막히면 웹·CLI에서 직접 생성하고 파일만 현재 에이전트가 조립합니다.
4. **해상도·길이 제한 확인**: 영상 생성 도구는 플랜별로 해상도(예: 720p/480p)와 클립 길이 제한이 다를 수 있으므로 시작 전에 확인합니다.
5. **일괄 생성 전 승인**: 장면 여러 개를 한 번에 생성하기 전에 예상 크레딧을 알리고 사용자 승인을 받습니다.
6. **키와 계정 정보 보관**: API 키는 `.env`에만 두고 저장소·프롬프트·로그에 넣지 않습니다.

### reference `skills/motion-video-production/references/engines.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/engines.md

### 엔진: Remotion과 HyperFrames

화면을 만드는 엔진은 바꿔 끼울 수 있습니다. 엔진이 무엇이든 마지막 산출물은 mp4 하나이고, 믹스(`scripts/mix-mux.sh`), 측정(`scripts/verify.sh`), 레퍼런스 비교(`gate.py ref`), 최종 게이트(`gate.py final`)는 그 mp4만 봅니다.

![엔진을 바꿔 끼우는 분석 파이프라인](assets/ref-pipeline.png)

#### 어느 쪽을 고를까

| | Remotion (`engines/remotion/`) | HyperFrames (`engines/hyperframes/`) |
|---|---|---|
| 만드는 방식 | React 컴포넌트. 모든 값을 프레임 번호에서 계산 | 평범한 HTML/CSS 페이지에 GSAP 타임라인 |
| 잘 맞는 경우 | 프레임 단위로 정확해야 할 때, 요소가 경계를 넘어 살아남는지(carry) 숫자로 증명하고 싶을 때, wordcut처럼 한 자리 고정이 핵심일 때 | 재료가 웹페이지·문서일 때, HTML/CSS를 아는 사람이 바로 고쳐야 할 때, 빠른 시안 |
| carry 검사 | 있음. `track.ts`로 선언한 상자를 `pipeline/probe.mjs`가 렌더 전에 잽니다 | 선언한 track이 없어서 carry 점수는 못 냅니다. 움직임·편집 리듬은 `gate.py ref`가 mp4에서 잽니다 |
| 들어 있는 것 | carry 데모, wordcut 템플릿, 모션 모듈, 렌더·목소리·스코어 스크립트 | 같은 carry 데모 한 페이지 |
| 라이선스 | 회사 규모에 따른 자체 라이선스(직원 4명 이상 영리 조직은 Company License) | Apache-2.0 (애니메이션은 GSAP 표준 무료 라이선스) |
| 렌더 브라우저 | Playwright 헤드리스 셸이나 `CHROME_PATH`. 없으면 `npx remotion browser ensure`(다운로드, 먼저 물어봄) | 시스템 Chrome. 없으면 `npx hyperframes browser ensure`(다운로드, 먼저 물어봄) |

정하기 어려우면 Remotion으로 시작합니다. carry와 wordcut이 Remotion에만 있기 때문입니다. 라이선스 조건(`references/licensing.md`)이 맞지 않으면 HyperFrames를 씁니다.

#### 준비

엔진은 스킬 폴더 안에 들어 있습니다. 스킬 폴더는 여러 런타임이 함께 쓰므로 그 안에서 설치하지 않습니다. 작업 폴더로 복사한 뒤 설치합니다.

```bash
cp -R "$SKILL_ROOT/engines/remotion" "$PROJECT_ROOT/engine"      # 또는 engines/hyperframes
cd "$PROJECT_ROOT/engine" && npm ci                                  # 버전은 package-lock.json에 고정
```

Node.js 24 이상이 필요합니다(`.ts` 파일을 바로 실행). 모든 의존성은 정확한 버전으로 고정돼 있습니다.

#### Remotion 엔진에서 하는 일 (엔진 폴더에서 실행)

| 일 | 명령 |
|---|---|
| 타입 확인, 테스트 | `npm run typecheck`, `node --test pipeline/carry.test.ts motions/iris/iris.test.ts productions/wordcut/timing.test.ts` |
| carry 검사 (렌더 전) | `node pipeline/probe.mjs productions/<id>` (종료 코드 1 = FAIL) |
| 스틸과 컨택트 시트 | `node pipeline/render.mjs <id> --stills 0.5 1.5 3.0` |
| 영상 렌더 (소리 없음) | `node pipeline/render.mjs <id>` → `renders/<id>/picture.mp4` |
| 기본 스코어 | `node pipeline/score.mjs productions/<id>` → `productions/<id>/audio/score.wav` |
| 목소리 | `node pipeline/vo.mjs productions/<id>/vo`, `node pipeline/vo-assemble.mjs productions/<id>/vo <초> productions/<id>/vo/cues.json` |
| 믹스와 mux | `bash "$SKILL_ROOT/scripts/mix-mux.sh" <picture.mp4> <fps> <초> <score.wav> <vo_track.wav 또는 -> "$PROJECT_ROOT/out/final.mp4"` |
| 검증 표 | `PRODUCTION=productions/<id> bash "$SKILL_ROOT/scripts/verify.sh" "$PROJECT_ROOT/out/final.mp4" --project "$PROJECT_ROOT"` |

새 작품은 `productions/carry-demo/`를 복사해 시작합니다. 파일 구성: `timing.ts`(계약), `scene.ts`(시각 t의 순수 기하), `<이름>.tsx`(얇은 Remotion 호스트), `track.ts`(carry 검사가 읽는 상자), `BEATSHEET.md`(`templates/BEATSHEET.md`), `vo/`, `audio/`. 컴포지션은 `src/Root.tsx`에 등록합니다.

#### wordcut 템플릿 (`productions/wordcut/`)

단어 하나가 화면의 한 자리에 머물고, 그 단어를 담은 여러 장면(게시글, 영수증, 기사, 채팅, 메모, 검색창, 알림…)이 카메라 휙 넘김(휩 팬, whip pan)으로 차례로 단어를 넘겨받는 매치 컷(graphic match cut) 형식입니다. 용어는 `references/glossary.md`에 있습니다. 끝은 교과서 문장의 글자가 흩어지고 단어가 사전 표제어가 됩니다.

- **바꾸는 곳**: `data.ts`(단어, 장면 목록과 문구, 끝 문구, 화면비). 모든 문구는 단어 자리를 `{w}`로 표시하고, 장면마다 정확히 한 번 씁니다(`timing.test.ts`가 확인).
- **타이밍**: `plan.ts`. 레퍼런스가 있으면 `node productions/wordcut/plan.mjs "$PROJECT_ROOT/ref/analysis.json" <초>`가 컷 간격·몰아치기·블러를 레퍼런스에서 뽑아 씁니다.
- **고정된 구조**: 단어는 한 자리(측정 드리프트 0.11px 이하), 장면이 단어를 넘겨받음, 휙 넘김(나가는 장면의 마지막 프레임과 들어오는 장면의 첫 프레임이 모션 블러와 함께 이동), 몰아치기 구간(하드 컷 몽타주), 교과서, 사전.
- **마무리 이미지**: `data.ts`의 `closing`에 엔진 `public/` 폴더의 이미지 파일 이름을 넣으면 마지막 2초에 그 이미지로 넘어가 멈추고 단어는 자리에 남습니다(`references/brand-intro.md`).
- **렌더**: `node productions/wordcut/render.mjs video [9x16|16x9]` → `renders/wordcut/wordcut-<화면비>.mp4`
- **한 자리 확인**: `node productions/wordcut/drift.mjs [9x16|16x9]` (픽셀 측정, 0.5px 넘게 움직이면 종료 코드 1)
- **첫 프레임은 페이지가 아니라 미드숏(medium shot)입니다**: 단어가 화면 가운데에 있고, 단어 줄만 선명한 초점 띠(얕은 심도)가 있고, 렌즈 질감(RGB 분리 = 색수차, 그레인, 비네트)이 0프레임부터 켜져 있고, 페이지 크롬(메타 줄, 카드 테두리)이 보이지 않고, 하이라이트가 유일한 색입니다. 첫 장면은 페이지보다 더 밀어 들어가(푸시 인) 단어 줄이 양쪽 끝을 넘고, 초점 띠와 RGB 분리는 `timing.ts`의 `opener`대로 9프레임에 걸쳐 풀립니다(랙 포커스). 해시태그 같은 다른 색 글자는 회색으로 둡니다.
- **첫 프레임 확인**: `node productions/wordcut/frame0.mjs --check` (렌더한 영상의 0프레임에서 단어 중심이 가로 5%, 세로 12%를 넘게 벗어나거나 초점 비율이 2 미만이면 종료 코드 1)
- **장면마다 초점 확인**: `node productions/wordcut/focus.mjs --check [--sheet 착지.png]` (모든 컷의 착지 프레임에서 같은 초점 비율을 재고, 하나라도 2 미만이면 종료 코드 1. `--sheet`는 착지 프레임 대조표를 만듭니다)
- **장면마다 다르게**: `timing.ts`의 `SHOT_PRESETS`가 컷마다 기울기(`rx` 책상 위 종이 +, 들어 올린 휴대폰 −, `rz` 회전), 확대(`push`), 심도(`dof`), 흐린 줄의 RGB 분리(`split`), 바닥(`ground`), 빛과 그레인을 정합니다. 이웃한 두 컷은 같은 조합을 쓰지 않습니다(`timing.test.ts`가 확인). 시트, 하이라이트, 단어는 한 래퍼 안에서 같이 기울어서 단어가 자기 문서에서 벗어나지 않습니다. 원근으로 기울인 상자는 면적 중심이 가까운 쪽으로 쏠리므로 `drift.mjs`는 단어 중심점(1px 점)으로 판정합니다.
- **질감 맞추기**: `node productions/wordcut/look-fit.mjs "$PROJECT_ROOT/ref/analysis.json"` → 결과를 `look.ts`에 붙여 넣습니다. 렌더 한 번에 스틸 30장을 여러 번 렌더하므로 오래 걸립니다.
- 글꼴: Pretendard, 나눔명조, JetBrains Mono. 모두 SIL OFL 1.1 npm 패키지이고 버전이 고정돼 있습니다.

#### HyperFrames 엔진에서 하는 일

| 일 | 명령 |
|---|---|
| 검사 | `npx hyperframes lint`, `npx hyperframes validate` |
| 미리보기 | `npx hyperframes preview` (계속 도는 서버) |
| 렌더 | `npx hyperframes render --fps 30 --quality high -o renders/<이름>.mp4` |

`index.html`의 루트 요소에 `data-composition-id`, `data-width`, `data-height`, `data-duration`을 두고, `gsap.timeline({ paused: true })`를 `window.__timelines["<컴포지션 ID>"]`에 등록합니다. 자세한 규칙은 `npx hyperframes docs compositions`, `npx hyperframes docs gsap`에 있습니다. 렌더한 mp4는 Remotion과 같은 `mix-mux.sh`, `verify.sh`, `gate.py ref`, `gate.py final`로 넘깁니다.

검증 표는 기존 `harness/gate.py`의 미디어 계산을 재사용합니다. 복사한 Remotion 엔진에서는 `npm run verify -- --video <mp4> --skill-root "$SKILL_ROOT"`로도 실행합니다. 계획·원본 옵션, observe 모드, 눈 검수와 검사하지 않는 항목은 `references/verification.md`에 있습니다.

### reference `skills/motion-video-production/references/glossary.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/glossary.md

### 편집·모션 용어집

이 스킬의 문서와 템플릿에 나오는 편집·카메라·질감 용어를 한국어로 먼저, 영어를 괄호에 적었어요. 한 줄에 뜻과, 이 스킬에서 어디에 나오는지(템플릿, 게이트, 스크립트)를 같이 적어요. 이 스킬이 쓰는 쉬운 말(휙 넘김, 몰아치기, 박, 홀드)도 같이 적어서 어느 쪽으로 찾아도 걸리게 했어요.

#### 컷과 전환

- 매치 컷(graphic match cut): 장면은 바뀌는데 단어 하나가 화면의 같은 자리에 남아 이어지는 편집이에요. wordcut 템플릿 전체가 이 형식이고(`productions/wordcut/`), `drift.mjs`가 단어가 0.5px 넘게 움직이면 종료 코드 1을 내요.
- 휩 팬(whip pan): 컷 사이에 화면이 빠르게 휙 쓸리는 전환이에요. 이 스킬의 "휙 넘김"이고, wordcut `timing.ts`의 `whip`(나가는 블러 `outBlur`, 들어오는 블러 `inBlur`)이 정하고, 레퍼런스에서는 `motion.transitions`로 재요.
- 하드 컷(hard cut): 전환 효과 없이 바로 다음 장면으로 넘어가는 컷이에요. carry 검사에서는 bare로 세지만, wordcut 몰아치기(`burst`)처럼 몰아치기 안의 하드 컷은 점수에서 빠져요(`references/pitfalls.md`).
- 점프 컷(jump cut): 같은 장면 안에서 시간이 툭 건너뛰어 화면이 튀어 보이는 컷이에요. 이 스킬은 일부러 쓰지 않고, 의도하지 않은 건너뜀은 `templates/SCENE_AUDIT.md`의 "시간·장소 점프" 항목으로 잡아요.
- 몽타주(montage): 짧은 컷을 빠르게 이어 붙여 하나의 인상을 만드는 편집이에요. 이 스킬의 "몰아치기"(1.5초 안에 큰 변화 3번 이상, `references/art-direction.md`)이고, wordcut에서는 `plan.ts`의 `burstStep`, `burstCount`가 정해요.
- 디졸브·크로스 페이드(dissolve / cross-fade): 앞 장면이 서서히 사라지며 다음 장면과 겹쳐 바뀌는 전환이에요. wordcut에서는 마무리 이미지가 마지막 2초에 15프레임 동안 서서히 덮이는 곳(`timing.ts`의 `closing`)에만 쓰고, carry 검사에서는 bare로 세요.
- 와이프·아이리스(wipe / iris): 다음 장면이 선이나 원 모양으로 앞 장면을 밀어내며 드러나는 전환이에요. 커튼, 차오름, 밀기, 스미어가 같은 갈래이고, `references/art-direction.md`의 bare 경계 표와 `motions/iris`에 있어요.
- 동작에서 컷(cut on action): 움직임이 부딪히는 프레임에서 정확히 자르는 컷이에요. bare라서 몰아치기 안에서만 써요(`references/art-direction.md`).
- J컷·L컷(J-cut / L-cut): 다음 장면의 소리가 화면보다 먼저 들어오거나(J), 화면이 바뀐 뒤에도 앞 장면 소리가 남는(L) 편집이에요. 이 스킬에는 전용 템플릿이나 검사가 없어요. 대사는 길이를 먼저 재고 컷을 맞춰요(G13, `pipeline/vo-assemble.mjs`).
- carry(이 스킬의 용어): 비트 경계를 넘어 화면에 살아남아 움직이거나 커지는 요소예요. `pipeline/probe.mjs`가 렌더 전에 재고(0.5 미만 FAIL), `verify.sh`에 `PRODUCTION`을 주면 같이 재요.
- carried·anchored·bare(이 스킬의 용어): carry 검사가 경계를 세는 세 가지예요. 살아남아 움직이면 carried, 그대로 있으면 anchored(절반 점수), 아무것도 안 남으면 bare예요(`pipeline/carry.ts`).
- 엔드카드(end card): 영상 끝에 로고, 문구, 행동 버튼을 보여 주는 마지막 화면이에요. bare 경계를 써도 되는 두 곳 중 하나예요.

#### 카메라

- 미드숏(medium shot): 피사체와 주변이 함께 보이는 중간 거리의 화면이에요. wordcut의 0프레임이 페이지 전체가 아니라 미드숏이고, `frame0.mjs --check`가 확인해요.
- 클로즈업(close-up): 피사체 하나가 화면을 채우는 가까운 화면이에요. wordcut의 컷은 클로즈업 배율(`scene.ts`의 `close`)에서 시작해요.
- 푸시 인·돌리(push-in / dolly): 카메라가 피사체 쪽으로 다가가 화면이 서서히 커지는 움직임이에요. 이 스킬의 "밀기", "밀고 들어가기"이고, wordcut `timing.ts`의 `opener.push`, `textbook.push`, `dict.push`가 정해요.
- 랙 포커스(rack focus): 초점을 한 거리에서 다른 거리로 옮기는 것이에요. wordcut 첫 장면의 초점 띠가 `opener.rack` 프레임(9프레임)에 걸쳐 풀리는 것이 이것이에요.
- 얕은 심도(shallow depth of field): 초점이 맞는 깊이가 좁아서 한 줄만 선명하고 나머지는 흐린 화면이에요. 이 스킬의 "초점 띠"이고, `look.ts`의 `dof`가 정하고, `frame0.mjs`가 초점 비율(2 미만이면 실패)로, 레퍼런스에서는 `dof.bands`로 재요.
- 패럴랙스(parallax): 가까운 것은 빠르게, 먼 것은 느리게 움직여 깊이가 느껴지게 하는 것이에요. `references/art-direction.md`의 "크기·속도·블러가 다른 3겹"이에요.
- 더치 앵글(dutch angle): 화면을 몇 도 기울여 긴장을 주는 구도예요. 애니메이션 PV 스타일에서 −2~−4°로 써요(`references/art-direction.md`).

#### 렌즈 질감

- 모션 블러(motion blur): 빠르게 움직이는 것이 움직임 방향으로 번져 보이는 것이에요. wordcut은 휩 팬 동안 방향성 블러를 넣고(`scene.ts`), 레퍼런스에서는 `blur.alongPx`, `blur.anisotropy`로 재요.
- 색수차·RGB 분리(chromatic aberration / RGB split): 빨강·초록·파랑이 살짝 어긋나 가장자리에 색 테두리가 생기는 렌즈 질감이에요. wordcut `timing.ts`의 `opener.split`, `splitRest`가 정해요.
- 그레인(film grain): 필름 같은 미세한 입자감이에요. `look.ts`의 `grain`이 정하고, 레퍼런스에서는 `look.grain`으로 재요. 그레인을 넣으면 md5로 반복 프레임을 못 찾아요(`references/gotchas.md`).
- 비네트(vignette): 화면 가장자리가 가운데보다 어두워지는 것이에요. `look.ts`의 `vignette`가 정해요.

#### 리듬

- 비트·박 격자(beat / beat grid): 음악의 박을 시간 눈금으로 삼아 컷을 거기에 맞추는 것이에요. `references/beat-grid.md`, `scripts/beat-grid.py`, `templates/BEATSHEET.md`, wordcut `timing.ts`의 `MUSIC.hits`에 있어요.
- 홀드(hold): 움직임을 멈추고 한 화면에 머무는 구간이에요. 움직임이 착지하는 자리이고, 레퍼런스에서는 `edit.holds`로, wordcut에서는 `plan.ts`의 `hold`가 컷 간격을 정해요.
- 오버슈트(overshoot): 목표를 조금 지나쳤다가 돌아와 자리 잡는 움직임이에요. 깔끔한 제품 스타일에서는 도착에만 써요(`references/art-direction.md`).
- 임팩트 프레임(impact frame): 큰 타격 순간에 1~2프레임 화면을 반전시키는 강조예요. 애니메이션 PV 스타일에 있어요(`references/art-direction.md`).
- 덕킹(ducking): 대사가 나오는 동안 음악 볼륨을 자동으로 낮추는 믹스예요. `scripts/mix-mux.sh`가 해요.

#### 화면과 출력

- 첫 프레임·썸네일 프레임(first frame / thumbnail frame): 재생 전이나 피드에서 처음 보이는 한 장이에요. wordcut은 0프레임을 `frame0.mjs --check`로 판정하고, 홈페이지 템플릿은 마지막 프레임을 포스터로 써요(`references/brand-intro.md`).
- 세이프 영역(safe area): 화면 가장자리에서 잘리거나 플랫폼 UI에 가려질 수 있어 글자를 두지 않는 안쪽 경계예요. 이 스킬에는 전용 검사가 없어요. 가장자리 잘림은 완성본을 직접 보고 확인해요.
- 키프레임(keyframe): 이 스킬에서는 영상 생성의 시작 화면으로 쓰는 이미지 한 장이에요(3단계). 애니메이션 도구의 "값을 찍는 시점"과 다른 뜻이에요.
- 컨택트 시트(contact sheet): 영상의 여러 시점을 한 장에 격자로 늘어놓은 이미지예요. `scripts/verify.sh`의 LOOK 행과 `scripts/clipsheet.sh`가 제공해요.
- 크로마키(chroma key): 단색(초록) 배경을 지워 캐릭터만 떼어 내는 합성이에요. 이 스킬은 RGB 기준 `colorkey`를 쓰는 `scripts/key-plate.sh`로 해요.
- 키네틱 타이포그래피(kinetic typography): 글자 자체가 움직이며 내용을 전하는 모션 그래픽이에요. wordcut 끝의 교과서 글자가 흩어지고 단어가 사전 표제어가 되는 구간, `productions/carry-demo`의 단어가 라벨이 되는 경계가 이것이에요.
- 스크롤 연동 영상(scroll-scrubbed video): 스크롤 위치에 따라 영상의 재생 위치가 앞뒤로 움직이는 웹 기법이에요. 이 스킬의 홈페이지 템플릿은 쓰지 않고 자동 재생 반복을 써요. 쓰려면 `references/brand-intro.md`의 외부 라이브러리 규칙을 따라요.

### reference `skills/motion-video-production/references/gotchas.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/gotchas.md

### Gotchas: 자주 생기는 함정

항목마다 증상, 원인, 예방, 하네스 검사 ID를 적습니다. 하네스 검사가 있는 항목은 `python3 harness/gate.py <단계> <프로젝트>`가 막고, 없는 항목은 사람이 확인합니다.
새로 겪은 함정은 같은 형식으로 끝에 추가하고, 가능하면 `harness/gate.py`에 검사를 더한 뒤 `harness/selftest.sh`에 막아야 할 사례를 함께 넣습니다.

#### 일관성

**G01. 클립 시작은 같은데 뒤에서 인물이 바뀐다**
- 증상: 키프레임과 0초 프레임은 같은데 1~2초 뒤에 상의 색, 안경, 머리가 바뀝니다. 실제 클립에서 0초는 주황 상의, 1.0초부터는 검은 상의로 바뀐 사례를 확인했습니다.
- 원인: 영상 생성은 시작 화면만 고정하고 이후 프레임은 새로 만듭니다.
- 예방: 키프레임, 0, 1.0, 1.5, 2.0, 3.0초를 한 줄에 놓고 비교합니다. 0초 프레임만 보고 통과시키지 않습니다.
- 하네스: `clips` 단계가 프레임 스트립(`qa/strip-<클립>.png`)을 만들고(V07), 눈으로 본 기록과 클립별 판정이 없으면 막습니다(V08, V09, V10).

**G02. SSIM 같은 숫자로 인물 변형을 잡을 수 없다**
- 증상: 키프레임과의 SSIM이 정상 클립에서도 시간이 지나면 떨어집니다. 실제 클립 16개 중 7개가 1.0~3.0초 지점에서 0.35 미만이었고, 인물이 유지된 클립도 0.16까지 내려갔습니다. 옷이 바뀐 클립의 최저값은 0.39였습니다.
- 원인: 전체 화면 SSIM은 인물의 움직임과 인물의 변형을 구분하지 못합니다.
- 예방: 시작 화면 일치(0초)만 숫자로 막습니다. 같은 쌍의 0초 최저값은 0.705, 다른 쌍 240개의 최고값은 0.415여서 임계값 0.55로 구분됩니다. 뒤쪽 프레임은 눈으로 봅니다.
- 하네스: V05는 BLOCK, V06은 참고값으로만 출력합니다.

**G03. 외형 고정문이 장면마다 조금씩 달라진다**
- 증상: 안경, 옷, 머리색이 바뀝니다.
- 예방: `character.txt`를 만들고 모든 프롬프트에 파일 내용을 그대로 붙입니다. 손으로 다시 쓰지 않습니다. 옷 색을 문장에 적습니다.
- 하네스: `character` 단계 C01~C05 (파일 존재, 1개 문단 평문, 최소 길이, 시트 이미지, 색 표현).

**G04. 음성 ID가 대사마다 달라진다**
- 증상: 장면마다 다른 사람이 말합니다.
- 예방: `voices.json`에 `voice_id`를 한 번만 적고 모든 대사 생성이 그 값을 읽게 합니다.
- 하네스: `audio` 단계 A01~A04.

#### 기획과 생성

**G05. 한 장면에 행동이 둘 이상이다**
- 증상: 손, 소품이 변형됩니다. 노트북이 열렸다 닫히고 다시 열립니다.
- 예방: 한 장면에는 행동 1개와 끝 상태를 적습니다.
- 하네스: 없음. `templates/SCENE_AUDIT.md`의 결함 체크리스트로 확인합니다. (장면 표의 빈 칸은 S05가 막습니다.)

**G06. 같은 키프레임을 두 번 쓴다**
- 증상: 보는 사람은 반복 장면으로 느낍니다.
- 예방: 컷마다 다른 키프레임을 씁니다.
- 하네스: `edit` 단계 B04(`scripts/dupcheck.py`), `keyframes` 단계 K02(파일 내용이 같은 중복).

**G07. 클립 뒤쪽이 녹는다**
- 증상: 얼굴, 소매가 흐물거립니다. 길수록 심합니다.
- 예방: 클립은 3~6초로 짧게 만들고, 쓸 수 있는 앞쪽 구간만 잘라 씁니다.
- 하네스: V03(권장 3~6초 밖은 경고, 1~8초 밖은 막음), B06(컷이 클립 길이보다 뒤까지 쓰면 막음).

**G08. 렌더나 생성이 중간에 끊겼는데 성공처럼 보인다**
- 증상: 파일은 있는데 프레임이 모자랍니다.
- 예방: 프레임 수를 `fps x 길이`와 비교합니다.
- 하네스: V04(클립), F02·F08·F09(최종본), `scripts/mix-mux.sh`의 프레임 수 게이트.

**G09. 이미지 도구가 같은 파일을 두 번 저장한다**
- 예방: 파일 해시로 중복을 걸러냅니다.
- 하네스: K02.

**G10. 키프레임과 클립의 화면비가 다르다**
- 증상: 영상 생성이 키프레임을 잘라 쓰거나 늘려서 인물 비율이 달라집니다.
- 예방: 키프레임과 클립의 화면비를 맞춥니다.
- 하네스: K03(짝이 있는 키프레임과 클립의 화면비 차이 3% 초과는 막음), K04(키프레임끼리 섞여 있으면 경고).

#### 박자와 조립

**G11. 컷 길이를 초로만 적으면 박에서 벗어난다**
- 증상: 장면 전환이 음악과 점점 어긋납니다.
- 예방: BPM에서 박 길이를 계산하고(60 ÷ BPM) 컷 길이를 박의 배수로 정합니다.
- 하네스: `edit` 단계 B02(컷 경계가 박 격자의 반 프레임 이내인지).

**G12. 컷 길이를 반올림해 더하면 오차가 쌓인다**
- 증상: 컷 수십 개가 지나면 박에서 한 프레임 이상 벗어납니다.
- 예방: 각 컷의 시작 프레임은 누적 시간에서 한 번만 반올림하고, 컷 길이는 다음 시작 프레임과의 차이로 구합니다.
- 하네스: B02는 길이가 아니라 경계(시작과 끝)를 검사하므로 프레임 단위로 반올림한 편집표도 통과합니다. B03은 컷 연결을 봅니다.

**G13. 대사가 컷보다 길다**
- 증상: 입이 말하는 도중에 잘립니다.
- 예방: 대사 길이를 먼저 재고 컷 길이를 정합니다.
- 하네스: B05 (`edit.json` 컷에 `"line": "n1"`을 적으면 검사. voices.json에 없는 id는 막음).

**G14. 생성된 곡의 BPM이 요청한 값과 다르고 구간마다 달라진다**
- 증상: 음악 생성 도구에 요청한 BPM과 실제 곡이 다릅니다. 생성한 곡 6개는 모두 요청한 값보다 빨랐고, 144 BPM을 요청한 곡은 처음 144.90에서 끝 부분 147.39까지 빨라졌습니다. 곡 전체의 평균값 하나로는 격자에 맞지 않습니다.
- 예방: 구간별로 실제 BPM을 측정하고, 구간마다 `atempo`(요청 BPM ÷ 잰 BPM)로 보정한 뒤 격자에 올립니다. ffmpeg 9.0.2의 `atempo`는 0.5~100을 받습니다.
- 하네스: 없음.

**G15. 컷 하나만 바꿨는데 뒤 컷이 모두 밀린다 / 첫 컷 앞이 비어 있다**
- 예방: 컷을 자르거나 늘리면 이후 컷의 시작 시간과 음악 싱크 지점 앞뒤 컷 길이를 다시 계산하고 `edit` 게이트를 다시 돌립니다.
- 하네스: B02, B03(첫 컷이 0초에서 시작하는지, 컷 사이에 빈틈·겹침이 없는지. 컷은 시작 시간순으로 정렬해서 검사).

**G16. 컷 속도를 0.9~1.1배 밖으로 바꾼다**
- 증상: 동작이 부자연스럽습니다.
- 예방: 속도 조정은 0.9~1.1배 안에서만 합니다.
- 하네스: 없음.

#### 소리

**G17. loudnorm을 한 번만 적용하면 목표값에서 어긋난다**
- 증상: 짧은 클립에서 목표와 0.5~1.5 LUFS 벗어납니다.
- 예방: WAV가 아니라 mux한 최종 mp4에서 다시 측정하고 차이를 그대로 보고합니다.
- 하네스: `final` 단계 F05(목표 ± 1.5 LUFS).

**G18. AAC로 인코딩하면 true peak가 올라간다**
- 증상: 거의 꽉 찬 WAV를 AAC로 인코딩하면 0dBTP 위로 밀립니다.
- 예방: mux 후 true peak를 다시 측정하고 -1.5 dBTP 이하로 여유를 둡니다.
- 하네스: F06(true peak가 -1.0 dBTP를 넘으면 막음).

**G19. 오디오가 영상보다 먼저 끝나거나 영상과 fps가 다르다**
- 증상: 뒤쪽이 무음이거나 싱크가 밀립니다.
- 예방: mux 후 영상·오디오 길이와 fps를 `edit.json`과 비교합니다.
- 하네스: F03, F08(fps), F09(오디오와 영상 길이).

**G20. 직접 듣지 않은 것을 들었다고 쓴다**
- 예방: "받아쓰기와 라우드니스로 확인했다"고 씁니다.
- 하네스: 없음.

#### 도구

**G21. 파이프로 출력을 자르면 종료 코드가 사라진다**
- 증상: `검사.sh | tail`을 쓰면 검사가 실패해도 `$?`는 0입니다. 파이프의 종료 코드는 bash에서 `PIPESTATUS`, zsh에서 `pipestatus`로 읽는데, bash에서 `pipestatus`, zsh에서 `PIPESTATUS`처럼 바꿔 쓰면 빈 값이 나옵니다.
- 예방: 종료 코드로 판정할 때는 파이프를 쓰지 않고 파일로 저장한 뒤 읽습니다. 하네스는 보고서 파일(`qa/gate-<단계>.txt`)을 남깁니다.

**G22. 크로마키가 민트·청록 색까지 지운다**
- 증상: 초록 배경과 함께 민트·청록 브랜드 색까지 지워집니다.
- 원인: `chromakey`는 YUV 기준입니다.
- 예방: RGB 기준의 `colorkey` 0.22~0.24를 씁니다(`scripts/key-plate.sh`).

**G23. ffmpeg 빌드에 drawtext가 없을 수 있다**
- 예방: 글자는 Remotion에서 올립니다.

**G24. whisper가 메모리 부족으로 멈춘다**
- 증상: openai-whisper가 메모리 부족으로 멈춥니다.
- 예방: 멈춘 PID를 종료하고 작은 모델로 다시 실행합니다. whisper.cpp는 빠르지만 토큰 시각이 싱크 지점에 쓸 만큼 정확하지 않으므로, 단어 시작 시각은 openai-whisper `--word_timestamps`로 잡습니다. silencedetect는 무음 구간만 알려 주므로 쉼 없이 이어지는 발화의 단어 시작에는 쓰지 않고, 대사 앞뒤 무음 경계를 확인할 때만 씁니다.

**G25. h264로 인코딩한 영상은 같은 프레임도 바이트가 달라진다**
- 증상: md5로 반복 프레임을 찾으면 놓칩니다. 그레인을 넣은 영상은 모든 프레임이 달라서 반복이 0으로 나옵니다.
- 예방: 차이 비교(임계값)나 렌더된 PNG 비교를 씁니다.

**G26. ffmpeg 필터에서 `adelay` 뒤 `apad`와 `atrim`을 쓰면 지연이 사라진다**
- 증상: 음악을 박 격자의 지정 시간에 놓으려고 `adelay`를 썼는데 출력이 목표 길이보다 짧고 음악이 0초에서 시작합니다. ffmpeg 9.0.2에서 합성 음원으로 재현했습니다(10.333초로 끝남).
- 예방: 마지막 `atrim` 앞에 `asetpts=N/SR/TB`를 넣습니다. 이 형태는 12.000초로 끝나고 무음이 1.667초에 끝났습니다. (`references/beat-grid.md`)
- 하네스: 없음. 조립 후 길이를 `ffprobe`로 확인합니다.

**G27. ICC 프로파일이 붙은 영상에서 `ffprobe -of csv=p=0`이 프레임 수를 `30,`처럼 출력한다**
- 증상: 프레임 수 비교가 실패해 정상 영상이 막히거나 `mix-mux.sh`가 중단됩니다. Remotion 기본 설정(JPEG 프레임)으로 렌더한 영상에서 생깁니다.
- 원인: 프레임 부가 데이터(side data)가 있으면 csv 출력에 빈 필드가 붙습니다.
- 예방: 값 하나를 읽을 때는 `-of default=nw=1:nk=1`을 씁니다. 렌더 스크립트(`pipeline/render.mjs`, `productions/wordcut/render.mjs`)가 렌더할 때 프레임 형식으로 PNG를 지정합니다.
- 하네스: V04, F02, `scripts/mix-mux.sh`, `scripts/verify.sh`가 이 형식으로 읽습니다. `selftest.sh`에 회귀 사례가 있습니다(PIL이 있을 때).

#### 보고

**G28. 렌더가 끝난 것과 영상이 좋은 것은 다르다**
- 예방: 컨택트 시트를 직접 보고, 본 결과를 `qa/review.md`에 남깁니다.
- 하네스: `final` 단계 F07(REVIEWED 줄과 본 결과), F10(검수 기록이 최종본보다 나중에 작성됐는지).

**G29. 무료 플랜으로 만든 음악·목소리를 상업 공개에 쓴다**
- 예방: 상업 공개용은 유료 플랜에서 다시 생성합니다. 조건은 `references/licensing.md`에서 작업 직전에 다시 확인합니다.
- 하네스: 없음.

### reference `skills/motion-video-production/references/licensing.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/licensing.md

### 외부 도구 라이선스·이용 안내

- 확인 날짜: **2026-10-02** (1장 Remotion, 1-2장 HyperFrames·GSAP, 1-3장 글꼴은 **2026-10-25**에 다시 확인)
- 확인 방법: 아래 각 출처 URL의 공개 페이지를 이 날짜에 조회했습니다. "요약 확인" 표시 항목은 원문 전체가 아니라 요약본으로 확인한 내용입니다. 상업 공개 전에 원문으로 다시 확인합니다.
- 확인하지 못한 항목은 "미확인"으로 두었습니다.
- 이 문서는 법률 자문이 아닙니다. (4장 참조)

#### 1. Remotion (모션 그래픽·조립)

출처
- https://www.remotion.dev/docs/license (미확인)
- https://github.com/remotion-dev/remotion/blob/main/LICENSE.md (2026-10-25 원문 확인: https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)
- https://www.remotion.pro/license (요약 확인)

확인한 내용
- 무료로 쓸 수 있는 경우: 개인(individual), 직원 3명 이하의 영리 조직(for-profit organization with up to 3 employees), 비영리·비영업 조직(non-profit or not-for-profit organization), 상업 배포 없이 평가 중인 경우.
- 무료 라이선스에서도 영상·이미지를 만드는 목적의 비상업적·상업적 사용이 허용됩니다.
- 직원이 4명 이상인 영리 조직은 유료 Company License가 필요합니다. 확인 시점에 remotion.pro 페이지에 표기된 요금 구조는 다음과 같습니다: Automators 렌더당 $0.01(월 최소 $100), Creators 좌석당 월 $25, Enterprise는 월 $500부터. 요금은 변경될 수 있으므로 해당 페이지에서 다시 확인합니다.
- 금지: Remotion 코드를 복사·수정해 자신의 파생 제품을 판매·대여·라이선스·재라이선스·서브라이선스하는 목적의 사용.
- 미확인: "직원"의 정의(계약직·프리랜서 포함 여부 등). 원문 LICENSE.md와 Remotion FAQ에서 확인해야 합니다.

- 2026-10-25 원문 문구: 무료 라이선스 대상은 "an individual", "a for-profit organization with up to 3 employees", "a non-profit or not-for-profit organization", "evaluating whether Remotion is a good fit, and are not yet using it in a commercial way". 원문에는 "In Remotion 5.0, the license will slightly change."라는 예고가 있습니다. 엔진은 4.0.529로 고정돼 있습니다.

이 저장소와의 관계
- 이 저장소는 Remotion 소스 코드를 포함하거나 재배포하지 않습니다. `engines/remotion/`에는 Remotion을 쓰는 이 저장소의 코드(MIT)와 `package.json`·`package-lock.json`(버전 고정)만 있습니다.
- 사용자가 엔진 폴더를 작업 폴더로 복사한 뒤 `npm ci`로 Remotion을 직접 설치합니다. 본인 또는 소속 조직이 무료 대상인지 스스로 확인한 뒤 사용합니다.
- 소속 조직의 직원이 4명 이상인 영리 조직이면 영상 제작 전에 Company License를 구매해야 합니다. 이 조건이 맞지 않으면 HyperFrames 엔진을 씁니다(1-2장).

#### 1-2. HyperFrames와 GSAP (HTML 엔진)

출처
- https://github.com/heygen-com/hyperframes/blob/main/LICENSE (2026-10-25 원문 확인: Apache License, Version 2.0, 저작권 HeyGen, Inc.)
- npm `hyperframes` 0.8.143의 `license` 필드: `Apache-2.0`
- npm `gsap` 3.14.2의 `license` 필드: "Standard 'no charge' license: https://gsap.com/standard-license"
- https://gsap.com/standard-license (2026-10-25 조회. 페이지에는 "GSAP is now free for everyone, thanks to Webflow's support!"만 보였고 조항 전문은 확인하지 못함)

확인한 내용
- HyperFrames는 Apache-2.0입니다. 회사 규모에 따른 조건이 없습니다. 재배포할 때는 라이선스 사본과 고지를 함께 둡니다(이 저장소는 재배포하지 않고 npm으로 설치합니다).
- GSAP 3.14.2의 README에는 "the entire GSAP toolset is FREE, even for commercial use"라고 적혀 있습니다. 표준 무료 라이선스의 제한 조항(예: 경쟁 제품 관련)은 미확인입니다. 상업 공개 전에 위 URL에서 원문을 확인합니다.

#### 1-2-1. Three.js (홈페이지 템플릿)

- `templates/homepage-intro.html`이 `three@0.170.0`을 jsDelivr에서 불러옵니다. npm `license` 필드: MIT (2026-10-25 확인). 저장소에는 Three.js 파일을 넣지 않았습니다.

#### 1-3. 글꼴

| 글꼴 | 패키지(고정 버전) | 라이선스 | 확인 |
|---|---|---|---|
| Pretendard | `pretendard` 1.3.9 | SIL Open Font License 1.1 | 패키지 `license` 필드와 동봉 LICENSE (2026-10-25) |
| 나눔명조 | `@fontsource/nanum-myeongjo` 5.3.0 | SIL Open Font License 1.1 | 패키지 `license` 필드 (2026-10-25) |
| JetBrains Mono | `@fontsource/jetbrains-mono` 5.3.0 | SIL Open Font License 1.1 | 패키지 `license` 필드 (2026-10-25) |

- 글꼴 파일은 저장소에 커밋하지 않고 `npm ci`로 받습니다. OFL은 글꼴을 영상에 쓰는 것을 허용하고, 글꼴 파일 자체를 단독으로 판매하는 것을 금지합니다.

#### 2. 음악·목소리 도구의 무료 플랜과 상업 이용

| 도구 | 무료 플랜 내용 | 상업 이용 | 유료 플랜이 필요한 상황 | 출처 |
|---|---|---|---|---|
| ElevenLabs | 월 10,000 크레딧 | 가격 페이지에서 "Commercial License"가 Starter($6/월)부터 표기되고 무료 플랜에는 포함되지 않음 (요약 확인) | 무료 플랜으로 만든 음성이 들어간 영상을 상업적으로 공개할 때 | https://elevenlabs.io/pricing |
| Suno | 하루 50 크레딧 | 무료 플랜: "non-commercial purposes"만 허용, 곡의 소유권은 Suno에 있음. Pro·Premier: 구독자가 곡을 소유하며 상업 권리 포함 (요약 확인) | 음악이 들어간 영상을 광고·수익 채널 등 상업적으로 공개할 때 | https://suno.com/pricing , https://help.suno.com/en/articles/2746945 |
| Fish Audio | 월 8,000 크레딧 | 가격 페이지의 기능 표에는 무료 플랜에 "Commercial use"가 있는 것으로 보이나, FAQ에는 "Free plan users can only use generated content for personal, non-commercial projects"라고 되어 있어 문구가 서로 다름. FAQ 기준으로 비상업용으로 취급하는 것이 안전. Premium은 "verified voices (that you own)"에 한해 상업 목적 사용 가능으로 표기 (요약 확인) | 목소리가 들어간 영상을 상업적으로 공개할 때. API는 Premium 전용으로 표기됨 | https://fish.audio/plan/ |

추가 확인 사항
- Suno 도움말에는 "100% AI로 만든 음악은 사람이 가사나 음악을 쓰지 않았으므로 저작권 보호 대상이 아닐 수 있다"는 취지의 설명이 있습니다. 이는 플랜과 관계없이 적용되는 주의 사항으로 표기되어 있습니다. (요약 확인)
- 무료 플랜으로 만든 파일을 나중에 유료 플랜으로 올렸을 때 그 파일의 이용 조건이 소급되는지: **미확인**. 상업 공개용 음원·음성은 유료 플랜 가입 후 다시 생성하는 것을 권장합니다.
- ElevenLabs·Fish Audio·Suno의 이용약관(Terms of Service) 원문 전체, 금지 콘텐츠 정책, 음성 복제 관련 조건: **미확인**. 특히 음성 복제는 본인 또는 사용 허락을 받은 사람의 목소리만 사용합니다.
- 월/일 크레딧 수치와 가격은 확인 날짜 기준이며 변경될 수 있습니다.

#### 3. 이미지·영상 생성 도구 (Grok Imagine, ChatGPT)

##### Grok Imagine (SuperGrok)
출처: https://x.ai/legal/terms-of-service (요약 확인)

확인한 내용
- 약관 요약: 사용자는 Input과 Output에 대한 소유권을 보유하되 "법이 허용하는 범위에서, 사용자와 회사 사이에서"로 한정됨.
- 상업 이용: 출력물을 상업적으로 이용할 수 있으나, 약관 요약에는 "permission을 받고 Brand Guidelines에 따라 서비스로 생성했음을 표기(attribute)"해야 한다는 취지의 문구가 있었음. 이 조건이 개인 구독자(SuperGrok)에게 어떻게 적용되는지는 **미확인**입니다. 원문과 Brand Guidelines를 직접 확인합니다.
- 회사는 사용자 콘텐츠를 제품 개선과 모델 학습 등에 사용할 수 있는 광범위한 권리를 가지며, 로그인한 사용자는 학습 사용 여부를 설정에서 선택할 수 있다고 표기됨.
- 허용 가능 사용 정책(Acceptable Use Policy)에 위반되는 콘텐츠는 생성할 수 없음. 실존 인물, 미성년자 등에 대한 구체 규정은 별도 정책에 있으며 **미확인**.
- 구독 결제는 자동 갱신되고 이미 낸 금액은 법이 요구하는 경우를 제외하고 환불되지 않는다고 표기됨.
- SuperGrok 구독과 xAI API 결제가 별개 상품인지, 플랜별 해상도(720p/480p)·클립 길이 제한: **미확인**. 구독 화면에서 확인합니다.

##### ChatGPT 이미지 생성 (OpenAI)
출처: https://openai.com/policies/row-terms-of-use/ (요약 확인. 이 URL은 미국·EU 외 지역용 약관 문서이며, 한국 사용자에게 적용되는 약관 문서 지정은 **미확인**)

확인한 내용
- 사용자는 Input에 대한 권리를 유지하고 Output을 소유하며, OpenAI는 Output에 대해 가진 권리가 있다면 사용자에게 양도한다고 표기됨.
- 유의점 1: Output은 고유하지 않을 수 있고, 다른 사용자가 유사한 Output을 받을 수 있으며 양도는 다른 사용자의 Output에는 미치지 않음.
- 유의점 2: 사람이 만들지 않은 Output을 사람이 만든 것처럼 표시하는 것은 금지됨. (영상 공개 시 AI 생성 사실을 숨기지 않는 것이 안전합니다.)
- 유의점 3: OpenAI와 경쟁하는 모델을 개발하는 데 Output을 쓰는 것은 금지됨.
- 유의점 4: Output의 정확성과 용도 적합성은 사용자가 평가해야 함.
- 이미지 생성에 특화된 콘텐츠 정책(실존 인물, 저작물 캐릭터 등)의 세부 내용: **미확인**.

공통 주의
- 생성한 이미지·영상이 제3자의 저작물, 상표, 실존 인물과 닮은 경우의 책임은 사용자에게 있습니다.
- AI가 만든 결과물에 한국을 포함한 각 국가의 저작권이 인정되는지는 **미확인**입니다.
- 광고·수익 채널에 공개하는 경우 각 플랫폼의 AI 생성물 표시 규정도 따로 확인해야 합니다 (이 문서에서는 **미확인**).

#### 4. 책임과 면책

- 이 저장소로 만든 이미지·영상·음악·목소리의 이용, 공개, 판매에 대한 책임은 모두 사용자에게 있습니다.
- 이 저장소의 저작권자는 외부 도구의 약관 변경, 서비스 중단, 생성물의 권리 문제로 발생한 손해에 책임지지 않습니다. (LICENSE의 "AS IS" 조항 포함)
- 이 문서는 법률 자문이 아닙니다. 상업 공개, 광고, 판매 전에 각 서비스의 공식 약관을 직접 읽고, 필요하면 변호사 등 전문가와 상담합니다.

#### 5. 확인하지 못한 항목 (정리)

1. Remotion 공식 license 페이지(remotion.dev/docs/license) 본문, "직원"의 정의
2. 무료 플랜 산출물이 유료 전환 후 소급되는지 (ElevenLabs, Suno, Fish Audio)
3. ElevenLabs·Suno·Fish Audio 이용약관 원문 전체와 음성 복제 조건
4. Grok Imagine 출력물 상업 이용 시 허락·표기 조건의 개인 구독자 적용 여부, AUP 세부, 플랜별 해상도·길이 제한
5. ChatGPT 한국 사용자 적용 약관과 이미지 생성 콘텐츠 정책 세부
6. 각 국가의 AI 생성물 저작권 인정 여부, 영상 플랫폼의 AI 생성물 표시 규정

### reference `skills/motion-video-production/references/pitfalls.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/pitfalls.md

### 자주 나는 실수

하네스 검사가 없고 `gotchas.md`에도 없는 실수만 모았습니다. 사람이 직접 확인합니다.

#### 기획
- 시간대가 거꾸로 가거나 장소가 갑자기 바뀌면 이야기가 끊깁니다. 장면 점검표(`templates/SCENE_AUDIT.md`)의 "시간·장소 점프" 항목으로 직전 컷과의 연결을 확인합니다.
- 화면 안에 읽히는 글자·로고를 넣지 않기로 했다면, 자막과 타이틀은 Remotion 쪽에서만 올립니다.
- 욱일기를 연상시키는 방사형 빛줄기와 붉은 원형 해 구도는 피합니다. 공개 전에 노을·일출 장면을 따로 확인합니다.

#### 조립·측정
- ffmpeg의 `loudnorm` 요약에서 파일의 라우드니스는 "Input Integrated" 줄입니다.

#### 엔진 (Remotion, HyperFrames)
- **매끄러운 페이지 전환도 bare입니다.** 아무것도 살아남지 않는 아이리스는 carry 0.00(FAIL)으로 잽니다. 두 레이어 위에 요소 하나를 두고 그 구간에서 움직이거나 키운 뒤 `pipeline/probe.mjs`를 돌립니다.
- **선언한 상자는 어긋납니다.** `track.ts`의 글자 상자는 스틸에서 잰 잉크 상자입니다. 글꼴이나 크기를 바꾸면 다시 잽니다. 화면과 `track.ts`가 같은 `scene(t)`를 읽게 만들어야 위치가 서로 어긋나지 않습니다.
- **경계 0개는 1.00이 아닙니다.** probe는 비트 시트보다 경계를 적게 찾으면 WARN을 냅니다. 몰아치기 안의 경계는 점수에서 빠지므로 몰아치기가 많은 작품은 WARN이 정상입니다.
- **흔들기는 페이지 배경을 드러냅니다.** 잘라 내는 틀을 흔들면 가장자리가 움직입니다. 고정된 `overflow: hidden` 틀 안의 안쪽 레이어만 흔들고, 최종본의 첫·중간·마지막 프레임 가장자리를 직접 확인합니다. `verify.sh`의 LOOK 이미지만으로 모든 프레임을 확인했다고 보고하지 않습니다.
- **글꼴은 고정 버전 npm 패키지에서만** 불러오고, 첫 프레임 전에 다 불러올 때까지 기다립니다(`delayRender`, `document.fonts.load`). 헤드리스 브라우저에는 시스템 글꼴이 없을 수 있습니다. 한글 웹폰트가 unicode-range로 나뉘어 있으면 화면에 나올 글자로 직접 불러옵니다(`productions/wordcut/fonts.ts`).
- **결정성 확인**: 같은 컴포지션을 두 번 렌더해 `framemd5`를 비교합니다.

#### 키잉과 플레이트
- 영상 모델이 만든 소품은 있는 프레임 구간만 가립니다. 캐릭터가 그 소품을 잡기 직전에 가림을 풀면 "집어 드는" 것처럼 보입니다.
- 비트마다 영상 시각 → 클립 시각을 계산해서, 동작의 타격(도장이 찍히는 순간)이 박에 오게 클립 시각을 풉니다.

#### 측정
- yuv420p 영상은 1px로 자르기 전에 `format=rgb24`가 필요합니다.
- `node --test <폴더>`는 실패합니다. 파일 경로를 직접 넘기고, 넘긴 파일이 모두 있는지 먼저 확인합니다. 통과 개수(`# pass`)를 봅니다.
- 무거운 렌더는 기기당 한 번에 하나만 돌리고, 시간과 부하를 함께 적습니다.
- fps가 다른 영상의 움직임은 프레임당 값으로 비교하면 틀립니다. `ref-analyze.py`는 1/30초당으로 환산합니다.
- Python 3.14에서 numpy 2.2.x는 같은 프레임을 매번 다른 값으로 읽었습니다. `requirements-ref.txt`의 버전을 씁니다.

#### 오디오
- zsh에서 `"$var[$i]"`는 배열 첨자입니다. ffmpeg 필터 그래프는 셸 문자열 대신 Node나 Python에서 만듭니다. zsh는 변수 안의 명령을 단어로 나누지 않으므로 `$CMD args` 대신 함수를 씁니다.

### reference `skills/motion-video-production/references/providers.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/providers.md

### 도구별 사용 메모

도구의 화면과 명령은 자주 바뀝니다. 아래는 사용 방식의 일반 원칙이고, 구체 옵션은 각 도구의 현재 문서를 확인합니다. 로그인·결제·키 입력은 사용자가 직접 하며 에이전트가 대신하지 않습니다.

#### 이미지: 캐릭터 시트와 키프레임
- ChatGPT 웹 또는 Grok Imagine 이미지 생성으로 만듭니다.
- 웹에서 만든 이미지는 다운로드 버튼으로 직접 저장합니다.
- 캐릭터 시트 프롬프트 틀:
  > 캐릭터 1명의 포즈 시트, 16:9, 정면·측면·뒷면과 표정 6종을 한 장에, 배경은 단색, 글자·라벨 없음. 캐릭터(모든 칸에서 동일): <외형 고정문>.
- 키프레임 프롬프트 틀: `<외형 고정문> + <장면의 시간대·장소·행동 1개·카메라 구도>`.
- 화면 안에 읽히는 글자, 로고, 제품 화면을 넣지 않기로 했다면 프롬프트에 "화면에는 추상적인 빛만 표시, 글자 없음"을 넣습니다.

#### 영상: 키프레임 -> 클립
- 시작 화면(first frame)에 키프레임을, 참조 이미지에 캐릭터 시트를 넣습니다.
- 클립 길이는 3~6초, 해상도는 플랜에서 허용하는 최대값으로 지정합니다.
- 프롬프트는 "카메라 고정 또는 단순한 카메라 이동 + 행동 1개 + 끝 상태"의 형태로 씁니다.
- 초록 배경으로 생성할 때: "perfectly flat green background, nothing left on the ground"를 넣습니다. 영상 모델이 바닥에 소품을 만들어 내는 경우가 있어 `key-plate.sh`의 마스크 옵션으로 해당 프레임 구간만 지웁니다.
- 여러 클립을 병렬로 생성할 때는 한 번에 소수(3~5개)씩 돌리고, 결과는 모두 `clipsheet.sh`로 검수합니다.

#### 음악
- Suno 등 음악 생성 도구에서 시안을 여러 개 만들고, 곡의 드롭 위치와 BPM을 확인한 뒤 `beat-grid.md`의 방식으로 격자에 조립합니다.
- 생성 도구의 BPM 표기는 실제와 다를 수 있으므로 `beat-grid.md` 조립 규칙 5의 방법으로 재서 확정합니다.
- 상업 공개용은 유료 플랜에서 생성한 파일을 씁니다. (`references/licensing.md`)

#### 목소리
- ElevenLabs, Fish Audio 등에서 음성 1개를 선택하고 ID를 `voices.json`(또는 `.env`가 아닌 프로젝트 설정 파일)에 기록합니다.
- 숫자와 고유명사는 읽히는 대로(한글 표기) 적고 자막에는 원래 표기를 씁니다.
- 합성 후 whisper로 받아쓰기해 대본과 비교하고, 틀린 줄만 다시 생성합니다. 크레딧이 소모되므로 이미 생성된 파일은 다시 생성하지 않습니다.
- 유명인·정치인·저작물 캐릭터의 복제 음성은 사용하지 않습니다.
- 무료 플랜에서 API로 쓸 수 없는 음성이 있을 수 있습니다. 이 경우 기본 제공 음성을 쓰거나 웹에서 생성합니다.

#### 받아쓰기 (검수용)
- `pip install openai-whisper` 후 `whisper <wav> --model small --language ko`.
- 모델 파일은 수백 MB이므로 다운로드 전에 사용자에게 알립니다.
- 단어 단위 시간이 필요하면 `--word_timestamps True --output_format json`을 씁니다.

#### 목소리 자동화: composio CLI (`engines/remotion/pipeline/vo.mjs`)
- 계정 확인: `composio link elevenlabs --list`, `composio link fish_audio --list`. ACTIVE가 없으면 `composio link <toolkit>`으로 사용자가 직접 연결합니다.
- `vo.mjs`는 실행할 때 계정을 고릅니다. ACTIVE 연결이 하나면 그것을, 여러 개면 `voices.json`의 `"account"`나 환경 변수 `COMPOSIO_ACCOUNT_ELEVENLABS`, `COMPOSIO_ACCOUNT_FISH`를 씁니다. 저장소에는 계정을 적지 않습니다.
- `productions/<id>/vo/script.json`(`id, who, text, caption`)과 `voices.json`을 채우고 `node pipeline/vo.mjs productions/<id>/vo`를 돌립니다. 없는 줄만 생성합니다. 호출마다 크레딧이 들므로 실행 전에 사용자에게 알립니다.
- **ElevenLabs**(`ELEVENLABS_TEXT_TO_SPEECH`, 모델 `eleven_v3`): 무료 플랜은 API로 라이브러리 음성을 쓸 수 없습니다("paid_plan_required"). 기본 제공 음성을 씁니다. 실존 인물의 복제처럼 보이는 음성은 고르지 않습니다.
- **Fish Audio**(`FISH_AUDIO_LIST_VOICE_MODELS`, `FISH_AUDIO_SYNTHESIZE_SPEECH`): 캐릭터 목소리에 좋습니다. 유명인·정치인·아이돌·저작물 캐릭터의 복제는 고르지 않습니다.
- 큰 응답은 `{outputFilePath}` 파일로 옵니다(`vo.mjs`가 읽습니다).
- 받은 줄은 `node pipeline/vo-assemble.mjs <vo폴더> <초> <cues.json>`으로 다듬고, 라우드니스를 맞추고, 시각에 배치해 `vo_track.wav` 하나로 만듭니다.
- 고유명사가 가장 잘 틀립니다. 소리 나는 대로 적고, 받아쓰기로 확인하고, 다른 시드로 다시 받거나 좋은 테이크에서 그 구절만 잘라 붙입니다.

#### 초록 배경 캐릭터 애니메이션: Grok CLI
- `reference_to_video`에 `first_frame`(16:9 초록 배경 포즈 한 장)과 `images`(포즈 시트)를 함께 넣으면 생김새가 유지됩니다. 해상도는 720p로 지정합니다(기본값은 480p). 약 24fps가 나옵니다.
- 프롬프트에 "perfectly flat, evenly lit chroma-key green background with a locked-off static camera", "the character stays fully in frame; nothing is left on the ground"를 넣습니다.
- 마지막 장면은 이전 클립의 마지막 프레임(`ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 end.png`)을 `first_frame`으로 다시 생성합니다.

#### 음악 워커
- 기본 스코어는 `node pipeline/score.mjs productions/<id>`입니다. 더 공들인 음악은 `templates/MUSIC_BRIEF.md`를 채워 코딩 에이전트에게 맡기고, 결과의 샘플 수·라우드니스·피크·타격 시각을 직접 다시 잽니다. 워커의 종료 코드 0만으로 성공이라고 보지 않고 로그 끝을 읽습니다.

### reference `skills/motion-video-production/references/reference-analysis.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/reference-analysis.md

### 레퍼런스 분석 (OpenCV)

"이 영상처럼 만들어 주세요"라는 요청은 보통 질감보다 움직임과 편집 때문에 나옵니다. 그런데 눈으로 본 인상은 숫자로 옮기지 않으면 계획에 들어가지 않고, 렌더가 맞았는지도 판정할 수 없습니다. 이 단계는 레퍼런스 영상을 OpenCV로 분해해 숫자로 남기고, 계획·타이밍·질감이 그 숫자를 인용하게 만듭니다. 렌더가 끝나면 같은 도구로 렌더를 재서 목표와 비교합니다.

![레퍼런스 분석 파이프라인](assets/ref-pipeline.png)

#### 실행

```bash
python3 -m venv .venv-ref
.venv-ref/bin/pip install -r "$SKILL_ROOT/scripts/requirements-ref.txt"
mkdir -p "$PROJECT_ROOT/ref" "$PROJECT_ROOT/qa"
.venv-ref/bin/python -I "$SKILL_ROOT/scripts/ref-analyze.py" reference.mp4 \
  -o "$PROJECT_ROOT/ref/analysis.json" --targets "$PROJECT_ROOT/ref/targets.json"
cp "$SKILL_ROOT/templates/ANALYSIS.md" "$PROJECT_ROOT/ref/ANALYSIS.md"   # 숫자를 옮기고 뜻을 채운다
python3 "$SKILL_ROOT/harness/gate.py" ref "$PROJECT_ROOT"
```

- 의존성은 `requirements-ref.txt`에 정확한 버전으로 고정돼 있습니다. 2026-10-24에 Python 3.14에서 확인했습니다. numpy 2.2.x는 Python 3.14에서 같은 프레임을 매번 다른 값으로 읽었습니다(지원하지 않는 조합). 버전을 바꾸면 같은 영상을 두 번 분석해 값이 같은지 먼저 봅니다.
- `-I`는 현재 폴더의 파이썬 파일을 불러오지 않게 합니다. 받은 영상 옆에서 실행해도 안전합니다.
- 36초짜리 540x960 영상 하나에 노트북에서 약 1분 걸립니다.
- 레퍼런스 영상과 그 프레임은 저장소에 커밋하지 않습니다. `ref/`에는 숫자(`analysis.json`, `targets.json`, `ANALYSIS.md`)만 둡니다.

#### 렌더 후 비교

```bash
.venv-ref/bin/python -I "$SKILL_ROOT/scripts/ref-analyze.py" "$PROJECT_ROOT/out/final.mp4" -o "$PROJECT_ROOT/qa/render-analysis.json"
python3 "$SKILL_ROOT/harness/gate.py" ref "$PROJECT_ROOT"
```

게이트는 `targets.json`의 지표마다 `목표, 값, 몇 % 차이, 허용 범위`를 한 줄씩 적고, 하나라도 허용 범위를 벗어나면 종료 코드 1로 끝납니다. 렌더 분석이 최종본보다 오래됐으면 비교하지 않고 막습니다. 게이트는 완성된 mp4만 재기 때문에 Remotion, HyperFrames, 손 편집 어느 쪽으로 만들었든 같은 방식으로 동작합니다. 허용 오차를 한꺼번에 넓히거나 좁히려면 `GATE_REF_TOL_SCALE`을 씁니다. 지표별로 바꾸려면 `targets.json`을 고치고 `ANALYSIS.md`에 이유를 적습니다. `tol`은 목표 대비 비율이고, 목표가 0인 지표에서만 절대 차이로 읽습니다.

#### 지표

모든 프레임은 짧은 변을 540px로 줄인 뒤 잽니다. 크기가 다른 영상끼리 비교하려는 것입니다. 움직임 지표(프레임 간 차이, 흐름)는 1/30초당 값으로 바꿔 적습니다. 그래서 54fps 레퍼런스와 30fps 렌더를 그대로 비교할 수 있습니다. 같은 애니메이션을 60fps(Remotion)와 30fps(HyperFrames)로 렌더해 확인했고, 12개 지표가 모두 허용 범위 안이었습니다(흐름 −17%, 블러 +50%로 허용 한계, 2px과 3px의 한 칸 차이, 나머지 ±3% 이내). 기준값(정지 판정, 컷 판정)과 단위는 `analysis.json`의 `thresholds`, `units`에 함께 기록됩니다.

##### 편집 리듬

| 지표 | 쉬운 말 | 재는 방법 | 다르면 고칠 것 |
|---|---|---|---|
| `edit.cuts`, `cutCount`, `cutsPerMin` | 화면이 통째로 바뀐 시각 | 앞 프레임과의 HSV 히스토그램 상관(`cv2.calcHist`, `cv2.compareHist` CORREL)이 0.6 아래이거나 평균 밝기 차(`cv2.absdiff`)가 25를 넘는 프레임. 0.1초 안에 이어진 것은 하나로 합칩니다 | 컷이 적으면 장을 더 쪼개고, 몰아치는 구간(짧은 컷이 이어지는 곳)을 만듭니다 |
| `edit.shotMeanS`, `shotCV` | 컷 하나의 평균 길이와 길이가 얼마나 들쭉날쭉한지 | 컷 사이 간격의 평균, 표준편차 ÷ 평균 | CV가 낮으면 모든 컷 길이가 비슷한 슬라이드쇼입니다. 짧은 컷과 긴 홀드를 섞습니다 |
| `edit.stillShare` | 거의 안 움직이는 프레임의 비율 | 앞 프레임과의 평균 밝기 차(1/30초당)가 1.0 미만인 프레임 수 ÷ 전체 | 정지 프레임이 너무 많으면 홀드를 줄이거나 홀드 중에도 천천히 미는 움직임을 넣습니다. 너무 적으면 읽을 시간을 줍니다 |
| `edit.holds`, `holdMeanS`, `holdLongestS` | 0.25초 이상 이어진 정지 구간 | 정지 프레임이 이어진 길이 | 홀드가 레퍼런스보다 길면 줄이고, 가장 긴 홀드는 핵심 문장 하나에만 씁니다 |
| `edit.meanDiff` | 화면이 얼마나 바뀌는지의 평균 | `cv2.absdiff` 평균(0-255), 1/30초당으로 환산 | 낮으면 전체가 느리게 느껴집니다. 전환을 빠르게 하거나 화면 안의 움직임을 늘립니다 |

##### 움직임

| 지표 | 쉬운 말 | 재는 방법 | 다르면 고칠 것 |
|---|---|---|---|
| `motion.meanFlow`, `p90Flow` | 화면 속 물체가 1/30초에 몇 px 움직이는지 | Farneback 광학 흐름(`cv2.calcOpticalFlowFarneback`)의 크기 평균. 짧은 변 270px에서 재고 540px, 1/30초 기준으로 환산합니다 | 낮으면 카메라 이동과 요소 이동을 키웁니다 |
| `motion.dominantDir` | 주로 어느 방향으로 움직이는지 (0 = 오른쪽, 90 = 아래, 180 = 왼쪽, 270 = 위) | 흐름 크기로 가중한 방향 히스토그램(45도 칸 8개)의 최빈값 | 레퍼런스가 한 방향으로 흐르면 전환 방향을 맞춥니다 |
| `motion.transitions`, `transitionPeakMean`, `transitionMovingMeanS` | 컷 앞뒤 0.25초 동안 가장 빠른 움직임과 움직인 시간 | 컷 주변 흐름의 최댓값과, 흐름이 1/30초당 2px를 넘는 시간 | 전환 피크가 낮으면 휙 넘기는 카메라(whip)를 더 길고 빠르게 만듭니다. 컷이 움직임 없이 툭 바뀌면 이 값이 0에 가깝습니다 |
| `blur.alongPx`, `acrossPx`, `anisotropy` | 빠르게 움직이는 프레임에서 번짐의 길이와 방향성 | 흐름이 1/30초당 4px를 넘는 프레임의 고주파 밝기(밝기 - `cv2.blur` 9x9)에서, 움직임 방향과 그 수직 방향의 자기상관이 0.5 아래로 떨어지는 거리(px) | 레퍼런스보다 번짐이 짧으면 전환에 모션 블러를 넣습니다. 방향성이 1보다 크면 번짐이 움직임 방향으로 길다는 뜻입니다. 추정값이라 정밀 측정으로 쓰지 않습니다 |

##### 질감

| 지표 | 쉬운 말 | 재는 방법 | 다르면 고칠 것 |
|---|---|---|---|
| `dof.bands`, `look.sharpRatio` | 화면의 위아래와 가운데 중 어디가 선명한지(심도) | 위에서 아래로 5개 띠의 라플라시안 분산(`cv2.Laplacian`)을 가장 선명한 띠로 나눈 값. sharpRatio는 위아래 25% ÷ 가운데 50% | 가운데만 선명하고 위아래가 낮으면 얕은 심도입니다. 렌더가 전부 선명하면 위아래에 흐림을 넣습니다 |
| `look.rms` | 대비 | 밝기의 표준편차 ÷ 255 | 높으면 대비를 낮추고, 낮으면 올립니다 |
| `look.sat`, `look.chroma` | 채도와 색 농도 | HSV 방식 채도 평균, (최대 - 최소) ÷ 255 평균. 검정에 가까운 픽셀은 sat이 불안정해서 chroma를 함께 봅니다 | 색 농도를 렌즈·색 보정 값으로 맞춥니다 |
| `look.black` | 가장 어두운 부분이 얼마나 검은지 | 밝기 1번째 백분위수(0-255) | 높으면 검정이 떠 있는(물 빠진) 느낌입니다 |
| `look.grain`, `grain` | 필름 같은 입자감 | 가장 평평한 20% 8x8 블록에서 고주파(밝기 - 3x3 평균)의 크기 중앙값 | 렌더가 너무 깨끗하면 그레인을 더합니다. h264 인코딩이 미세한 그레인을 지우므로 인코딩한 뒤에 잽니다 |

#### 숫자가 말하지 않는 것

- 글자를 읽을 수 있는지, 타이포그래피가 장마다 바뀌는지, 캐릭터가 변형됐는지는 숫자로 잡히지 않습니다. 컨택트 시트를 직접 봅니다.
- 컷 검출은 히스토그램과 밝기 차로 하므로, 색이 같은 장끼리 밀려 들어오는 전환은 컷으로 안 잡힐 수 있습니다. `ANALYSIS.md`에 눈으로 센 장면 수를 함께 적습니다.
- 컷은 한 프레임에서 일어나므로 컷 판정(평균 밝기 차 25)은 fps로 환산하지 않습니다. fps가 아주 낮은 영상에서는 빠른 움직임이 컷으로 잡힐 수 있습니다.

#### 실제 예시: 36초 9:16 레퍼런스와 첫 렌더

단어 하나를 여러 장면이 차례로 넘겨받는 36초짜리 9:16 레퍼런스(540x960, 약 54fps)와, 같은 형식으로 만든 25초짜리 첫 렌더(1080x1920, 30fps)를 같은 명령으로 분석했습니다. 2026-10-25 측정입니다.

| 지표 | 레퍼런스 | 첫 렌더 | 읽은 것 |
|---|---|---|---|
| 컷 수 / 분당 컷 | 51 / 84.1 | 14 / 33.6 | 장이 바뀌는 빈도가 절반 이하입니다 |
| 평균 컷 길이 / CV | 0.70초 / 4.81 | 1.67초 / 2.13 | 레퍼런스는 0.11~0.13초 컷이 몰아친 뒤 긴 홀드로 갑니다 |
| 정지 프레임 비율 | 62.0% | 73.3% | 렌더가 더 오래 멈춰 있습니다 |
| 평균 홀드 / 가장 긴 홀드 | 0.94초 / 4.7초 | 1.39초 / 4.6초 | 렌더의 홀드가 평균 0.45초 깁니다 |
| 평균 화면 변화 (1/30초당) | 10.8 | 3.6 | 렌더가 전체적으로 3분의 1만 바뀝니다 |
| 평균 흐름 / 상위 10% (1/30초당) | 2.96 / 9.53 px | 0.74 / 2.39 px | 화면 속 움직임이 4분의 1입니다 |
| 전환 피크 흐름 / 움직인 시간 | 43.2 px / 0.27초 | 12.5 px / 0.20초 | 휙 넘기는 전환이 레퍼런스의 3분의 1 속도입니다 |
| 블러 길이 (움직임 방향 / 수직) | 3 / 2 px (방향성 1.5) | 2 / 2 px (1.0) | 렌더 전환에는 방향성 있는 번짐이 없습니다 |
| 심도 띠 (위→아래) | 0.31 0.63 0.97 0.21 0.25 | 0.23 0.39 0.97 0.45 0.13 | 둘 다 가운데가 선명합니다 |
| 대비 / 색 농도 / 검정 / 그레인 | 0.144 / 0.061 / 64.5 / 0.073 | 0.162 / 0.054 / 52.3 / 0.071 | 질감은 가깝습니다. 그레인은 거의 같습니다 |

이 숫자로 고칠 순서가 정해집니다. 질감 숫자를 더 맞추는 것보다 (1) 컷을 늘리고 짧은 컷이 몰아치는 구간을 만들고, (2) 전환의 휙 넘김을 빠르게 하고 움직임 방향으로 블러를 넣고, (3) 홀드 사이에도 천천히 미는 움직임을 넣는 것이 먼저입니다. 첫 렌더는 정지 프레임 질감 숫자만 맞춘 상태였고, 움직임과 편집 숫자는 아무도 재지 않았습니다.

### reference `skills/motion-video-production/references/verification.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/references/verification.md

### 완성본 검증

`verify.sh`는 기존 단계 게이트를 대체하지 않습니다. `gate.py`의 미디어 검사에 엔진 검사와 눈 검수용 이미지를 한 표로 모읍니다. `final` 게이트는 여전히 실제 검수 기록과 그 기록이 최종본보다 새것인지 확인합니다.

#### 실행

산출물 폴더의 `edit.json`을 기준으로 검사합니다. 엔진 종류는 상관없습니다.

```bash
bash "$SKILL_ROOT/scripts/verify.sh" "$PROJECT_ROOT/out/final.mp4" --project "$PROJECT_ROOT"
### 표의 LOOK 이미지를 실제로 보고 qa/review.md에 기록한 뒤:
python3 "$SKILL_ROOT/harness/gate.py" final "$PROJECT_ROOT"
```

Remotion 엔진을 복사한 폴더에서도 실행할 수 있습니다. 공유 게이트를 찾도록 설치된 스킬 경로를 넘깁니다.

```bash
npm run verify -- --production productions/carry-demo --video renders/carry-demo/final.mp4 --skill-root "$SKILL_ROOT"
```

기존 `PRODUCTION=productions/<id> bash "$SKILL_ROOT/scripts/verify.sh" <mp4>` 호출도 유지됩니다. `--project`와 `--production`이 함께 있으면 미디어의 기대값은 `edit.json`, carry는 작품의 `track.ts`를 씁니다. 둘 다 없으면 프레임 수는 스트림 헤더와만 비교하고, 목표 해상도·fps 비교는 SKIP입니다. 헤더와 맞는 짧은 파일도 있을 수 있으므로 납품에는 외부 기대값을 넘깁니다.

#### 표 읽기

| 순서 | 검사 | 기준과 모드 |
|---|---|---|
| 0 | 엔진 단위 테스트 | 기존 테스트와 합성 타임라인 테스트. enforce |
| 1 | carry, 타임라인 | carry는 enforce. 2초 미만 간격의 오버레이는 다음 것이 불투명해질 때까지 유지, 카드 9초 이하, 원본 일시정지와 카드 연장 중첩 금지, 챕터 브리지 3.5초 이상은 observe |
| 2 | 컨테이너 | 기존 게이트의 프레임 수, 오디오 스트림, 해상도, fps, A/V 길이. enforce. 새 명목·평균 프레임률 비교는 observe |
| 3 | 음량 | 기존 게이트의 −14 ±1.5 LUFS, true peak ≤ −1 dBTP. enforce. `GATE_LUFS`, `GATE_LUFS_TOL`, `GATE_TP_MAX`로 변경 |
| 4 | 이음새 그림 | 원본과 너무 닮은 프레임(344×216 회색조 PSNR > 18 dB)을 찾음. observe |
| 5 | LOOK | 최대 60칸 컨택트 시트, 마지막 프레임. 사람이 볼 경로이며 PASS가 아님 |

`engines/remotion/pipeline/verify-limits.json`에 새 검사의 모드·기준이 있습니다. 새 검사는 observe에서 시작합니다. 실제 프로젝트에서 오탐을 확인하고 보정한 뒤 enforce로 바꿉니다. 기존 음량 기준은 이식 때문에 바꾸지 않았고, 수치와 계산은 계속 `harness/gate.py` 한 곳에 있습니다.

- PASS: 해당 기계 검사 통과. WARN: 관찰 모드의 실패 또는 참고 경고. SKIP: 입력·기대값이 없어 검사하지 못함. LOOK: 사람이 확인할 자료.
- enforce 실패는 종료 코드 1, 잘못된 입력은 2입니다. 기본은 실패한 비용 단계까지만 실행합니다. `--all`은 실패해도 모든 단계를 실행합니다.
- 영상 옆 `qa/VERIFY.md`에 표, 명령, 커밋, 영상 수정 시각·크기를 씁니다. 다시 인코딩하면 다시 검사해야 합니다. 이 파일은 눈 검수 기록이 아닙니다.
- 같은 검사에서 세 번 고쳐도 실패하면 시도한 것과 남은 실패를 사용자에게 보고합니다.

#### 선택: 오버레이 계획과 원본 비교

`--plan <계획.json>`을 더하면 렌더 없이 타임라인을 검사합니다. 시간은 챕터의 **원본 초**입니다. `rows`는 실제 합성한 오버레이를 시작 시간순으로 적습니다. 자동으로 고쳐진 가상 계획으로 실제 편집을 통과시키지 않습니다.

```json
{
  "fps": 30, "fadeIn": 0.2, "fadeOut": 0.2,
  "chapters": [{
    "n": 1, "length": 12, "offset": 0, "bridgeAfter": 3.5, "pauses": [],
    "rows": [
      {"id": "title", "start": 0, "length": 4.7333, "clip": 4, "fadeIn": false, "fadeOut": false},
      {"id": "detail", "start": 4.5, "length": 4, "clip": 4, "fadeIn": true, "fadeOut": true}
    ]
  }]
}
```

`clip`은 움직이는 클립 길이, 그보다 긴 `length`는 마지막 프레임 유지입니다. `fadeIn`·`fadeOut`은 페이드 유무이고, 페이드 길이는 최상위 초 값입니다. `pauses`에는 `{"at": 5, "seconds": 2, "id": "card"}`처럼 원본을 멈춘 위치와 추가 길이를 적습니다. `offset`은 최종본에서 챕터가 시작하는 초, `bridgeAfter`는 챕터 뒤 브리지 길이입니다. 마지막 챕터처럼 브리지가 없으면 생략합니다.

또는 `rows` 대신 `items`에 `{"id": "title", "start": 0, "end": 4, "clip": 4}`를 넣어 배치·유지 결과를 계산할 수 있습니다(`end: null`이면 클립 길이). 이 방식은 합성기가 같은 `composed()` 결과를 사용하거나 실제 결과와 대조했을 때만 검증 근거가 됩니다. 기존 `edit.json`의 `cuts`와는 다른 오버레이 계약입니다.

`--src <원본.mp4>`까지 주면 한 챕터 계획에 한해 이음새 주변 0.8초를 원본과 비교합니다. 최종본과 원본은 같은 화면 크롭·속도여야 합니다. 추가 일시정지를 가로지르는 창은 시간 대응이 달라 건너뛰고 개수를 표시합니다. 이 검사는 이음새 표본 밖의 플래시를 보장하지 않습니다. 프레임률 비교도 명목·평균 값 비교이며 모든 타임스탬프를 검사하지는 않습니다.

#### 사람이 남겨야 하는 것

컨택트 시트와 마지막 프레임에서 겹침·잘린 글자·얼굴과 의상 변형을 보고, 컷 전후 영상과 오디오도 직접 재생합니다. 컷이 말의 내용에 맞는지, 음악이 자연스러운지는 이 표로 판정하지 않습니다. 실제로 본 뒤에만 `qa/review.md`에 `REVIEWED: <이름> <YYYY-MM-DD>`와 본 결과를 씁니다.

이 표는 렌더·유료 생성·받아쓰기를 실행하지 않습니다. 이전 `verify.sh`의 반복 체크섬·가장자리 RGB 출력과 자동 whisper 호출은 빠졌습니다. 움직임 중 반복 여부는 영상과 스트립으로, 대본 일치는 별도 받아쓰기로 확인합니다. 짧은 소스 숏 감지, 구간별 음악 균형, 렌더 결정성도 검사하지 않습니다.

### reference `skills/motion-video-production/templates/ANALYSIS.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/ANALYSIS.md

### 레퍼런스 분석

`ref/analysis.json`의 숫자를 옮겨 적고, 그 숫자가 이번 작품의 계획을 어떻게 정하는지 적습니다.
꺾쇠로 감싼 빈칸이 하나라도 남아 있으면 `gate.py ref`가 막습니다. 지표의 뜻은 `references/reference-analysis.md`에 있습니다.

- 레퍼런스: <길이(초), 화면비, fps>
- 분석 명령: `python3 -I "$SKILL_ROOT/scripts/ref-analyze.py" ref/reference.mp4 -o ref/analysis.json --targets ref/targets.json`
- 레퍼런스 파일은 저장소에 커밋하지 않습니다. 숫자만 남깁니다.

#### 편집 리듬

| 지표 | 값 | 이번 작품에 주는 뜻 |
|---|---|---|
| 컷 수, 분당 컷 (`edit.cutCount`, `edit.cutsPerMin`) | <값> | <뜻> |
| 평균 컷 길이, 길이 변동 (`edit.shotMeanS`, `edit.shotCV`) | <값> | <뜻> |
| 정지 프레임 비율 (`edit.stillShare`) | <값> | <뜻> |
| 평균 홀드, 가장 긴 홀드 (`edit.holdMeanS`, `edit.holdLongestS`) | <값> | <뜻> |
| 프레임 간 평균 차이 (`edit.meanDiff`) | <값> | <뜻> |

#### 움직임

| 지표 | 값 | 이번 작품에 주는 뜻 |
|---|---|---|
| 평균 흐름, 상위 10% 흐름 (`motion.meanFlow`, `motion.p90Flow`) | <값> | <뜻> |
| 주된 방향 (`motion.dominantDir`) | <값> | <뜻> |
| 전환 피크 흐름, 전환이 움직이는 시간 (`motion.transitionPeakMean`, `motion.transitionMovingMeanS`) | <값> | <뜻> |
| 모션 블러 길이, 방향성 (`blur.alongPx`, `blur.anisotropy`) | <값> | <뜻> |

#### 질감

| 지표 | 값 | 이번 작품에 주는 뜻 |
|---|---|---|
| 심도 띠 (`dof.bands`, `look.sharpRatio`) | <값> | <뜻> |
| 대비, 색 농도, 검정 수준 (`look.rms`, `look.chroma`, `look.black`) | <값> | <뜻> |
| 그레인 (`look.grain`) | <값> | <뜻> |

#### 계획에 쓰는 목표

`ref/targets.json`의 지표와 허용 오차를 바꿨다면 무엇을 왜 바꿨는지 적습니다. 바꾸지 않았다면 "기본값 사용"이라고 적습니다.

- <목표 조정>

#### 따라 하지 않을 것

레퍼런스에서 가져오지 않을 것(로고, 문구, 인물, 특정 장면 구성)을 적습니다.

- <따라 하지 않을 것>

### reference `skills/motion-video-production/templates/BEATSHEET.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/BEATSHEET.md

### <작품 이름> <N>초 · 비트 시트 (`timing.ts`를 사람이 읽는 판)

`<엔진 폴더>/productions/<id>/BEATSHEET.md`로 복사합니다. 숫자는 `productions/<id>/timing.ts`에 있고, 이 파일은 그 숫자를 설명합니다. 레퍼런스가 있으면 `ref/ANALYSIS.md`의 숫자를 인용합니다.

템포: <BPM> BPM, 4/4. 1박 = <60/BPM>초. 길이 <N>초.
화면 1920x1080 @ <fps> = <N × fps> 프레임. 음악: 48kHz 스테레오 16비트 WAV, 정확히 <N × 48000> 샘플.
느낌: <한 줄. 예: "차분하고 따뜻한 제품 설명">.
문구 언어·말투: <예: 한국어 해요체, 한 문장이 다음 문장으로 이어짐>.

규칙
- 모든 비트는 템포의 박(또는 반박)에서 시작합니다. 경계의 움직임은 박을 가운데에 둡니다.
- **모든 경계는 carry를 적습니다**: 살아남는 요소와 그 요소가 하는 일(움직임, 커짐, 다음 비트의 주인공이 됨). "bare"는 몰아치기 안이나 엔드카드로 갈 때만 쓰고, 그렇다고 적습니다.
- 컷 길이는 4배 이상 차이 나게, 프레임의 25% 이상은 완전히 정지, 타격 전에 1초 이상 거의 정지한 구간 하나.
- 대사 구간은 잰 길이(`pipeline/vo-assemble.mjs`)로 정하고, 대사 안의 싱크 지점은 잰 단어 시작 시각으로 정합니다.
- 대사 구간 안에서 음악의 1~4kHz는 얇게 둡니다.

| # | 시간(초) | 화면 | 경계의 carry | 문구 / 대사 (구간) | 음악 / 효과음 |
|---|---|---|---|---|---|
| 1 | 0.000-<…> | <문제 장면> | - | <대사> (<시작>-<끝>) | <조용한 도입, X초 키워드에 타격> |
| - | <경계 구간> | <바뀌는 것> | <요소>가 살아남아 <움직임/커짐> | <쉼> | <다음 박으로 상승> |
| 2 | <…> | <제품·캐릭터 등장> | | <이름과 한 줄 소개> | <타격, 그루브 시작> |
| n | <…>-<N> | <로고와 한 줄> | <로고로 접기, 또는 엔드카드로 bare> | <브랜드 이름> | <마지막 화음, 끝나기 전에 무음으로> |

### reference `skills/motion-video-production/templates/CHARACTER_SHEET.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/CHARACTER_SHEET.md

### 캐릭터 시트

#### 시트에 들어갈 것
- [ ] 정면, 측면, 뒷면
- [ ] 표정 6종 (기본, 웃음, 놀람, 진지함, 슬픔, 화남)
- [ ] 의상 전체와 소품 (안경, 모자, 가방 등)
- [ ] 색상: 머리, 눈, 상의, 하의, 소품을 헥스 값으로 기록
- [ ] 배경은 단색, 글자·라벨 없음

#### 외형 고정문 (character.txt)
한 문단으로 쓰고, 이후 모든 프롬프트에 수정 없이 붙입니다. 상의·하의 색을 적습니다.

형식: `<머리 모양·색>, <안경 모양 또는 없음>, <상의 종류·색>, <하의 종류·색>, <소품>, <체형·나이대>`

- 머리: <모양·색 #hex>
- 얼굴: <안경, 수염, 눈 색>
- 상의: <종류·색 #hex>
- 하의: <종류·색 #hex>
- 소품: <소품>
- 체형·나이대: <체형·나이대>

#### 키프레임 합격 기준 (시트와 나란히 놓고 확인)
- [ ] 얼굴 윤곽과 눈 모양이 시트와 같습니다
- [ ] 머리 모양과 색이 같습니다
- [ ] 안경·소품의 유무와 모양이 같습니다
- [ ] 상의·하의 색과 구조가 같습니다
- [ ] 같은 이미지에 닮은 인물이 추가로 나오지 않습니다

#### 목소리 고정
- 도구: <도구 이름>
- 음성 ID: <ID> (모든 대사에 이 ID만 사용)
- 복제 음성인 경우: 본인 또는 사용 허락을 받은 사람의 목소리 [ ]

### reference `skills/motion-video-production/templates/MUSIC_BRIEF.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/MUSIC_BRIEF.md

### 사운드 디자인 브리프 (`productions/<id>/audio/BRIEF.md`로 복사해 `<…>`를 채움)

엔진에 들어 있는 `pipeline/score.mjs`는 `timing.ts`의 `MUSIC`(BPM, 길이, 타격 시각, 대사 구간)만으로 패드·킥·타격을 만드는 기본 스코어입니다. 더 공들인 음악이 필요하면 이 브리프를 코딩 에이전트(워커)에게 줍니다.

당신은 <N>초짜리 영상의 사운드 디자이너입니다. 화면에 정확히 맞는 오리지널 스코어와 효과음을 절차적으로 합성합니다.

#### 먼저 읽기
- `../timing.ts`: 타이밍 계약. `import { <ID> } from '../timing.ts'`가 Node 24에서 동작합니다(타입 제거). 모든 시각은 여기서 가져오고 초를 직접 쓰지 않습니다.
- `../BEATSHEET.md`: 비트마다 일어나는 일과 각 경계를 넘는 요소. carry가 착지하는 순간에 맞춥니다.

#### 환경 (꼭 지킬 것)
- 작업 폴더는 이 폴더(`productions/<id>/audio/`)이고 여기에만 씁니다.
- Node.js 24 기본 모듈만(npm 설치, Python 없음). 확인용으로 `ffmpeg`, `ffprobe`를 씁니다.
- 네트워크·샘플 없음. 전부 합성(오실레이터, 노이즈, 엔벨로프, 필터). PRNG 시드 고정.

#### 산출물
1. `score.mjs`: 결정적. `node score.mjs`가 옆에 `score.wav`를 씁니다(경로는 `import.meta.url` 기준).
2. `score.wav`: 48kHz, 스테레오, 16비트 PCM, 정확히 `<ID>.seconds * 48000` 샘플.
3. `NOTES.md`: 모든 이벤트의 샘플 단위 시작 시각과 아래 확인 출력 원문.

#### 팔레트 (<스타일>)
<예: 깔끔한 제품: 둥근 킥, 부드러운 하이햇, 따뜻한 서브, 뜯는 모티프, 디튠 톱니 패드.>
- 대사가 위에 얹힙니다. 대사 구간 안에서 1~4kHz를 얇게 둡니다.
- 화면이 완전히 멈추면 음악도 얇아지거나 멈춥니다.
- 마스터는 소프트 클립과 리미터로 마무리합니다.

#### 확인 (실행하고 출력 원문을 NOTES.md에 붙임)
```
ffprobe -v error -show_entries stream=sample_rate,channels,duration_ts -of default=nw=1 score.wav
ffmpeg -hide_banner -i score.wav -af loudnorm=print_format=summary -f null - 2>&1 | tail -14
ffmpeg -hide_banner -i score.wav -af volumedetect -f null - 2>&1 | grep max_volume
```
통과: sample_rate=48000, channels=2, duration_ts=<N × 48000>, max_volume ≤ −3.0dB, "Input Integrated"가 −20~−16 LUFS. 실패하면 생성기를 고쳐 다시 돌리고 WAV를 손으로 고치지 않습니다. 오케스트레이터는 이 숫자를 따로 다시 잽니다.

### reference `skills/motion-video-production/templates/PROMPTS.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/PROMPTS.md

### 프롬프트 틀

괄호 `<...>` 자리를 채워서 사용합니다. 아래 예시의 캐릭터 "모카"는 가상의 인물입니다.

#### 1. 캐릭터 시트
틀:
> 캐릭터 1명의 포즈 시트, 16:9, 정면·측면·뒷면과 표정 6종을 한 장에, 배경은 단색, 글자·라벨 없음. 캐릭터(모든 칸에서 동일): <외형 고정문>.

예:
> 캐릭터 1명의 포즈 시트, 16:9, 정면·측면·뒷면과 표정 6종을 한 장에, 배경은 단색, 글자·라벨 없음. 캐릭터(모든 칸에서 동일): 짧은 갈색 머리에 둥근 은테 안경, 민트색 후드 상의, 네이비 바지, 흰 운동화, 어깨에 노란 가방을 멘 20대 후반 여성.

#### 2. 키프레임
틀: `<외형 고정문> + <시간대·장소> + <행동 1개> + <카메라 구도>`

예: 짧은 갈색 머리에 둥근 은테 안경, 민트색 후드 상의, 네이비 바지, 흰 운동화, 어깨에 노란 가방을 멘 20대 후반 여성이 해 질 녘 옥상에서 휴대폰을 들어 올린다. 정면 미디엄 샷, 카메라 고정.

#### 3. 영상 클립
틀: `<카메라: 고정 또는 단순한 이동> + <행동 1개> + <끝 상태>`. 시작 화면에 키프레임을, 참조 이미지에 캐릭터 시트를 넣습니다. 길이는 3~6초.

예: 카메라 고정. 모카가 오른손으로 휴대폰을 천천히 얼굴 높이까지 들어 올린다. 끝 상태: 휴대폰을 든 채 정면을 바라본다. 다른 동작은 없음.

#### 4. 재생성 (결함이 나왔을 때)
행동을 하나로 줄이고 끝 상태를 못 박습니다.

예: 노트북이 닫힌 상태로 시작하고, 모카가 양손으로 뚜껑을 한 번 열고, 뚜껑은 열린 채로 유지하며 다른 동작은 없음.

#### 5. 초록 배경 생성 (캐릭터만 합성할 때)
틀: `<행동 1개>. perfectly flat green background, nothing left on the ground.`
영상 모델이 바닥에 소품을 만들어 내는 경우가 있으므로, 해당 프레임 구간만 마스크로 지웁니다.

### reference `skills/motion-video-production/templates/SCENE_AUDIT.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/SCENE_AUDIT.md

### 장면 점검표

#### 프레임 스트립 읽는 법
클립마다 `키프레임, 0초, 1.0초, 1.5초, 2.0초, 3.0초`를 한 줄에 놓고 왼쪽부터 비교합니다. 시작 화면이 같아도 1~2초 뒤에 상의 색, 안경, 머리가 바뀌는 일이 있으므로 0초 프레임만 보고 통과시키지 않습니다. 확인하지 못한 항목은 추측하지 않고 "확인 못 함"이라고 적습니다.

판정 코드: `ok` 그대로 사용 · `trim` 쓸 수 있는 구간만 사용 · `redo` 재생성 · `replace` 다른 키프레임으로 교체

#### 1. 컷별 점검
| # | 클립 | 판정 | 문제 (구체적으로) | 수정안 (사용 구간 `@1.2 for 2.0`, 새 프롬프트, 교체 키프레임 ID) |
|---|---|---|---|---|
| 1 | <01> | <ok> | <없음> | <없음> |

#### 2. 결함 체크리스트 (컷마다)
- [ ] 사물이 거꾸로 움직임 (열렸다 닫히고 다시 열림)
- [ ] 손·손가락 변형, 타이핑 떨림
- [ ] 외형 변화 (안경, 머리, 의상, 눈 색)
- [ ] 후드·소매·머리카락이 녹아내리듯 흐물거림
- [ ] 인물·소품이 사라졌다 나타남
- [ ] 갑작스러운 조명 변화
- [ ] 시간·장소 점프 (직전 컷과 연결이 맞는가)
- [ ] 요청한 동작과 실제 동작이 다름

#### 3. 사용하지 않은 키프레임
| 키프레임 | 내용 | 판단 (넣기 / 버리기와 이유) |
|---|---|---|
| <ID> | <내용> | <판단> |

#### 4. 검수 기록
motion-video-production 스킬의 단계 검사를 쓸 때만 적습니다. 프레임 스트립과 컨택트 시트를 실제로 본 뒤에만 적습니다.

`qa/clips-review.md`
```
REVIEWED: <이름> <YYYY-MM-DD>
<클립 이름>: ok
<클립 이름>: trim @1.2 for 2.0
```
판정은 `ok`, `trim`, `redo`, `replace` 중 하나입니다. `redo`, `replace`가 남아 있으면 단계 검사를 통과하지 못합니다. 키프레임이 없는 클립은 `nokey: <클립 이름>` 줄로 허용합니다.

`qa/review.md` (최종본을 만든 뒤에 작성)
```
REVIEWED: <이름> <YYYY-MM-DD>
컨택트 시트 <00>칸 확인, <본 결과 한 줄>
```

### reference `skills/motion-video-production/templates/STORY.md`
Source: https://github.com/unclejobs-ai/motion-video-skill/blob/main/skills/motion-video-production/templates/STORY.md

### <작품 제목> (길이 <00>초, <00>컷)

#### 기본 정보
- 공개 방식: <비공개 시안 / 상업 공개 최종본>
- 화면비 / fps: 16:9 / <30>
- 음악 BPM: <000>
- 금지 요소: <화면에 넣지 않을 것: 로고, 읽히는 글자, 실존 인물>
- 외형 고정문: character.txt

#### 한 줄 줄거리
<주인공이 무엇을 원하고, 무엇이 막고, 어떻게 달라지는지 한 문장>

#### 음악 싱크 지점 (확정 후 변경 금지)
| 이름 | 시간(초) | 설명 |
|---|---|---|
| 드롭 | <00.0> | <분위기가 바뀌는 지점> |
| 마지막 히트 | <00.0> | <타이틀이 뜨는 지점> |

#### 장면 목록
| 시간 | 이야기 | 시간대·장소 | 행동 1개 | 끝 상태 | 감정 | 키프레임 | 클립 |
|---|---|---|---|---|---|---|---|
| 0.0 – <00> | <한 문장> | <밤·방> | <행동 1개> | <끝 상태 한 문장> | <감정 1개> | <01> | <01> |

#### 대사 (음성 ID: <ID>)
| 번호 | 대사(읽히는 표기) | 자막(원래 표기) | 시작(초) | 음성 길이(초) |
|---|---|---|---|---|
| n1 | <대사> | <자막> | <0.0> | <0.0> |

#### 자막·타이틀·엔드카드
- 자막: <규칙>
- 타이틀: <문구 / 등장 시간>
- 엔드카드: <문구>
