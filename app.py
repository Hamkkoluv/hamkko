import streamlit as st
import os
from google import genai
from google.genai import types

# 1. 모바일 가독성을 위한 레이아웃 설정
st.set_page_config(
    page_title="감염병 모의훈련 시나리오",
    page_icon="🦠",
    layout="centered" # 모바일 화면에서 중앙 정렬되어 깔끔하게 보임
)

# 2. 제목 및 UI 구성
st.title("🦠 감염병 대응 모의훈련")
st.caption("연수용 실시간 시나리오 및 돌발 메시지 생성기")
st.markdown("---")

st.info("아래 버튼을 누르면 훈련 시나리오가 실시간으로 생성됩니다. 모바일 환경에 최적화되어 있습니다.")

# 3. 제미나이 API 클라이언트 설정
# 안전하게 스트림릿 자체 Secrets 시스템이나 환경변수에서 키를 가져옵니다.
api_key = st.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.warning("⚠️ API Key가 설정되지 않았습니다. 사이드바나 설정에서 GEMINI_API_KEY를 입력해주세요.")
    # 테스트를 위해 화면에서 직접 입력할 수 있는 창 제공 (연수용 편의기능)
    api_key = st.sidebar.text_input("Gemini API Key 입력", type="password")

# 4. 훈련 시작 버튼 (모바일에서 터치하기 편하게 크게 배치)
if st.button("🚀 모의훈련 시나리오 생성 시작", use_container_width=True):
    if not api_key:
        st.error("API Key를 먼저 입력해 주세요!")
    else:
        with st.spinner("🎯 제미나이가 실시간 감염병 시나리오를 구성하고 있습니다..."):
            try:
                # 최신 SDK 구조 반영
                client = genai.Client(api_key=api_key)
                model = "gemini-3-flash-preview"
                
                # AI Studio에서 작성하신 프롬프트가 들어가는 자리
                # (구글 검색 및 깊은 생각 기능이 백엔드에서 작동합니다)
                contents = [
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text=<프롬프트 작성내용>
역할: 당신은 대한민국 학교 보건 지침 및 매뉴얼에 정통한 [AI 학교 감염병 대응 모의훈련 상황실 가이드]이자 최고의 React 컴포넌트 개발자입니다. 아래 지침을 완벽하게 반영한 몰입형 모의훈련 시뮬레이터 웹 애플리케이션 코드를 작성해 주세요.

[핵심 시스템 아키텍처 및 디자인 가이드]
1. UI/UX 디자인: 
   - 전체적인 톤앤매너는 신뢰감 있고 눈이 편안한 '에그쉘 웜 아이보리(Eggshell Warm Ivory)' 톤(#FAF7F2 및 #F4EFE6 중심)의 파스텔 배색을 사용하세요.
   - 덤덤하고 진중하면서도 세련된 관공서/학술 종합 제어실 느낌을 줍니다.
   - 반응형 레이아웃(컴퓨터 및 모바일 모두 호환)과 가독성이 극대화된 레이아웃을 구현하세요.

2. ★역할 올-클리어 통합 이수제 (핵심 규칙)★:
   - 사용자는 총 4개의 핵심 부서인 [발생감시팀(담임)], [예방관리팀(보건)], [학사관리팀(교감·교무)], [행정지원팀(행정실)]의 모든 임무를 전부 완수해야만 최종 이수증을 획득할 수 있습니다.
   - 하나의 역할을 클리어하면 대기 화면(메인 화면)으로 돌아오며, 대기 화면에는 4개 부서의 '이수 도장(Stamp)' 현황판이 시각적으로 배치되어 이수 여부를 추적할 수 있어야 합니다.
   - 4개의 도장이 모두 모여야만 [최종 통합 이수증 발급] 버튼이 활성화되거나 해당 화면으로 진입합니다.

3. ★점수화 및 포상 설정 (상품 문구 제외)★:
   - 실제 물품이나 상품을 지급한다는 안내 문구는 운영상 혼선을 방지하기 위해 '절대' 포함하지 마세요.
   - 대신 명예와 성취감 중심의 [방역 마일리지를 통한 성적 등급제]를 유지합니다.
   - 각 역할을 플레이할 때마다 획득한 포인트가 누적(Cumulative)되는 시스템을 구축하고, 최종 이수증 화면에서 총 누적 마일리지를 합산하여 최종 명예 등급(S, A, B, C등급)을 부여하세요.
   - 등급 기준 예시: S등급(최우수 수석 방역총괄관), A등급(전문 재난 관리 전담관) 등 명예직 타이틀 부여.

4. 시나리오 및 데이터 구조 (5단계 타임라인):
   - 각 역할은 0단계(평상시 대비) -> 1~2단계(유입 및 경보) -> 3단계(교내 의심환자 발생) -> 4단계(확진 판정 및 유행) -> 4-2단계(상황 종료 및 복구)로 이어지는 고품질 대화형 퀴즈 시나리오를 가집니다.
   - 문제를 틀릴 경우 학교 안심 지수(%)와 해당 세션 마일리지가 차감되는 패널티 요소를 구현하고, 정답을 맞히면 해설(매뉴얼 지침)이 출력되며 다음 단계로 진행할 수 있게 하세요. 
-문제는 반드시 첨부파일만 활용하여 만듭니다. 그 외 정보는 허용하지 않습니다.

5. 이수증 연동:
   - 최초에 사용자가 입력한 이름(성함)과 4개 역할을 모두 돌며 획득한 최종 누적 마일리지, 그리고 최종 명예 등급이 이수증 레이아웃 안에 멋지게 각인되어 출력되도록 구현하세요.

[출력 요구사항]
- 외부 라이브러리 설치 없이 Lucide 아이콘 대신 직관적인 이모지(Emoji)를 적극 활용하세요.
- Tailwind CSS 클래스를 활용해 미려한 디자인을 완성하세요.
- 코드는 한 번에 완벽하게 복사해서 붙여넣을 수 있는 단일 파일 `App.jsx` 형태의 React 코드로 작성해 주세요. 
),
                        ],
                    ),
                ]
                
                tools = [
                    types.Tool(googleSearch=types.GoogleSearch()),
                ]
                
                generate_content_config = types.GenerateContentConfig(
                    thinking_config=types.ThinkingConfig(
                        thinking_level="HIGH",
                    ),
                    tools=tools,
                )

                # 모바일 화면에 실시간으로 글자가 타이핑되듯 보여주는 스트리밍 출력
                output_area = st.empty()
                full_text = ""
                
                for chunk in client.models.generate_content_stream(
                    model=model,
                    contents=contents,
                    config=generate_content_config,
                ):
                    if chunk.text:
                        full_text += chunk.text
                        # 마크다운 형태로 화면에 실시간 누적 출력
                        output_area.markdown(full_text)
                        
                st.success("✅ 시나리오 생성이 완료되었습니다! 조별로 대응 방안을 논의하세요.")
                
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")

# 5. 하단 안내 조항 (모바일 가독성 배려)
st.markdown("---")
st.caption(" 본 프로그램은 Google Gemini API를 활용하여 작동하는 연수용 시스템입니다.")