from __future__ import annotations

from fastapi import APIRouter, HTTPException

from schemas.entity_types import NlpExtractRequest, NlpExtractResponse
from core.schema_builder import extract_storefront_spec
from core.ner_model import NerEntityExtractor

router = APIRouter()
entity_extractor = NerEntityExtractor()

@router.post("/extract", response_model=NlpExtractResponse)
async def extract_nlp_metadata(body: NlpExtractRequest) -> NlpExtractResponse:
    if body.prompt is not None and body.transcript is not None:
        raise HTTPException(
            status_code=400,
            detail={
                "error_code": "AMBIGUOUS_PROMPT",
                "message": "Provide exactly one of prompt or transcript",
            },
        )
    raw_input = body.prompt or body.transcript
    if not raw_input or not raw_input.strip():
        raise HTTPException(status_code=400, detail={"error_code": "EMPTY_PROMPT", "message": "Prompt or transcript cannot be empty"})
    if len(raw_input) > 4000:
        raise HTTPException(status_code=422, detail={"error_code": "PROMPT_TOO_LONG", "message": "Prompt must be 4000 characters or fewer"})

    spec, is_valid, invalid_fields = await extract_storefront_spec(
        raw_input.strip(), language=body.language or "en",
    )

    return NlpExtractResponse(
        storefront_spec=spec,
        is_valid=is_valid,
        raw_prompt=raw_input,
        invalid_fields=invalid_fields,
    )
