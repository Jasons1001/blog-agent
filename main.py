"""
자동 수익형 블로그 운영 시스템
메인 실행 파일 - 모든 Agent를 순서대로 실행
"""

import os
import sys
import logging
from datetime import datetime

# 각 Agent 불러오기
from agents.agent1_trend import collect_trends
from agents.agent2_keyword import analyze_keywords
from agents.agent3_content import generate_content
from agents.agent4_image import get_image
from agents.agent5_publish import publish_to_blogger
from agents.agent6_report import send_report

# 로그 설정 (실행 기록을 남김)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
log = logging.getLogger(__name__)


def run_pipeline():
    """전체 파이프라인 실행"""
    log.info("=" * 60)
    log.info("🚀 자동 블로그 Agent 시작")
    log.info(f"실행 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    log.info("=" * 60)

    try:
        # ── Agent 1: 트렌드 수집 ──────────────────────────────
        log.info("📡 Agent 1: 트렌드 & 키워드 수집 중...")
        raw_topics = collect_trends()
        if not raw_topics:
            log.error("트렌드 수집 실패 - 종료")
            sys.exit(1)
        log.info(f"  → {len(raw_topics)}개 트렌드 수집 완료")

        # ── Agent 2: 키워드 분석 & 주제 선정 ────────────────────
        log.info("🔍 Agent 2: 키워드 분석 & 주제 선정 중...")
        best_topic = analyze_keywords(raw_topics)
        log.info(f"  → 선정된 주제: {best_topic['title']}")

        # ── Agent 3: 콘텐츠 생성 (Claude API) ───────────────────
        log.info("✍️  Agent 3: AI 콘텐츠 생성 중...")
        content = generate_content(best_topic)
        log.info(f"  → 본문 {len(content['body'])}자 생성 완료")

        # ── Agent 4: 이미지 첨부 ──────────────────────────────
        log.info("🖼️  Agent 4: 이미지 수집 중...")
        image_url = get_image(best_topic['keyword'])
        log.info(f"  → 이미지 URL: {image_url[:60]}...")

        # ── Agent 5: 블로그 발행 ──────────────────────────────
        log.info("📤 Agent 5: Blogger에 포스팅 발행 중...")
        post_url = publish_to_blogger(content, image_url)
        log.info(f"  → 발행 완료: {post_url}")

        # ── Agent 6: 리포트 (주간만 발송) ────────────────────────
        today = datetime.now().weekday()
        if today == 0:  # 월요일 = 주간 리포트
            log.info("📊 Agent 6: 주간 리포트 발송 중...")
            send_report()

        log.info("=" * 60)
        log.info("✅ 전체 파이프라인 성공적으로 완료!")
        log.info("=" * 60)

    except Exception as e:
        log.error(f"❌ 파이프라인 오류: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run_pipeline()
