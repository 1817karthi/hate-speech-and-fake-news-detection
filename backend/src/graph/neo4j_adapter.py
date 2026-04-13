from __future__ import annotations

from typing import Dict, Any

from neo4j import GraphDatabase


class Neo4jAdapter:
    def __init__(self, uri: str, user: str, password: str):
        self._driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self) -> None:
        self._driver.close()

    def get_neighbors(self, post_id: str, limit: int = 5) -> list[dict[str, Any]]:
        """
        Example query: fetch neighboring posts/hashtags for a given post.
        """
        cypher = """
        MATCH (p:Post {id: $post_id})-[:SIMILAR|:HAS*1..2]-(n)
        RETURN DISTINCT n.id AS id, labels(n) AS labels
        LIMIT $limit
        """
        with self._driver.session() as session:
            result = session.run(cypher, post_id=post_id, limit=limit)
            return [r.data() for r in result]


