from pydantic import BaseModel
from typing import List, Dict

class RoadmapRequest(BaseModel):
    skill: str
    level: str
    personality: str

class NodeData(BaseModel):
    title: str
    description: str
    syllabus: List[str]
    miniTest: str

class RoadmapNode(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: NodeData

class RoadmapEdge(BaseModel):
    id: str
    source: str
    target: str

class RoadmapResponse(BaseModel):
    nodes: List[RoadmapNode]
    edges: List[RoadmapEdge]
