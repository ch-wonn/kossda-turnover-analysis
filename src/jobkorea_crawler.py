from playwright.sync_api import sync_playwright
import json
from pathlib import Path


START_PAGE = 541
TARGET_COUNT = 1000
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "jobkorea_posts.json"


def run(
    start_page=START_PAGE,
    target_count=TARGET_COUNT,
    output_path=OUTPUT_PATH,
    headless=False,
):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context()
        page = context.new_page()

        page.goto(
            "https://www.jobkorea.co.kr/User/Qstn/TalkSearchWindow"
            f"?Keyword=%EC%9D%B4%EC%A7%81&page={start_page}"
        )

        data = []
        visited_links = set()
        crawled_count = 0

        while crawled_count < target_count:
            page.wait_for_selector('a.post-type')
            posts = page.locator('a.post-type')
            post_count = posts.count()
            print(f"이 페이지에서 {post_count}개의 글 발견!")

            links = []
            for i in range(post_count):
                link = posts.nth(i).get_attribute('href')
                full_link = 'https://www.jobkorea.co.kr' + link
                if full_link not in visited_links:
                    links.append(full_link)
                    visited_links.add(full_link)

            for link in links:
                if crawled_count >= target_count:
                    break

                print(f"\n🔍 접속하는 URL: {link}")
                detail_page = context.new_page()
                detail_page.goto(link)

                try:
                    detail_page.wait_for_selector('p.tit', timeout=30000)
                    title = detail_page.locator('p.tit').text_content().strip()
                    print(f"✅ 제목: {title}")
                except:
                    title = ''

                try:
                    detail_page.wait_for_selector('div.cont', timeout=30000)
                    content = detail_page.locator('div.cont').inner_text().strip()
                    print(f"✅ 내용: {content[:50]}...")
                except:
                    content = ''

                try:
                    tag_elements = detail_page.locator('a.label.swiper-slide')
                    tags = [tag_elements.nth(j).text_content().strip() for j in range(tag_elements.count())]
                    tags_text = ', '.join(tags)
                    print(f"✅ 태그: {tags_text}")
                except:
                    tags_text = ''

                try:
                    write_date = detail_page.locator('div.post-state span.cell').last.text_content().strip()
                    print(f"✅ 작성일: {write_date}")
                except:
                    write_date = ''

                try:
                    hashtag_elements = detail_page.locator('a.hash-tag-item')
                    hashtags = [hashtag_elements.nth(i).text_content().strip() for i in range(hashtag_elements.count())]
                    hashtags_text = ', '.join(hashtags)
                    print(f"✅ 해시태그: {hashtags_text}")
                except:
                    hashtags_text = ''

                # 답변 크롤링
                answers = []
                try:
                    answer_items = detail_page.locator('ul.answerArea > li')
                    for i in range(answer_items.count()):
                        item = answer_items.nth(i)
                        try:
                            nickname = item.locator('span.nickname').text_content().strip()
                        except:
                            nickname = ''
                        try:
                            job_info = item.locator('span.info').text_content().strip()
                        except:
                            job_info = ''
                        try:
                            level = item.locator('span.lvIcon').text_content().strip()
                        except:
                            level = ''
                        try:
                            answer_content = item.locator('p.cont').text_content().strip()
                        except:
                            answer_content = ''
                        try:
                            answer_date = item.locator('span.devAnswerDate').text_content().strip()
                        except:
                            answer_date = ''
                        try:
                            comment_count = item.locator('button.btnCmt em').text_content().strip()
                        except:
                            comment_count = ''
                        try:
                            like_count = item.locator('button.btnHeart').text_content().strip()
                        except:
                            like_count = ''

                        answers.append({
                            '작성자': nickname,
                            '직무/경력': job_info,
                            '레벨': level,
                            '답변': answer_content,
                            '작성일': answer_date,
                            '댓글수': comment_count,
                            '좋아요수': like_count
                        })
                except:
                    answers = []

                data.append({
                    'URL': link,
                    '제목': title,
                    '내용': content,
                    '태그': tags_text,
                    '작성일': write_date,
                    '해시태그': hashtags_text,
                    '답변들': answers
                })

                crawled_count += 1
                detail_page.close()
                # time.sleep(1)

            next_button = page.locator('a.tplBtn.btnPgnNext')
            if next_button.count() > 0 and next_button.is_enabled():
                print("다음 페이지로 이동 중...")
                next_button.click()
                page.wait_for_timeout(2000)
            else:
                print("더 이상 다음 페이지가 없습니다. 종료합니다.")
                break

        browser.close()

        # JSON 저장 (답변 포함)
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open('w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"\n📁 {output_path}에 총 {len(data)}개의 글 저장 완료!")

if __name__ == "__main__":
    run()
