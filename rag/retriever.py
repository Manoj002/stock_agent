from config.settings import HYBRID_K
from rank_bm25 import BM25Okapi
import numpy as np

# simple stop words list
STOP_WORDS = {
    "what", "was", "is", "the", "a", "an", "and", "or", "but", 
    "in", "on", "at", "to", "for", "of", "with", "by", "from",
    "how", "did", "does", "were", "are", "be", "been", "has", "have"
}

class HybridRetriever:
    def __init__(self, collection, k=3):
        self.collection = collection
        self.k = k
        
        # load all chunks into memory
        all_data = collection.get()
        self.documents = all_data["documents"]
        self.metadatas = all_data["metadatas"]
        self.ids = all_data["ids"]
        
        # build BM25 index
        # tokenise each document into words
        # tokenised = [doc.lower().split() for doc in self.documents]
        tokenised = [self.tokenise(doc) for doc in self.documents]
        self.bm25 = BM25Okapi(tokenised)
        
        print(f"HybridRetriever ready — {len(self.documents)} chunks indexed")
    
    def _vector_search(self, query: str) -> dict:
        results = self.collection.query(
            query_texts=[query],
            n_results=self.k * 2  # cast wider net before fusion
        )
        return {
            id: rank + 1  # rank starts at 1
            for rank, id in enumerate(results["ids"][0])
        }

    def tokenise(self, text: str) -> list:
        tokens = text.lower().split()
        return [t for t in tokens if t not in STOP_WORDS]
    
    def _bm25_search(self, query: str) -> dict:
        # update in HybridRetriever
        tokenised = [self.tokenise(doc) for doc in self.documents]
        self.bm25 = BM25Okapi(tokenised)

        tokenised_query = self.tokenise(query)
        scores = self.bm25.get_scores(tokenised_query)
        
        # get top k*2 indices sorted by score
        top_indices = np.argsort(scores)[::-1][:self.k * 2]
        
        return {
            self.ids[i]: rank + 1  # rank starts at 1
            for rank, i in enumerate(top_indices)
        }
    
    def _rrf_fusion(self, vector_ranks: dict, bm25_ranks: dict, k=60) -> list:
        all_ids = set(vector_ranks.keys()) | set(bm25_ranks.keys())
        
        rrf_scores = {}
        for id in all_ids:
            vector_score = 1 / (k + vector_ranks.get(id, 1000))
            bm25_score = 1 / (k + bm25_ranks.get(id, 1000))
            rrf_scores[id] = vector_score + bm25_score
        
        # sort by RRF score descending
        return sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)
    
    def retrieve(self, query: str) -> list:
        # 1. run both searches
        vector_ranks = self._vector_search(query)
        bm25_ranks = self._bm25_search(query)
        
        # 2. fuse via RRF
        fused = self._rrf_fusion(vector_ranks, bm25_ranks)
        
        # 3. return top k chunks with content
        top_k_ids = [id for id, score in fused[:self.k]]
        
        results = []
        for id in top_k_ids:
            idx = self.ids.index(id)
            results.append({
                "content": self.documents[idx],
                "metadata": self.metadatas[idx],
                "id": id
            })
        
        return results