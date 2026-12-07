# articulate

모호한 요청을 실행하기 전에 선택지형 질문으로 목표·방향·산출물·제약·성공 기준을 끌어내고, 정리된 지시문(Articulated Brief)으로 확인받은 뒤 실행하는 스킬. Claude Code와 Codex에서 동작한다.

- 자동 실행: 대화의 첫 지시가 모호할 때만
- 수동 실행: `/articulate` (Claude) 또는 `$articulate` (Codex)
- 지시문만 받기: `/articulate --brief ...` (실행하지 않음)

## 설치

```bash
git clone https://github.com/gagreen/skill-articulate.git && cd skill-articulate
./install.sh        # ~/.claude/skills, ~/.codex/skills 에 설치
```

또는 `dist/articulate.skill`(zip)을 받아 각 skills 폴더에 풀면 된다.

## 구조

```
articulate/
├── SKILL.md                      # 스킬 본문
├── references/question-bank.md   # 차원별 질문 예시
├── assets/brief-template.md      # 지시문 템플릿
└── evals/                        # 테스트 케이스 (배포 패키지에는 빠짐)
```

## 개발

테스트 케이스는 `articulate/evals/`에 있다. Claude Code에서 `claude plugin eval articulate --allow-tools Write,Edit,Bash --scaffold`로 실행할 수 있다.

패키징:

```bash
python -m scripts.package_skill articulate dist   # skill-creator 디렉토리에서 실행
```
