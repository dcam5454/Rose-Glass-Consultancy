"""
Ψ (Psi) - Internal Consistency ML Model

Specialized neural network for calculating internal narrative consistency
in consulting and HNW communications.

This model focuses on:
- Vocabulary coherence and diversity
- Structural consistency (sentence patterns)
- Thematic unity and flow
- Logical transitions
- Messaging alignment

Philosophy: Coherence is constructed, not discovered. This model detects
patterns of internal consistency, not "correctness."
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from typing import Dict, List, Tuple, Optional
from collections import Counter
import re


class PsiAttentionLayer(nn.Module):
    """Self-attention layer for capturing long-range dependencies in text"""
    
    def __init__(self, hidden_dim: int):
        super().__init__()
        self.hidden_dim = hidden_dim
        self.query = nn.Linear(hidden_dim, hidden_dim)
        self.key = nn.Linear(hidden_dim, hidden_dim)
        self.value = nn.Linear(hidden_dim, hidden_dim)
        self.scale = np.sqrt(hidden_dim)
        
    def forward(self, x):
        Q = self.query(x)
        K = self.key(x)
        V = self.value(x)
        
        scores = torch.matmul(Q, K.transpose(-2, -1)) / self.scale
        attention_weights = F.softmax(scores, dim=-1)
        attended = torch.matmul(attention_weights, V)
        
        return attended, attention_weights


class ConsistencyFeatureExtractor:
    """Extract features specifically relevant to internal consistency"""
    
    def __init__(self):
        self.transition_patterns = {
            'sequential': ['first', 'second', 'third', 'next', 'then', 'finally'],
            'causal': ['because', 'therefore', 'thus', 'hence', 'as a result'],
            'contrast': ['however', 'although', 'despite', 'nevertheless', 'whereas'],
            'addition': ['furthermore', 'moreover', 'additionally', 'also', 'besides'],
            'conclusion': ['in conclusion', 'to summarize', 'overall', 'in summary']
        }
        
    def extract_consistency_features(self, text: str) -> Dict[str, float]:
        """Extract features for consistency analysis"""
        sentences = self._split_sentences(text)
        words = text.lower().split()
        total_words = len(words)
        
        features = {}
        
        # 1. Vocabulary Coherence
        unique_words = len(set(words))
        features['vocabulary_diversity'] = unique_words / max(total_words, 1)
        
        word_freq = Counter(words)
        top_5_freq = sum(count for _, count in word_freq.most_common(5))
        features['top_word_concentration'] = top_5_freq / max(total_words, 1)
        
        # 2. Sentence Length Consistency
        if sentences:
            sent_lengths = [len(s.split()) for s in sentences]
            features['avg_sentence_length'] = np.mean(sent_lengths)
            features['sentence_length_std'] = np.std(sent_lengths)
            features['sentence_length_consistency'] = 1 / (1 + features['sentence_length_std'])
        else:
            features['avg_sentence_length'] = 0
            features['sentence_length_std'] = 0
            features['sentence_length_consistency'] = 0
        
        # 3. Transition Word Analysis
        total_transitions = 0
        for category, patterns in self.transition_patterns.items():
            count = sum(1 for word in words if word in patterns)
            features[f'transition_{category}'] = count
            total_transitions += count
        
        features['total_transitions'] = total_transitions
        features['transition_density'] = total_transitions / max(len(sentences), 1)
        
        # 4. Pronoun Consistency
        first_person = sum(1 for w in words if w in ['i', 'me', 'my', 'we', 'us', 'our'])
        second_person = sum(1 for w in words if w in ['you', 'your', 'yours'])
        third_person = sum(1 for w in words if w in ['he', 'she', 'it', 'they', 'them'])
        
        total_pronouns = first_person + second_person + third_person
        if total_pronouns > 0:
            features['pronoun_first_ratio'] = first_person / total_pronouns
            features['pronoun_second_ratio'] = second_person / total_pronouns
            features['pronoun_third_ratio'] = third_person / total_pronouns
        else:
            features['pronoun_first_ratio'] = 0
            features['pronoun_second_ratio'] = 0
            features['pronoun_third_ratio'] = 0
        
        # 5. Temporal Consistency
        temporal_markers = ['now', 'then', 'before', 'after', 'during', 'while',
                          'yesterday', 'today', 'tomorrow', 'always', 'never']
        temporal_count = sum(1 for word in words if word in temporal_markers)
        features['temporal_marker_density'] = temporal_count / max(total_words, 1)
        
        # 6. Syntactic Parallelism
        if len(sentences) > 1:
            sentence_starts = [sent.split()[0].lower() if sent.split() else '' for sent in sentences]
            start_freq = Counter(sentence_starts)
            parallel_structures = sum(1 for count in start_freq.values() if count > 1)
            features['syntactic_parallelism'] = parallel_structures / len(sentences)
        else:
            features['syntactic_parallelism'] = 0
        
        # 7. Thematic Focus
        content_words = [w for w in words if len(w) > 3 and w.isalpha()]
        if content_words:
            content_freq = Counter(content_words)
            top_theme = content_freq.most_common(1)[0][1] if content_freq else 0
            features['thematic_concentration'] = top_theme / len(content_words)
        else:
            features['thematic_concentration'] = 0
        
        # 8. Question/Statement Balance
        question_count = text.count('?')
        statement_count = len(sentences) - question_count
        features['question_ratio'] = question_count / max(len(sentences), 1)
        
        # 9. Emphasis Markers
        features['exclamation_count'] = text.count('!')
        features['capitalized_words'] = sum(1 for word in text.split() if word.isupper() and len(word) > 1)
        
        return features
    
    def _split_sentences(self, text: str) -> List[str]:
        """Split text into sentences"""
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]


class PsiConsistencyModel(nn.Module):
    """Deep learning model for Ψ (Internal Consistency) prediction"""
    
    def __init__(
        self, 
        feature_dim: int = 25, 
        embedding_dim: int = 768,
        hidden_dims: List[int] = [512, 256, 128]
    ):
        super().__init__()
        
        # Feature processing branch
        self.feature_processor = nn.Sequential(
            nn.Linear(feature_dim, hidden_dims[0]),
            nn.BatchNorm1d(hidden_dims[0]),
            nn.ReLU(),
            nn.Dropout(0.3)
        )
        
        # Embedding processing branch
        self.embedding_processor = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dims[0]),
            nn.BatchNorm1d(hidden_dims[0]),
            nn.ReLU(),
            nn.Dropout(0.3)
        )
        
        # Attention mechanism
        self.attention = PsiAttentionLayer(hidden_dims[0])
        
        # Combined processing
        combined_dim = hidden_dims[0] * 2
        
        layers = []
        prev_dim = combined_dim
        for hidden_dim in hidden_dims[1:]:
            layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                nn.BatchNorm1d(hidden_dim),
                nn.ReLU(),
                nn.Dropout(0.2)
            ])
            prev_dim = hidden_dim
        
        # Output layer
        layers.extend([
            nn.Linear(prev_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
            nn.Sigmoid()
        ])
        
        self.output_network = nn.Sequential(*layers)
        
    def forward(self, features: torch.Tensor, embeddings: torch.Tensor):
        feat_processed = self.feature_processor(features)
        embed_processed = self.embedding_processor(embeddings)
        
        combined = torch.cat([feat_processed, embed_processed], dim=1)
        
        if len(combined.shape) == 3:
            attended, _ = self.attention(combined)
            combined = attended.mean(dim=1)
        
        psi = self.output_network(combined)
        return psi.squeeze()


class PsiTrainer:
    """Trainer for the Psi consistency model"""
    
    def __init__(self, model: PsiConsistencyModel, device: str = 'cpu'):
        self.model = model.to(device)
        self.device = device
        self.feature_extractor = ConsistencyFeatureExtractor()
    
    def prepare_batch(self, texts: List[str]) -> torch.Tensor:
        """Prepare batch of texts for model input"""
        all_features = []
        for text in texts:
            features = self.feature_extractor.extract_consistency_features(text)
            feature_vector = list(features.values())
            all_features.append(feature_vector)
        
        return torch.FloatTensor(all_features).to(self.device)
    
    def predict(self, text: str) -> Tuple[float, Dict[str, float]]:
        """Predict Psi value for a single text"""
        self.model.eval()
        
        features = self.feature_extractor.extract_consistency_features(text)
        feature_vector = list(features.values())
        feature_tensor = torch.FloatTensor([feature_vector]).to(self.device)
        
        # Create dummy embeddings for simplified version
        dummy_embeddings = torch.zeros(1, 768).to(self.device)
        
        with torch.no_grad():
            psi = self.model(feature_tensor, dummy_embeddings).item()
        
        return psi, features


def create_psi_model(feature_dim: int = 25) -> Tuple[PsiConsistencyModel, PsiTrainer]:
    """Create and return a Psi model and trainer"""
    model = PsiConsistencyModel(feature_dim=feature_dim)
    trainer = PsiTrainer(model)
    return model, trainer


def calculate_psi_heuristic(text: str) -> float:
    """
    Quick heuristic calculation of Psi without full model.
    Used for rapid consulting analysis.
    """
    extractor = ConsistencyFeatureExtractor()
    features = extractor.extract_consistency_features(text)
    
    # Weighted combination of key features
    psi = (
        features['sentence_length_consistency'] * 0.25 +
        features['transition_density'] * 0.20 +
        features['thematic_concentration'] * 0.20 +
        features['vocabulary_diversity'] * 0.15 +
        (1 - features['question_ratio']) * 0.10 +
        features['syntactic_parallelism'] * 0.10
    )
    
    return min(1.0, max(0.0, psi))


if __name__ == "__main__":
    # Example usage
    extractor = ConsistencyFeatureExtractor()
    
    # High consistency text
    high_consistency = """
    Our analysis reveals three key findings. First, market conditions favor expansion.
    Second, our competitive position remains strong. Third, customer satisfaction 
    continues to improve. Therefore, we recommend proceeding with the growth initiative.
    """
    
    # Low consistency text
    low_consistency = """
    The project is going well? Markets are volatile. We should maybe consider 
    alternatives. Pizza for lunch! The team needs more resources but budget is tight.
    What do you think about the weather?
    """
    
    print("=" * 60)
    print("Ψ (Psi) CONSISTENCY MODEL - Demo")
    print("=" * 60)
    
    for name, text in [("High Consistency", high_consistency), ("Low Consistency", low_consistency)]:
        features = extractor.extract_consistency_features(text)
        psi = calculate_psi_heuristic(text)
        
        print(f"\n{name}:")
        print(f"  Ψ Score: {psi:.3f}")
        print(f"  Key features:")
        print(f"    - Sentence consistency: {features['sentence_length_consistency']:.3f}")
        print(f"    - Transition density: {features['transition_density']:.3f}")
        print(f"    - Thematic concentration: {features['thematic_concentration']:.3f}")
