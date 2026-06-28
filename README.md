# 🚀 자동 수익형 블로그 Agent - 완전 설치 가이드

소프트웨어를 몰라도 따라할 수 있도록 단계별로 설명합니다.

---

## 📁 파일 구조

```
blog-agent/
├── main.py                          ← 메인 실행 파일
├── requirements.txt                 ← 필요한 패키지 목록
├── agents/
│   ├── agent1_trend.py             ← 트렌드 수집
│   ├── agent2_keyword.py           ← 키워드 분석
│   ├── agent3_content.py           ← 콘텐츠 생성
│   ├── agent4_image.py             ← 이미지 수집
│   ├── agent5_publish.py           ← 블로그 발행
│   └── agent6_report.py            ← 주간 리포트
└── .github/
    └── workflows/
        └── blog-agent.yml          ← 자동 실행 스케줄러
```

---

## 🔑 STEP 1: 필요한 키(Key) 발급

### A. Anthropic (Claude) API Key
1. https://console.anthropic.com 접속
2. 로그인 → 왼쪽 메뉴 "API Keys"
3. "Create Key" 버튼 클릭
4. 이름 입력 후 키 복사해서 메모장에 저장
   - 예시: `sk-ant-api03-xxxxxxxxxxxxxxxx`

### B. Google Blogger API 설정 (가장 복잡한 부분)

#### B-1. Google Cloud Console 프로젝트 생성
1. https://console.cloud.google.com 접속
2. 상단 "프로젝트 선택" → "새 프로젝트"
3. 프로젝트 이름: `blog-agent` 입력 후 "만들기"

#### B-2. Blogger API 활성화
1. 왼쪽 메뉴 "API 및 서비스" → "라이브러리"
2. 검색창에 "Blogger" 입력
3. "Blogger API v3" 클릭 → "사용 설정"

#### B-3. API 키 생성
1. "API 및 서비스" → "사용자 인증 정보"
2. "+ 사용자 인증 정보 만들기" → "API 키"
3. 생성된 키 복사 (이것이 BLOGGER_API_KEY)

#### B-4. 서비스 계정 생성
1. "+ 사용자 인증 정보 만들기" → "서비스 계정"
2. 서비스 계정 이름: `blog-agent-sa` 입력
3. "만들고 계속하기" → "완료"
4. 생성된 서비스 계정 클릭
5. 상단 탭 "키" → "키 추가" → "새 키 만들기"
6. 형식: JSON 선택 → "만들기"
7. JSON 파일이 자동 다운로드됨 → 내용 전체 복사 (GOOGLE_SERVICE_ACCOUNT_JSON)

#### B-5. Blogger 블로그 ID 확인
1. https://www.blogger.com 접속 → 내 블로그
2. 주소창 URL에서 숫자 복사
   - 예: `https://www.blogger.com/blog/posts/123456789` → `123456789`이 Blog ID

#### B-6. 서비스 계정을 블로그 관리자로 추가
1. 다운받은 JSON 파일에서 `client_email` 값 복사
   - 예: `blog-agent-sa@blog-agent.iam.gserviceaccount.com`
2. Blogger 설정 → "사용자" → "사용자 추가"
3. 위 이메일 입력, 권한 "관리자"로 설정

---

## 💰 STEP 2: 쿠팡 파트너스 링크 설정

1. https://partners.coupang.com 접속
2. 회원가입 (쿠팡 계정으로 로그인)
3. 상단 "링크 생성" 메뉴
4. 카테고리별 상품 검색 후 링크 생성
5. `agents/agent3_content.py` 파일에서
   `YOUR_FINANCE_LINK` 등을 실제 링크로 교체

---

## 📦 STEP 3: GitHub에 코드 올리기

### 방법 1: GitHub 웹사이트에서 직접 (가장 쉬움)

1. https://github.com 로그인
2. "New repository" (새 저장소) 생성
   - Repository name: `blog-agent`
   - Public 또는 Private 선택
   - "Create repository" 클릭

3. 파일 업로드:
   - "uploading an existing file" 링크 클릭
   - 다운받은 파일 전체를 드래그하여 업로드
   - **폴더 구조 주의**: `.github/workflows/` 폴더가 유지되어야 함

4. 폴더 구조 맞추기:
   - `agents/` 폴더: GitHub에서 직접 폴더 생성 후 파일 하나씩 업로드
   - `.github/workflows/` 폴더: 동일하게 생성

---

## 🔒 STEP 4: GitHub Secrets 설정 (비밀 키 저장)

GitHub Secrets는 API 키 같은 민감한 정보를 안전하게 저장하는 공간입니다.
코드에 직접 키를 넣으면 위험하니 반드시 이 방법을 사용하세요!

1. GitHub 저장소 페이지에서 상단 탭 **"Settings"** 클릭
2. 왼쪽 메뉴 **"Secrets and variables"** → **"Actions"** 클릭
3. **"New repository secret"** 버튼 클릭
4. 아래 항목들을 하나씩 추가:

| Secret 이름 | 값 | 필수 여부 |
|------------|-----|---------|
| `ANTHROPIC_API_KEY` | Claude API 키 | ✅ 필수 |
| `BLOGGER_BLOG_ID` | 블로그 숫자 ID | ✅ 필수 |
| `BLOGGER_API_KEY` | Google API 키 | ✅ 필수 |
| `GOOGLE_SERVICE_ACCOUNT_JSON` | JSON 파일 내용 전체 | ✅ 필수 |
| `UNSPLASH_ACCESS_KEY` | Unsplash API 키 | ⬜ 선택 |
| `REPORT_EMAIL` | 리포트 받을 Gmail | ⬜ 선택 |
| `GMAIL_APP_PASSWORD` | Gmail 앱 비밀번호 | ⬜ 선택 |

**입력 방법:**
- Name: 위 표의 Secret 이름 정확히 입력
- Secret: 해당하는 값 붙여넣기
- "Add secret" 클릭

---

## ▶️ STEP 5: 처음 실행 테스트

1. GitHub 저장소에서 상단 탭 **"Actions"** 클릭
2. 왼쪽 목록에서 **"자동 블로그 포스팅 Agent"** 클릭
3. 오른쪽 **"Run workflow"** 버튼 클릭
4. 초록색 버튼 **"Run workflow"** 클릭
5. 1~2분 후 결과 확인:
   - ✅ 초록색 체크 = 성공!
   - ❌ 빨간색 X = 실패 → 클릭해서 오류 메시지 확인

---

## 🔄 STEP 6: 자동 실행 확인

설정 완료 후 **매일 오전 6시**에 자동으로 실행됩니다.
별도로 할 일이 없습니다! 🎉

- 실행 기록: GitHub → Actions 탭에서 확인 가능
- 블로그 확인: 매일 아침 블로그에 새 글이 발행되어 있어야 함

---

## ❓ 자주 발생하는 오류

| 오류 메시지 | 원인 | 해결 방법 |
|-----------|------|---------|
| `ANTHROPIC_API_KEY not found` | API 키 Secret 미설정 | STEP 4 다시 확인 |
| `401 Unauthorized` | Blogger 권한 문제 | 서비스 계정 관리자 권한 확인 |
| `Blog ID not found` | 잘못된 Blog ID | Blogger URL에서 숫자 재확인 |
| `Module not found` | 패키지 설치 실패 | requirements.txt 업로드 확인 |

---

## 📊 예상 수익 타임라인

```
1개월차: SEO 인덱싱 시작, 트래픽 거의 없음 (정상)
2개월차: 일 방문자 50~200명
3개월차: 일 방문자 200~500명, AdSense 심사 신청
4개월차: AdSense 승인 후 수익 발생 시작
6개월차: 월 $30~100 목표
12개월차: 월 $100~500 가능
```

---

## 📞 문제 발생 시

GitHub Actions 탭에서 실패한 작업 클릭 →
빨간 항목 클릭 → 오류 메시지 전체를 Claude에게 보여주세요!
