from pydantic import BaseModel, Field

from app.services.llm import llm
from app.schemas.shopping import ShoppingRequest


class ShoppingIntent(BaseModel):
    product_category: str = Field(
        description="Broad category of the requested product"
    )

    product_type: str = Field(
        description="Specific type of product the user wants"
    )

    key_requirements: list[str] = Field(
        description="Important product requirements extracted from the query"
    )

    search_keywords: list[str] = Field(
        description="Useful keywords for searching marketplaces"
    )

    clarification_needed: bool = Field(
        description="Whether essential information is missing"
    )

    clarification_questions: list[str] = Field(
        description="Questions to ask if clarification is needed"
    )


intent_model = llm.with_structured_output(ShoppingIntent)


def understand_intent(request: ShoppingRequest) -> ShoppingIntent:

    prompt = f"""
    You are an intelligent shopping assistant.

    Understand the user's shopping requirements.

    User request:
    {request.model_dump(exclude_none=True)}

    Instructions:
    1. Identify the product category and product type.
    2. Extract important requirements.
    3. Generate useful marketplace search keywords.
    4. Identify genuinely missing essential information.
    5. Never invent user preferences or requirements.
    6. Do not ask questions about information already provided.
    7. If enough information is available, clarification_needed must be false.
    """

    return intent_model.invoke(prompt)