from fastapi import APIRouter, Query
from schemas.roadmap import RoadmapRequest, RoadmapResponse
from services.gemini_service import GeminiService
from services.featherless_service import FeatherlessService

router = APIRouter(prefix="/api")
gemini_service = GeminiService()
featherless_service = FeatherlessService()

@router.post("/generate-roadmap", response_model=RoadmapResponse)
async def generate_roadmap(
    request: RoadmapRequest,
    provider: str = Query("featherless", description="AI provider to use: 'gemini' or 'featherless'")
):
    """
    Generate a dynamic skill roadmap based on the user's skill, level, and personality.
    Currently returns mocked React Flow schema data.
    """
    # In the future, this will call the respective AI Service:
    # if provider.lower() == "gemini":
    #     roadmap_data = await gemini_service.generate_roadmap_json(
    #         request.skill, request.level, request.personality
    #     )
    # else:
    #     roadmap_data = await featherless_service.generate_roadmap_featherless(
    #         request.skill, request.level, request.personality
    #     )
    
    # Returning mocked data according to React Flow node/edge schema
    return RoadmapResponse(
        nodes=[
            {
                "id": "1",
                "type": "skillNode",
                "position": {"x": 250, "y": 0},
                "data": {
                    "title": f"Intro to {request.skill}",
                    "description": f"Core fundamentals tailored for a {request.level} learner.",
                    "syllabus": ["Basic Theory", "Environment Setup"],
                    "miniTest": "What is the primary purpose of this skill?"
                }
            },
            {
                "id": "2",
                "type": "skillNode",
                "position": {"x": 100, "y": 150},
                "data": {
                    "title": "Intermediate Application",
                    "description": "Applying the concepts practically.",
                    "syllabus": ["Real-world Examples", "Best Practices"],
                    "miniTest": "How would you solve a common problem using this?"
                }
            },
            {
                "id": "3",
                "type": "skillNode",
                "position": {"x": 400, "y": 150},
                "data": {
                    "title": "Advanced Mastery",
                    "description": f"Complex scenarios suited for a {request.personality} approach.",
                    "syllabus": ["Advanced Architectures", "Performance Optimization"],
                    "miniTest": "Design a scalable solution using this skill."
                }
            }
        ],
        edges=[
            {"id": "e1-2", "source": "1", "target": "2"},
            {"id": "e1-3", "source": "1", "target": "3"}
        ]
    )
