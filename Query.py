from typing import Dict, List, Tuple


class Query():
    def __init__(self, json_info: Dict):
        self.question: str = json_info['Q']
        self.answer: str = json_info['A']

        self.related_nodes: List[int] = json_info['related_nodes']

        # triple: src dst weight
        self.related_edges: List[Tuple[int, int, int]
                                 ] = json_info['related_edges']

        self.type: str = json_info['type']

    def json(self):
        return {
            'Q': self.question,
            'A': self.answer,
            'related_nodes': self.related_nodes,
            'related_edges': self.related_edges,
            'type': self.type
        }
