from openai import AsyncOpenAI
from typing import Literal

from src.common.enums import ModelNameEnum


class OpenAIClient:
    def __init__(self, openai_api_key: str):
        self.client = AsyncOpenAI(api_key=openai_api_key)

    async def create_response(
        self,
        model: ModelNameEnum,
        prompt: str,
        image_url: str | None = None,
        base64_image: str | None = None,
        image_detail: Literal["auto", "low", "high"] = "auto",
        response_format: dict | None = None,
        reasoning_effort: Literal["none", "low", "medium", "high"] = "medium",
    ):
        """
        OpenAI Responses AI를 사용하여 응답을 생성합니다

        Args:
            model: 사용할 모델
            prompt: 프롬프트 텍스트
            image_url: 이미지 URL (선택)
            base64_image: Base64 인코딩된 이미지 (선택)
            image_detail: 이미지 상세도
            response_format: 응답 형식 (예: {"type": "json_object"})
            reasoning_effort: 추론 강도 (none은 gpt-5.1만 지원)

        Returns:
            응답 텍스트
        """

        if reasoning_effort == "none" and model != ModelNameEnum.GPT_5_1.value:
            raise ValueError("reasoning_effort 'none' is only supported for gpt-5.1")

        messages = [
            {
                "type": "input_text",
                "text": prompt,
            }
        ]

        if image_url:
            messages.append(
                {
                    "type": "input_image",
                    "image_url": image_url,
                    "detail": image_detail,
                }
            )
        elif base64_image:
            messages.append(
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                    "detail": image_detail,
                }
            )

        response = await self.client.responses.create(
            model=model,
            input=[
                {
                    "role": "user",
                    "content": messages,
                }
            ],
            reasoning={"effort": reasoning_effort},
            text=response_format,
        )

        return response.output_text
