#!/usr/bin/env python3
"""Build the Korean 살림살이 노트 link hub (static HTML for GitHub Pages).

Data source: scheduled-actions/🛒-쿠팡-파트너스-매일-자동-운영/notes.md (read-only)
Every card below is a Korean-audio @살림살이노트 Short that was actually published,
with a verified link.coupang.com short URL recorded in notes.md, and its YouTube
Shorts URL verified via oEmbed (author_name = 살림살이 노트, 2026-12-24).
"""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent

CHANNEL_URL = "https://www.youtube.com/%40%EC%82%B4%EB%A6%BC%EC%82%B4%EC%9D%B4%EB%85%B8%ED%8A%B8"
HUB_URL = "https://wjdgns810.github.io/salimnote-links/"

# cats: kimchi = 김치·반찬, bulk = 대용량 비교, kitchen = 주방용품
ITEMS = [
    # ep, yt id, coupang url, product name, label, cats, emoji, price, unit, tracked date,
    # review, compare point, short topic (oEmbed title, cleaned)
    dict(ep=1, yt="L3Toqq461gY", url="https://link.coupang.com/a/jvlpXFx2Gq",
         name="HanilMedical 탄소열선 고급 전기요 HL-D205(25) 북극곰 M",
         label="겨울 난방", cats=[], emoji="🛏️",
         price="27,900원", unit="79,500원 → 64% 할인", tracked="2026-12-15",
         review="리뷰 80,771",
         point="탄소열선 고급 전기요 HL-D205 북극곰 M",
         topic="리뷰 8만 개 한일 탄소열선 전기요 64% 할인! 27,900원"),
    dict(ep=2, yt="OqfO6zwdI0Y", url="https://link.coupang.com/a/jvmvcYTkDA",
         name="프리라벨 무선 차량용 진공 청소기 에어건 LS-3000 (블랙)",
         label="차량용품", cats=[], emoji="🚗",
         price="27,100원", unit="할인 없음 · 무료배송", tracked="2026-12-15",
         review="리뷰 9,298 · 한 달 8,000+ 구매",
         point="무선 진공 청소기 · 에어건 겸용 LS-3000",
         topic="차 안 먼지 끝! 리뷰 9천 개 무선 차량용 청소기 에어건 27,100원"),
    dict(ep=3, yt="kWHihowI7E8", url="https://link.coupang.com/a/jvYyszI4l2",
         name="코멧 국내생산 BPA FREE 밀폐용기 10조 세트 (400ml 2 + 600ml 4 + 900ml 2 + 1300ml 2)",
         label="주방용품", cats=["kitchen"], emoji="🥡",
         price="22,990원", unit="34,270원 → 32% 할인 · 1조당 2,299원꼴", tracked="2026-12-16",
         review="리뷰 11,077 · 평점 4.5",
         point="뚜껑 크기가 같은 4종 용량(400·600·900·1300ml) 10조 세트",
         topic="반찬통 뚜껑 찾느라 지겹죠? 뚜껑 크기 같은 밀폐용기 10조 세트 22,990원"),
    dict(ep=4, yt="L9iKgJapDqw", url="https://link.coupang.com/a/jwjNo7Tvqe",
         name="홈플래닛 초음파 가습기 4L (RD210/화이트, 최대 16시간, 상부급수식)",
         label="가전·겨울", cats=[], emoji="💧",
         price="23,690원", unit="49,500원 → 52% 할인", tracked="2026-12-16",
         review="리뷰 52,168 · 평점 4.5 · 한 달 1만+ 구매",
         point="초음파식 4L · 최대 16시간 · 상부급수식",
         topic="건조한 겨울, 가습기 하나면 충분! 홈플래닛 초음파 가습기 4L 23,690원"),
    dict(ep=6, yt="oclI9PkC6mI", url="https://link.coupang.com/a/jwOceQEoiO",
         name="코멧 사선컷팅 테이프 클리너 3단 핸들 + 거치대 + 리필 4개 (16cm x 12m)",
         label="생활·청소", cats=[], emoji="🧹",
         price="11,540원", unit="할인 없음 · 로켓배송 무료배송", tracked="2026-12-16",
         review="리뷰 33,163 · 평점 5.0 · 한 달 8,000+ 구매",
         point="3단 핸들+거치대+리필 4개 · 사선컷팅 테이프 클리너",
         topic="허리 굽히지 말고 바닥 먼지 쓱! 코멧 사선컷팅 테이프 클리너 11,540원"),
    dict(ep=7, yt="d27zpEQ4-jc", url="https://link.coupang.com/a/jxDOYeGfoi",
         name="코멧 홈 심플한 리빙박스 팬트리 정리함 L, 화이트 4개 (370×265×235mm)",
         label="수납·정리", cats=[], emoji="📦",
         price="13,890원", unit="1개당 3,473원 · 로켓배송", tracked="2026-12-17",
         review="리뷰 12,458 · 평점 5.0",
         point="370×265×235mm 뚜껑형 적층 리빙박스 L 4개",
         topic="정리해도 어수선한 팬트리 선반! 코멧 리빙박스 L 4개 13,890원"),
    dict(ep=8, yt="q2c1_UTG02Q", url="https://link.coupang.com/a/jxQnRRWvgO",
         name="하루온 군인핫팩 포켓용 대용량 핫팩 160g, 30개 (최대 20시간)",
         label="겨울 방한", cats=[], emoji="🔥",
         price="12,660원", unit="1개당 422원 · 로켓배송", tracked="2026-12-17",
         review="리뷰 1.5만+ · 평점 4.8",
         point="160g 대용량 핫팩 30개 · 최대 20시간 · 최고 70℃",
         topic="아침에 뜯으면 밤까지! 하루온 군인핫팩 160g 30개 12,660원"),
    dict(ep=9, yt="V78KWtq-cio", url="https://link.coupang.com/a/jxYNEIoRtk",
         name="필립스 3000 시리즈 무선 전기 주전자 HD9318 (1.7L·자동 전원 차단·분리형 거름망)",
         label="주방용품", cats=["kitchen"], emoji="☕",
         price="23,710원", unit="45,000원 → 47% 할인 · 로켓배송", tracked="2026-12-17",
         review="리뷰 4.9만+ · 평점 4.8",
         point="1.7L 무선 주전자 · 자동 전원 차단 · 분리형 거름망",
         topic="겨울엔 물 끓일 일이 확 늘어요! 필립스 무선 전기 주전자 1.7L 23,710원"),
    dict(ep=10, yt="7J10E6yozaU", url="https://link.coupang.com/a/jyf6GKakNM",
         name="쿤달 퍼퓸 차량용 방향제 75ml 본품 2개 + 우드볼 스틱 2개 세트",
         label="차량용품", cats=[], emoji="🌿",
         price="12,500원", unit="한 병당 6,250원 · 19,500원 → 35% 할인", tracked="2026-12-17",
         review="상품평 56,730 · 평점 4.5",
         point="75ml 본품 2개+우드볼 스틱 2개 · 향 12종",
         topic="창문 닫는 겨울, 차 안 냄새엔 이거! 쿤달 차량용 방향제 75ml 2개 12,500원"),
    dict(ep=11, yt="xq4CruQ0FR4", url="https://link.coupang.com/a/jysW8aV3LM",
         name="하림 IFF 닭가슴살 (냉동) 2kg × 1개",
         label="대용량 비교 · 식단", cats=["bulk"], emoji="🍗",
         price="22,200원", unit="100g당 1,110원 · 22,900원 → 3% 할인", tracked="2026-12-17",
         review="리뷰 11만+ · 평점 4.8",
         point="개별급속냉동 IFF 생닭가슴살 2kg",
         topic="냉동실 2kg 하나로 한 주 단백질 끝! 하림 IFF 닭가슴살 22,200원"),
    dict(ep=12, yt="jHRvnxo3KgU", url="https://link.coupang.com/a/jziegXUE8G",
         name="곰곰 대추방울토마토 2kg × 1개",
         label="대용량 비교 · 식단", cats=["bulk"], emoji="🍅",
         price="10,760원", unit="100g당 538원 · 로켓프레시", tracked="2026-12-18",
         review="리뷰 38만+ · 평점 4.6",
         point="대추방울토마토 2kg · 로켓프레시",
         topic="아침 준비 이 한 알로 끝! 곰곰 대추방울토마토 2kg 10,760원"),
    dict(ep=13, yt="I9isVrvv3MM", url="https://link.coupang.com/a/jzu3F1lxGm",
         name="곰곰 맥반석 구운란 60구 × 1개 (2.1kg·35g×60구)",
         label="대용량 비교 · 식단", cats=["bulk"], emoji="🥚",
         price="21,960원", unit="1구당 366원 · 로켓프레시", tracked="2026-12-18",
         review="리뷰 12만+ · 평점 4.5",
         point="맥반석 구운란 60구(2.1kg) · 삶지 않아도 되는 아침 계란",
         topic="아침 계란, 이제 삶지 마세요 | 곰곰 맥반석 구운란 60구 21,960원"),
    dict(ep=14, yt="efXSLEqr1sc", url="https://link.coupang.com/a/jzzIpbJWi4",
         name="서울우유 더진한 그릭요거트 100g×6개",
         label="식단·간편식", cats=[], emoji="🥛",
         price="15,550원", unit="100g당 2,592원 · 로켓프레시", tracked="2026-12-18",
         review="리뷰 4.4만+ · 평점 4.9",
         point="더진한 그릭요거트 100g×6개 · 로켓프레시",
         topic="그릭요거트, 낱개로 사면 100g당 500원 더 냅니다 | 서울우유 더진한 그릭요거트 100g×6개"),
    dict(ep=15, yt="kVSJP9Ruvwc", url="https://link.coupang.com/a/jzJqGPBCU0",
         name="건강한끼 도시락 시즌2 6종세트 (냉동) 1.459kg, 1세트",
         label="식단·간편식", cats=[], emoji="🍱",
         price="19,800원", unit="한 팩 3,300원꼴 · 100g당 1,357원", tracked="2026-12-18",
         review="리뷰 7,800+ · 평점 4.5 · 로켓프레시 무료배송",
         point="곤드레곤약밥 3종+퀴노아밥 3종 6팩 세트",
         topic="다이어트 도시락, 장보고 반찬 만들기 이제 그만 | 건강한끼 도시락 시즌2 6종세트 19,800원"),
    dict(ep=16, yt="Lu4FspF4k44", url="https://link.coupang.com/a/jzzPbk2GyG",
         name="베리밸리 칠레산 블루베리 (냉동) 1.5kg, 1개 (IQF·지퍼백)",
         label="대용량 비교 · 식단", cats=["bulk"], emoji="🫐",
         price="18,380원", unit="100g당 1,225원 · 로켓프레시", tracked="2026-12-18",
         review="리뷰 7.1만+ · 평점 4.7",
         point="칠레산 IQF 블루베리 100% 1.5kg 지퍼백",
         topic="냉동 블루베리, 물에 씻지 마세요 | 베리밸리 냉동 블루베리 1.5kg 18,380원"),
    dict(ep=17, yt="N7xo3NqC_Fk", url="https://link.coupang.com/a/jzzJUgE3DU",
         name="맑은물에 국산콩 100% 촌두부 550g×4개 (총 2.2kg)",
         label="대용량 비교 · 식단", cats=["bulk"], emoji="🍲",
         price="12,240원", unit="100g당 556원 · 한 모 3,060원꼴", tracked="2026-12-18",
         review="리뷰 27.5만+ · 평점 4.8",
         point="국산콩 100% 촌두부 550g×4개(2.2kg) · 부침·찌개 겸용",
         topic="남은 두부, 그냥 냉장고에 넣지 마세요 | 맑은물에 국산콩 촌두부 550g×4개 12,240원"),
    dict(ep=18, yt="Rtv1VUErZbE", url="https://link.coupang.com/a/jzzNAxVYnA",
         name="곰곰 노르웨이 간고등어살 1kg × 1개 (냉동·손질·간 완료)",
         label="식단·생선", cats=[], emoji="🐟",
         price="27,000원", unit="100g당 2,700원 · 로켓프레시 무료배송", tracked="2026-12-19",
         review="리뷰 9.4만+ · 평점 4.5",
         point="노르웨이산 간고등어살 1kg · 손질·간 완료",
         topic="생선 손질·비린내 이제 그만 | 곰곰 노르웨이 간고등어살 1kg 27,000원"),
    dict(ep=19, yt="EQEJqC8NcPA", url="https://link.coupang.com/a/jzzLMRAKs0",
         name="곰곰 국내산 포기김치 4kg × 1개 (냉장·HACCP)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="20,720원", unit="100g당 518원 · 로켓프레시 무료배송", tracked="2026-12-19",
         review="리뷰 3.3만+ · 평점 4.5",
         point="국내산 포기김치 4kg · HACCP · 배추·고춧가루 국내산",
         topic="김치 봉지째 냉장고에 넣지 마세요 | 곰곰 국내산 포기김치 4kg 20,720원"),
    dict(ep=20, yt="rEcFh3smnGE", url="https://link.coupang.com/a/jzzR7MU8zY",
         name="대구농산 국산 혼합 21곡 4kg × 1개 (지퍼백·국산 100%)",
         label="대용량 비교 · 잡곡", cats=["bulk"], emoji="🌾",
         price="19,900원", unit="100g당 498원 · 로켓프레시 무료배송", tracked="2026-12-19",
         review="리뷰 8,200+ · 평점 5.0",
         point="국산 100% 혼합 21곡 4kg · 지퍼백",
         topic="잡곡밥, 쌀이랑 같이 불리지 마세요 | 대구농산 국산 혼합 21곡 4kg 19,900원"),
    dict(ep=21, yt="mu5cb3pmz0g", url="https://link.coupang.com/a/jzzU0jfaLI",
         name="이롬 황성주 박사의 국산콩 두유 무가당 190ml × 64개 (총 12.16L)",
         label="대용량 비교 · 두유", cats=["bulk"], emoji="🫘",
         price="35,060원", unit="100ml당 288원 · 로켓프레시 무료배송", tracked="2026-12-19",
         review="리뷰 6,900+ · 평점 4.7",
         point="무가당 국산콩 두유 190ml×64개(12.16L) · 원액두유 70%",
         topic="두유, 그냥 뜯어서 바로 마시지 마세요 | 이롬 국산콩 두유 무가당 190ml×64개 35,060원"),
    dict(ep=22, yt="Ew42o-wMlP4", url="https://link.coupang.com/a/jBi3je2JYO",
         name="곰곰 훈제오리 슬라이스 (냉장) 180g × 3개입 (540g)",
         label="김치·반찬", cats=["kimchi"], emoji="🦆",
         price="11,210원", unit="100g당 2,076원 · 로켓프레시", tracked="2026-12-19",
         review="리뷰 8,000+ · 평점 4.7",
         point="국내산 오리고기 92.77% 훈제오리 슬라이스 540g",
         topic="훈제오리, 그냥 드시면 반은 놓쳐요 | 곰곰 훈제오리 슬라이스 180g×3개입 11,210원"),
    dict(ep=23, yt="UiTyWCq5WYc", url="https://link.coupang.com/a/jBzJXPyt40",
         name="해통령 멸치 해물 다시팩 16g × 20개입 (320g·냉장)",
         label="국물·다시팩", cats=[], emoji="🍜",
         price="10,490원", unit="한 포 525원꼴 · 와우회원가 기준(일반 11,490원)", tracked="2026-12-19",
         review="리뷰 7,700+ · 평점 5.0",
         point="멸치·다시마·보리새우 다시팩 16g×20포 · HACCP",
         topic="멸치 다시팩, 그냥 끓는 물에 넣지 마세요 | 해통령 멸치 해물 다시팩 16g×20개입 10,490원"),
    dict(ep=24, yt="907VmiCI4js", url="https://link.coupang.com/a/jBMBRMQyvA",
         name="팽현숙 최양락의 맛있는 옛날 총각김치 1.5kg × 1개",
         label="김치·반찬", cats=["kimchi"], emoji="🥬",
         price="11,810원", unit="100g당 787원 · 와우회원가 기준(일반 13,900원)", tracked="2026-12-19",
         review="리뷰 1만+ · 평점 4.5",
         point="총각무 98% 국산 · HACCP · 10℃ 이하 냉장",
         topic="총각김치, 그냥 꺼내 드시지 마세요 | 팽현숙 최양락의 맛있는 옛날 총각김치 1.5kg 11,810원"),
    dict(ep=25, yt="Ot7lYMiUXDY", url="https://link.coupang.com/a/jB0zDStW7U",
         name="입술명란 백명란젓 150g × 3개 (총 450g·냉장)",
         label="김치·반찬", cats=["kimchi"], emoji="🍚",
         price="24,600원", unit="10g당 547원 · 로켓와우 전용 옵션", tracked="2026-12-19",
         review="리뷰 6.4만+ · 평점 4.7",
         point="입술명란 백명란젓 150g×3개(450g) · 로켓와우 전용",
         topic="명란젓, 한 통째 냉동실에 넣지 마세요 | 입술명란 백명란젓 150g×3개 24,600원"),
    dict(ep=26, yt="-0ly4VSQWUg", url="https://link.coupang.com/a/jCw6Df52xU",
         name="종가 오래오래 맛있는 열무김치 1.5kg × 1개",
         label="김치·반찬", cats=["kimchi"], emoji="🥬",
         price="16,570원", unit="100g당 1,105원 · 정가 21,900원에서 24% 할인", tracked="2026-12-20",
         review="리뷰 7.3만+ · 평점 4.7",
         point="절임열무 55.3% · 열무 98% 국산 · HACCP",
         topic="열무김치, 산 날 바로 김치냉장고에 넣지 마세요 | 종가 오래오래 맛있는 열무김치 1.5kg 16,570원"),
    dict(ep=27, yt="GVupT29Cvpk", url="https://link.coupang.com/a/jCOMTXBbGK",
         name="해슬로 모로코 손질 갈치 (냉동) 1kg × 1개 (절단 토막·간 없음)",
         label="식단·생선", cats=[], emoji="🐟",
         price="15,000원", unit="100g당 1,500원 · 와우회원가 기준(정가 16,000원→6%)", tracked="2026-12-20",
         review="리뷰 1만+ · 평점 4.5",
         point="모로코산 손질·절단 갈치 토막 1kg · 간 없음",
         topic="냉동 갈치, 그냥 물에 담가 해동하지 마세요 | 해슬로 모로코 손질 갈치 1kg 15,000원"),
    dict(ep=28, yt="G5IJ6nNUkyw", url="https://link.coupang.com/a/jCQ6F16Lfw",
         name="곰곰 오징어젓 500g × 3개 (총 1.5kg·냉장)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🦑",
         price="28,430원", unit="10g당 190원 · 1개 9,770원, 3개 사면 880원 절약", tracked="2026-12-20",
         review="리뷰 5.2만+ · 평점 4.5",
         point="양념젓갈 61%(오징어 70%) · 무말랭이무침 10% · HACCP",
         topic="오징어젓, 봉지에 숟가락 꽂아 두지 마세요 | 곰곰 오징어젓 500g × 3개 28,430원"),
    dict(ep=29, yt="GU1NBzF-Wiw", url="https://link.coupang.com/a/jCXlZAp36q",
         name="꼬손 향이 고소한 참기름 1.8L × 1개 (볶은참깨 100%·HACCP)",
         label="대용량 비교", cats=["bulk"], emoji="🫙",
         price="18,170원", unit="10ml당 101원 · 3개 53,790원(720원 절약) · 4개 71,220원(1,460원 절약)", tracked="2026-12-20",
         review="리뷰 5천+ · 평점 4.5",
         point="볶은참깨 100% 전통 압착 · 3회 필터링 · HACCP",
         topic="참기름, 절대 냉장고에 넣어 두지 마세요 | 꼬손 향이 고소한 참기름 1.8L 18,170원"),
    dict(ep=30, yt="O1hb6rID3rU", url="https://link.coupang.com/a/jDesu6TI2S",
         name="디스이즈잇 여수 돌산 갓김치 3kg × 2개 (총 6kg·냉장)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="48,300원", unit="100g당 805원 · 1개 24,900원 → 2개 사면 1,500원 절약", tracked="2026-12-20",
         review="리뷰 1.4만+ · 평점 4.5",
         point="절임갓 78%(갓 국산 98%) · 여수 돌산 갓김치 6kg",
         topic="갓김치, 다른 김치랑 섞어 담지 마세요 | 디스이즈잇 여수 돌산 갓김치 3kg×2개 48,300원"),
    dict(ep=31, yt="vt5G-S1PsvI", url="https://link.coupang.com/a/jDpnSI50Bo",
         name="인우 더맛나 파김치 1kg × 1개 (냉장)",
         label="김치·반찬", cats=["kimchi"], emoji="🥬",
         price="11,590원", unit="100g당 1,159원 · 와우회원가 기준(12,200원→5%)", tracked="2026-12-20",
         review="리뷰 2.2만+ · 평점 4.5",
         point="파 90% · 중국 원산지 · 비살균제품",
         topic="파김치, 먹다 남은 거 봉지째 두지 마세요 | 인우 더맛나 파김치 1kg 11,590원"),
    dict(ep=32, yt="KG2f7vbqm2U", url="https://link.coupang.com/a/jDAdZULHVc",
         name="곰곰 국내산 오이소박이 800g × 1개 (냉장·5~6개입 소포장)",
         label="김치·반찬", cats=["kimchi"], emoji="🥒",
         price="11,530원", unit="100g당 1,441원 · 와우회원가 기준(일반 12,140원)", tracked="2026-12-20",
         review="리뷰 2,824 · 평점 4.5",
         point="국내산 오이 98% · 5~6개입 용기 소포장 · HACCP",
         topic="오이소박이, 뚜껑 열고 두면 사흘 만에 물러요 | 곰곰 국내산 오이소박이 800g 11,530원"),
    dict(ep=33, yt="9zkswJvqAJA", url="https://link.coupang.com/a/jD6JC8ZwD6",
         name="비비고 백김치 900g × 2봉 (냉장·HACCP)",
         label="김치·반찬", cats=["kimchi"], emoji="🥬",
         price="15,900원", unit="100g당 883원 · 31,800원 → 50% 할인", tracked="2026-12-21",
         review="리뷰 4,466 · 평점 4.5",
         point="비비고 백김치 900g×2봉 · HACCP · CJ제일제당 유통",
         topic="시어진 백김치, 김치찌개도 못 끓여 버리셨죠? | 비비고 백김치 900g × 2봉 15,900원"),
    dict(ep=34, yt="9c2kR1HyZEQ", url="https://link.coupang.com/a/jEtPMCl5xI",
         name="종가집 오래오래 시원한 동치미 1.2kg × 1개 (냉장·HACCP)",
         label="김치·반찬", cats=["kimchi"], emoji="🥣",
         price="10,900원", unit="100g당 908원 · 일반가 14,190원(23% 할인)", tracked="2026-12-21",
         review="리뷰 13,319 · 평점 4.5",
         point="종가집 동치미 1.2kg · HACCP · 대상(주) 제조",
         topic="시판 동치미, 밋밋하거나 시어졌다고 버리셨죠? | 종가집 오래오래 시원한 동치미 1.2kg 10,900원"),
    dict(ep=35, yt="ZmSS4QxUUmc", url="https://link.coupang.com/a/jEyr5onAei",
         name="팽현숙 최양락의 맛있는 옛날 깍두기 3kg × 1개 (냉장·HACCP)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="12,730원", unit="100g당 424원 · 14,990원 → 15% 할인", tracked="2026-12-21",
         review="리뷰 27,774 · 평점 4.5",
         point="옛날 깍두기 3kg · 무 98% 국산 · HACCP",
         topic="깍두기, 통째로 꺼내 먹으면 사흘 만에 물러져요 | 팽현숙 최양락의 맛있는 옛날 깍두기 3kg 12,730원"),
    dict(ep=36, yt="TG7PPl-r0NM", url="https://link.coupang.com/a/jETKQgfKmq",
         name="해맑은푸드 백진미채 (냉동) 400g × 1봉 (조미건어포·지퍼백)",
         label="김치·반찬", cats=["kimchi"], emoji="🦑",
         price="15,980원", unit="100g당 3,995원 · 23,900원 → 33% 할인(와우할인)", tracked="2026-12-21",
         review="리뷰 38,577 · 평점 4.7",
         point="해맑은푸드 백진미채 400g · 오징어 88% · 지퍼백",
         topic="진미채볶음, 하루 만에 돌처럼 딱딱해졌다면 | 해맑은푸드 백진미채 (냉동) 400g 15,980원"),
    dict(ep=37, yt="7eUPlYdMBLU", url="https://link.coupang.com/a/jzzLMRAKs0",
         url2="https://link.coupang.com/a/jvYyszI4l2",
         url2_label="코멧 밀폐용기 10조 보기 · 22,990원 (2026-12-25)",
         name="곰곰 국내산 포기김치 4kg × 1개 (냉장·HACCP)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="20,400원", unit="100g당 510원 · 로켓프레시", tracked="2026-12-25",
         review="리뷰 3.3만+ · 평점 4.5",
         point="4kg은 약 4리터 → 1리터 통 4~5개 · 용기는 코멧 BPA FREE 밀폐용기 10조 세트 22,990원(1조당 2,299원꼴) · 2026-12-25 기준",
         topic="김치 4kg 사면 반찬통 몇 개가 필요할까?"),
    dict(ep=38, yt="F7QrVQGvu0o", url="https://link.coupang.com/a/jEyr5onAei",
         name="팽현숙 최양락의 맛있는 옛날 깍두기 3kg × 1개 (냉장·HACCP)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="14,990원", unit="100g당 500원 · 로켓프레시", tracked="2026-12-26",
         review="리뷰 1.8만+ · 평점 4.5",
         point="3kg 14,990원 → 50g 한 접시로 나누면 60접시·접시당 약 250원(14,990÷60=249.8원) · 100g당 500원 · 로켓프레시(15,000원 이상 주문 조건, 단독 14,990원은 10원 부족 가능) · 50g은 계산 예시 가정",
         topic="깍두기 한 접시가 250원?"),
    dict(ep=39, yt="2P-SP6B0tTA", url="https://link.coupang.com/a/jBMBRMQyvA",
         url2="https://link.coupang.com/a/jDpnSI50Bo",
         url2_label="인우 더맛나 파김치 1kg 보기 · 12,200원 (2026-12-27)",
         name="팽현숙 최양락의 맛있는 옛날 총각김치 1.5kg × 1개 (냉장·HACCP)",
         label="김치·반찬 · 대용량", cats=["kimchi", "bulk"], emoji="🥬",
         price="14,900원", unit="100g당 993원 · 로켓프레시 · 파김치 12,200원(100g당 1,220원)", tracked="2026-12-27",
         review="리뷰 2.0만+ (총각김치) · 2.2만+ (파김치) · 평점 4.5",
         point="총각김치 1.5kg 14,900원(100g당 993원) vs 파김치 1kg 12,200원(100g당 1,220원) → 이 두 상품 기준, 파김치가 100g당 227원(약 23%) 더 비쌈 · 가격표만 보면 총각김치가 2,700원 더 비싸 보이지만 양이 1.5배(1,500g vs 1,000g) · 로켓프레시 2종 · 2026-12-27 기준",
         topic="총각김치 vs 파김치, 100g당 얼마 차이 날까?"),
]

LABEL_TO_FILTER = [
    ("kimchi", "김치·반찬"),
    ("bulk", "대용량 비교"),
    ("kitchen", "주방용품"),
]


def esc(s):
    return html.escape(s, quote=True)


def card_html(it):
    cats = " ".join(it["cats"])
    copy_id = f"name-{it['ep']:02d}"
    tag = f'<span class="tag">{esc(it["label"])}</span>' if it["label"] else ""
    compare = f'{it["review"]} · {it["point"]}'
    extra = ""
    if it.get("url2"):
        extra = f'''
          <a class="btn btn-ghost" style="grid-column:1/-1" href="{esc(it['url2'])}" target="_blank" rel="sponsored nofollow noopener">🥡 {esc(it.get('url2_label', '함께 본 상품 보기'))}</a>'''
    return f'''      <article class="card" data-cats="{cats}" data-ep="{it['ep']}" id="ep-{it['ep']:02d}">
        <div class="card-head">
          <span class="ep">EP {it['ep']:02d}</span>
          {tag}
          <span class="emoji" aria-hidden="true">{it['emoji']}</span>
        </div>
        <div class="name-row">
          <h3 class="name" id="{copy_id}" lang="ko">{esc(it['name'])}</h3>
          <button class="copy" type="button" data-copy="{copy_id}" aria-label="{esc(it['name'])} 상품명 복사">
            <span class="copy-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6.5A2.5 2.5 0 0 1 7.5 4H15"/></svg></span><span class="copy-text">복사</span>
          </button>
        </div>
        <p class="topic"><span class="topic-mark" aria-hidden="true">▶</span> 쇼츠 주제 · {esc(it['topic'])}</p>
        <p class="point"><span class="point-mark">비교 포인트</span>{esc(compare)}</p>
        <div class="meta">
          <div class="price"><strong>{esc(it['price'])}</strong><span>{esc(it['unit'])}</span></div>
          <div class="tracked">{it['tracked']} 가격 추적 기준</div>
        </div>
        <div class="cta">
          <a class="btn btn-primary" href="{esc(it['url'])}" target="_blank" rel="sponsored nofollow noopener">쿠팡에서 보기 <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" width="15" height="15" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          <a class="btn btn-ghost" href="https://youtube.com/shorts/{it['yt']}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" width="15" height="15" aria-hidden="true"><path d="M8 5.6v12.8a1 1 0 0 0 1.52.85l10.2-6.4a1 1 0 0 0 0-1.7L9.52 4.75A1 1 0 0 0 8 5.6z"/></svg> 쇼츠 보기</a>{extra}
        </div>
      </article>'''


def main():
    items = sorted(ITEMS, key=lambda x: x["ep"], reverse=True)  # newest first
    counts = {"all": len(items), "kimchi": 0, "bulk": 0, "kitchen": 0}
    for it in items:
        for c in it["cats"]:
            counts[c] += 1

    cards = "\n".join(card_html(it) for it in items)

    index = f'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>살림살이 노트 — 사기 전에 비교하는 20초 살림 정보</title>
  <meta name="description" content="살림살이 노트가 소개한 김치·반찬·대용량·주방용품을 한 곳에서. 상품명 복사, 참고 가격, 핵심 비교 포인트, 쿠팡 링크와 관련 쇼츠를 모았습니다.">
  <meta name="theme-color" content="#FBF5EC">
  <meta property="og:type" content="website">
  <meta property="og:title" content="살림살이 노트 — 사기 전에 비교하는 20초 살림 정보">
  <meta property="og:description" content="사기 전에 비교하고, 사고 나서 후회하지 않도록. 우리 집 생활비를 아껴주는 20초 살림 정보.">
  <meta property="og:site_name" content="살림살이 노트">
  <meta property="og:url" content="{HUB_URL}">
  <link rel="canonical" href="{HUB_URL}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="app">
    <header class="hero">
      <div class="brand">
        <span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.5h16l-1.4 9.2a2 2 0 0 1-2 1.7H7.4a2 2 0 0 1-2-1.7L4 9.5z"/><path d="M8.5 9.5V7a3.5 3.5 0 0 1 7 0v2.5"/><path d="M9.5 13.5v3M14.5 13.5v3"/></svg></span>
        <span class="brand-name">살림살이 노트</span>
      </div>
      <h1>사기 전에 비교하고,<br><em>사고 나서 후회하지 않도록.</em></h1>
      <p class="lede">우리 집 생활비를 아껴주는 20초 살림 정보</p>
      <div class="hero-actions">
        <a class="chip-link" href="{CHANNEL_URL}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.6v12.8a1 1 0 0 0 1.52.85l10.2-6.4a1 1 0 0 0 0-1.7L9.52 4.75A1 1 0 0 0 8 5.6z"/></svg> 유튜브 · @살림살이노트</a>
        <a class="chip-link" href="#all" data-jump="all">김치·반찬 모아보기</a>
      </div>
    </header>

    <section class="notice" aria-label="대가성 고지 및 가격 안내">
      <div class="notice-box">
        <span class="notice-tag">대가성 고지</span>
        <p class="notice-main">이 게시물은 쿠팡파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
      </div>
      <div class="notice-box notice-sub">
        <span class="notice-tag">가격 안내</span>
        <p>가격·배송 조건은 시점에 따라 달라질 수 있으며, 와우 회원가와 일반가가 다를 수 있습니다.</p>
      </div>
    </section>

    <nav class="filters" aria-label="카테고리">
      <div class="filters-scroll">
        <button class="filter" type="button" data-filter="all" aria-pressed="true">전체 <span class="count">{counts['all']}</span></button>
        <button class="filter" type="button" data-filter="kimchi" aria-pressed="false">김치·반찬 <span class="count">{counts['kimchi']}</span></button>
        <button class="filter" type="button" data-filter="bulk" aria-pressed="false">대용량 비교 <span class="count">{counts['bulk']}</span></button>
        <button class="filter" type="button" data-filter="kitchen" aria-pressed="false">주방용품 <span class="count">{counts['kitchen']}</span></button>
      </div>
      <div class="search-wrap">
        <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>
        <input id="search" class="search" type="search" inputmode="search" placeholder="상품명 검색 (예: 김치, 참기름)" aria-label="상품명 검색" autocomplete="off">
      </div>
    </nav>

    <main>
      <div class="section-head">
        <h2 id="view-title">전체 상품</h2>
        <p id="view-note">최신 회차부터 · {counts['all']}개</p>
      </div>

      <section id="grid" class="grid" aria-live="polite">
{cards}
      </section>
      <p id="empty" class="empty" hidden>검색 결과가 없어요. 다른 단어로 찾아보세요.</p>
    </main>

    <footer class="footer">
      <p class="footer-brand">살림살이 노트</p>
      <p>이 게시물은 쿠팡파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
      <p>가격·배송 조건은 시점에 따라 달라질 수 있으며, 와우 회원가와 일반가가 다를 수 있습니다. 리뷰 수·평점·가격은 각 회차 게시 시점에 확인한 참고값입니다.</p>
      <p class="footer-links"><a href="{CHANNEL_URL}" target="_blank" rel="noopener">유튜브 @살림살이노트</a><span aria-hidden="true"> · </span><a href="#top">맨 위로</a></p>
    </footer>
  </div>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>
  <script src="app.js"></script>
</body>
</html>
'''
    (OUT / "index.html").write_text(index, encoding="utf-8")
    print("wrote index.html", len(index), "chars,", len(items), "items; counts", counts)


if __name__ == "__main__":
    main()
