# blog_rag_engine.py
import json
import math
import os

class MinimalBlogRAG:
    def __init__(self, knowledge_base_path=None):
        if not knowledge_base_path:
            knowledge_base_path = os.path.join(os.path.dirname(__file__), "blog_chunks.json")
        with open(knowledge_base_path, "r", encoding="utf-8") as f:
            self.knowledge_base = json.load(f)

    def cosine_similarity(self, a, b):
        """Pure python cosine similarity computation (0-dependency)"""
        dot_product = sum(x * y for x, y in zip(a, b))
        magnitude_a = math.sqrt(sum(x * x for x in a))
        magnitude_b = math.sqrt(sum(x * x for x in b))
        if magnitude_a == 0 or magnitude_b == 0:
            return 0.0
        return dot_product / (magnitude_a * magnitude_b)

    def retrieve_wisdom(self, query_vector, top_k=1):
        scores = []
        for chunk in self.knowledge_base:
            score = self.cosine_similarity(query_vector, chunk["embedding"])
            scores.append((score, chunk))
        
        scores.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scores[:top_k]]

    def inject_rag_prompt(self, user_game_summary, retrieved_chunks):
        context_str = "\n\n".join([f"《{c['title']}》:\n{c['content']}" for c in retrieved_chunks])
        
        return f"""
你現在是玩家「未來的自己」(60歲)，請依據玩家在 /life-simulate 中發生的真實經歷進行【人生復盤】。

【玩家人生模擬總結】
{user_game_summary}

【請引用作者 Dan 部落格的核心哲學（已精準檢索）：】
{context_str}

【撰寫要求】
1. 肯定玩家在過程中的努力，對於踩坑（如槓桿爆倉、昂貴保單）給予溫溫暖同理，不埋怨。
2. 引用上方檢索出的 Dan 部落格文章觀點（註明文章標題），點出「人力資本」與「睡得著覺」的重要性。
3. 給出 3 個具體的未來實踐建議。
"""

if __name__ == "__main__":
    rag = MinimalBlogRAG()
    # Test 1: Query vector targeting Leverage wipeout (1st dimension)
    wisdom1 = rag.retrieve_wisdom([0.9, 0.1, 0.0, 0.0])
    print("Test 1 Wisdom Retrieval (Leverage Wipeout):")
    print(json.dumps(wisdom1, indent=2, ensure_ascii=False))
    
    # Test 2: Query vector targeting FIRE success (2nd dimension)
    wisdom2 = rag.retrieve_wisdom([0.0, 0.95, 0.0, 0.0])
    print("\nTest 2 Wisdom Retrieval (FIRE Success):")
    print(json.dumps(wisdom2, indent=2, ensure_ascii=False))
