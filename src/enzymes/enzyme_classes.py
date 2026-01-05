"""
Data Enzymatics - Core Enzyme Architecture

The four enzyme classes that process data into understanding:
- DIGESTERS: Break data into constituent threads (Ψ-primary)
- CONNECTORS: Bind threads to each other (f-primary)
- MODIFIERS: Add context, weight, temporal markers (ρ, τ-primary)
- ARCHITECTS: Assemble inferences into tertiary structure (q-primary)

Each enzyme has:
- Activation threshold (dimensional ratio required)
- Half-life (decay rate without reinforcement)
- Substrate specificity (what it processes)
- Product type (what it produces)

Philosophy: Processing follows living metabolic principles—not static retrieval.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any, Tuple
from enum import Enum
import time
import math


class EnzymeClass(Enum):
    """The four fundamental enzyme classes"""
    DIGESTER = "digester"      # Ψ-dimension primary - breaks data into threads
    CONNECTOR = "connector"    # f-dimension primary - binds threads together
    MODIFIER = "modifier"      # ρ, τ dimensions primary - adds context
    ARCHITECT = "architect"    # q-dimension primary - assembles inferences


@dataclass
class DimensionalRatio:
    """
    The coherence markers that determine enzyme activation.
    Maps to Rose Glass dimensions.
    """
    psi: float = 0.5      # Ψ - internal consistency
    rho: float = 0.5      # ρ - accumulated wisdom
    q: float = 0.5        # q - moral/emotional activation
    f: float = 0.5        # f - social belonging
    tau: float = 0.5      # τ - temporal depth
    lambda_: float = 0.5  # λ - lens interference
    
    def apply_lens(self, lens_modifiers: Dict[str, float]) -> 'DimensionalRatio':
        """Apply cultural lens epigenetic modification"""
        return DimensionalRatio(
            psi=min(1.0, self.psi * lens_modifiers.get('psi', 1.0)),
            rho=min(1.0, self.rho * lens_modifiers.get('rho', 1.0)),
            q=min(1.0, self.q * lens_modifiers.get('q', 1.0)),
            f=min(1.0, self.f * lens_modifiers.get('f', 1.0)),
            tau=min(1.0, self.tau * lens_modifiers.get('tau', 1.0)),
            lambda_=min(1.0, self.lambda_ * lens_modifiers.get('lambda_', 1.0))
        )
    
    def dominant_dimension(self) -> str:
        """Which dimension is most activated"""
        dims = {
            'psi': self.psi,
            'rho': self.rho,
            'q': self.q,
            'f': self.f,
            'tau': self.tau,
            'lambda': self.lambda_
        }
        return max(dims, key=dims.get)
    
    def to_charge_signature(self) -> List[float]:
        """
        Convert to ion charge pattern.
        Shape is emergent from charge dynamics.
        """
        return [
            self.psi - 0.5,
            self.rho - 0.5,
            self.q - 0.5,
            self.f - 0.5,
            self.tau - 0.5,
            self.lambda_ - 0.5
        ]


@dataclass
class Thread:
    """
    A digested unit of data.
    The amino acid equivalent in data metabolism.
    """
    content: Any
    source_ratio: DimensionalRatio
    extraction_time: float = field(default_factory=time.time)
    charge_signature: List[float] = field(default_factory=list)
    thread_type: str = "generic"
    confidence: float = 1.0
    
    def __post_init__(self):
        if not self.charge_signature:
            self.charge_signature = self.source_ratio.to_charge_signature()


@dataclass
class Inference:
    """
    Assembled understanding from threads.
    The protein equivalent in data metabolism.
    """
    threads: List[Thread]
    structure_type: str  # primary, secondary, tertiary, quaternary
    coherence_markers: DimensionalRatio
    synthesis_time: float = field(default_factory=time.time)
    functional: bool = False  # becomes enzyme when True
    insight: str = ""
    confidence: float = 0.5
    
    def fold(self) -> 'Inference':
        """
        Self-assembly into higher-order structure.
        Tertiary structure = functional inference.
        """
        structures = ['primary', 'secondary', 'tertiary', 'quaternary']
        current_idx = structures.index(self.structure_type)
        if current_idx < len(structures) - 1:
            self.structure_type = structures[current_idx + 1]
            if self.structure_type == 'tertiary':
                self.functional = True
        return self


class Enzyme(ABC):
    """
    Base class for all enzymes.
    
    Enzymes are processing units with:
    - Activation thresholds
    - Half-life (decay without reinforcement)
    - Substrate specificity
    - Product generation
    """
    
    def __init__(
        self,
        enzyme_class: EnzymeClass,
        activation_threshold: float = 0.5,
        half_life_seconds: float = 60.0,
        specificity: float = 0.8
    ):
        self.enzyme_class = enzyme_class
        self.activation_threshold = activation_threshold
        self.initial_half_life = half_life_seconds
        self.half_life = half_life_seconds
        self.specificity = specificity
        
        self.creation_time = time.time()
        self.last_activity = time.time()
        self.activity_count = 0
        self.reinforcement_count = 0
        self.active = True
    
    @property
    def age(self) -> float:
        """Time since creation in seconds"""
        return time.time() - self.creation_time
    
    @property
    def time_since_activity(self) -> float:
        """Time since last catalytic action"""
        return time.time() - self.last_activity
    
    @property
    def remaining_life(self) -> float:
        """
        Remaining potency based on half-life decay.
        Returns value between 0 and 1.
        """
        decay_periods = self.time_since_activity / self.half_life
        return 0.5 ** decay_periods
    
    def reinforce(self, strength: float = 1.0):
        """
        Reinforce enzyme when insight proves useful.
        Extends half-life and resets decay clock.
        """
        self.half_life = min(
            self.initial_half_life * 3,  # Max 3x extension
            self.half_life * (1 + 0.5 * strength)
        )
        self.last_activity = time.time()
        self.reinforcement_count += 1
    
    def should_decay(self) -> bool:
        """Check if enzyme should be deactivated due to decay"""
        return self.remaining_life < 0.1
    
    @abstractmethod
    def can_bind(self, substrate: Any, ratio: DimensionalRatio) -> bool:
        """Check if enzyme can bind to this substrate given dimensional ratio"""
        pass
    
    @abstractmethod
    def catalyze(self, substrate: Any, ratio: DimensionalRatio) -> Any:
        """Process substrate and return product"""
        pass
    
    def process(self, substrate: Any, ratio: DimensionalRatio) -> Any:
        """Full processing cycle with lifecycle management"""
        if not self.active:
            return None
        
        if self.should_decay():
            self.active = False
            return None
        
        if not self.can_bind(substrate, ratio):
            return None
        
        # Catalyze with potency adjustment
        result = self.catalyze(substrate, ratio)
        
        # Update activity tracking
        self.last_activity = time.time()
        self.activity_count += 1
        
        return result


class Digester(Enzyme):
    """
    DIGESTER enzyme - breaks data into constituent threads.
    
    Primary activation: Ψ-dimension (internal consistency)
    Function: "this is distinct from this"
    Biological equivalent: proteases, nucleases
    Half-life: SHORT - immediate processing, fast decay
    """
    
    def __init__(self, **kwargs):
        kwargs['enzyme_class'] = EnzymeClass.DIGESTER
        kwargs.setdefault('half_life_seconds', 30.0)  # Short half-life
        kwargs.setdefault('activation_threshold', 0.4)
        super().__init__(**kwargs)
    
    def can_bind(self, substrate: Any, ratio: DimensionalRatio) -> bool:
        """Digesters activate on sufficient Ψ-dimension"""
        return ratio.psi >= self.activation_threshold
    
    def catalyze(self, substrate: Any, ratio: DimensionalRatio) -> List[Thread]:
        """Digest substrate into threads"""
        threads = []
        
        if isinstance(substrate, str):
            # Text digestion - break into semantic units
            units = []
            for delimiter in ['.', '!', '?']:
                substrate = substrate.replace(delimiter, delimiter + '|')
            raw_units = substrate.split('|')
            units = [u.strip() for u in raw_units if u.strip()]
            
            for unit in units:
                threads.append(Thread(
                    content=unit,
                    source_ratio=ratio,
                    thread_type='semantic_unit'
                ))
        
        elif isinstance(substrate, dict):
            # Structured data digestion
            for key, value in substrate.items():
                threads.append(Thread(
                    content={key: value},
                    source_ratio=ratio,
                    thread_type='key_value'
                ))
        
        elif isinstance(substrate, (list, tuple)):
            # Sequence digestion
            for item in substrate:
                threads.append(Thread(
                    content=item,
                    source_ratio=ratio,
                    thread_type='sequence_element'
                ))
        
        else:
            # Atomic substrate
            threads.append(Thread(
                content=substrate,
                source_ratio=ratio,
                thread_type='atomic'
            ))
        
        return threads


class Connector(Enzyme):
    """
    CONNECTOR enzyme - binds threads to each other.
    
    Primary activation: f-dimension (social belonging)
    Function: "this relates to this"
    Biological equivalent: ligases, synthetases
    Half-life: MEDIUM - relationship building takes time
    """
    
    def __init__(self, **kwargs):
        kwargs['enzyme_class'] = EnzymeClass.CONNECTOR
        kwargs.setdefault('half_life_seconds', 90.0)  # Medium half-life
        kwargs.setdefault('activation_threshold', 0.4)
        super().__init__(**kwargs)
    
    def can_bind(self, substrate: Any, ratio: DimensionalRatio) -> bool:
        """Connectors activate on sufficient f-dimension"""
        return ratio.f >= self.activation_threshold
    
    def catalyze(
        self, 
        substrate: List[Thread], 
        ratio: DimensionalRatio
    ) -> List[Tuple[Thread, Thread, float]]:
        """
        Connect threads based on charge signature similarity.
        Returns list of (thread1, thread2, connection_strength) tuples.
        """
        if not isinstance(substrate, list) or len(substrate) < 2:
            return []
        
        connections = []
        
        for i, thread1 in enumerate(substrate):
            for thread2 in substrate[i+1:]:
                # Calculate connection strength from charge signature similarity
                sig1 = thread1.charge_signature
                sig2 = thread2.charge_signature
                
                # Cosine similarity
                dot_product = sum(a * b for a, b in zip(sig1, sig2))
                norm1 = math.sqrt(sum(a ** 2 for a in sig1))
                norm2 = math.sqrt(sum(b ** 2 for b in sig2))
                
                if norm1 > 0 and norm2 > 0:
                    similarity = (dot_product / (norm1 * norm2) + 1) / 2  # Normalize to 0-1
                else:
                    similarity = 0.5
                
                # Only connect if above threshold
                if similarity >= self.specificity * 0.5:
                    connections.append((thread1, thread2, similarity))
        
        return connections


class Modifier(Enzyme):
    """
    MODIFIER enzyme - adds context, weight, temporal markers.
    
    Primary activation: ρ, τ dimensions (wisdom, temporal depth)
    Function: "this means this in context"
    Biological equivalent: transferases, kinases
    Half-life: LONG - context accumulates over time
    """
    
    def __init__(self, **kwargs):
        kwargs['enzyme_class'] = EnzymeClass.MODIFIER
        kwargs.setdefault('half_life_seconds', 180.0)  # Long half-life
        kwargs.setdefault('activation_threshold', 0.3)
        super().__init__(**kwargs)
    
    def can_bind(self, substrate: Any, ratio: DimensionalRatio) -> bool:
        """Modifiers activate on sufficient ρ or τ dimensions"""
        return ratio.rho >= self.activation_threshold or ratio.tau >= self.activation_threshold
    
    def catalyze(
        self, 
        substrate: Thread, 
        ratio: DimensionalRatio,
        context: Optional[Dict[str, Any]] = None
    ) -> Thread:
        """Add contextual modifications to thread"""
        if not isinstance(substrate, Thread):
            return substrate
        
        # Create modified copy
        modified = Thread(
            content=substrate.content,
            source_ratio=ratio,  # Update with current ratio
            thread_type=substrate.thread_type,
            confidence=substrate.confidence
        )
        
        # Add temporal weighting based on τ
        if ratio.tau > 0.6:
            modified.confidence *= 1.2  # High temporal depth increases confidence
            modified.thread_type = f"mature_{modified.thread_type}"
        
        # Add wisdom weighting based on ρ
        if ratio.rho > 0.7:
            modified.confidence *= 1.3  # High wisdom increases confidence
            modified.thread_type = f"validated_{modified.thread_type}"
        
        # Cap confidence at 1.0
        modified.confidence = min(1.0, modified.confidence)
        
        return modified


class Architect(Enzyme):
    """
    ARCHITECT enzyme - assembles inferences into tertiary structure.
    
    Primary activation: q-dimension (moral/emotional activation)
    Function: "this implies this actionable insight"
    Biological equivalent: ribosomes, chaperones
    Half-life: VARIABLE - depends on inference utility
    """
    
    def __init__(self, **kwargs):
        kwargs['enzyme_class'] = EnzymeClass.ARCHITECT
        kwargs.setdefault('half_life_seconds', 120.0)
        kwargs.setdefault('activation_threshold', 0.4)
        super().__init__(**kwargs)
    
    def can_bind(self, substrate: Any, ratio: DimensionalRatio) -> bool:
        """Architects activate on sufficient q-dimension"""
        return ratio.q >= self.activation_threshold
    
    def catalyze(
        self, 
        substrate: List[Thread], 
        ratio: DimensionalRatio
    ) -> Inference:
        """Assemble threads into functional inference"""
        if not isinstance(substrate, list):
            substrate = [substrate]
        
        # Start with primary structure
        inference = Inference(
            threads=list(substrate),
            structure_type='primary',
            coherence_markers=ratio
        )
        
        # Fold based on q-activation level
        if ratio.q >= 0.5:
            inference.fold()  # -> secondary
        if ratio.q >= 0.7:
            inference.fold()  # -> tertiary (functional)
        if ratio.q >= 0.9:
            inference.fold()  # -> quaternary (complex)
        
        # Generate insight based on thread content
        inference.insight = self._synthesize_insight(substrate, ratio)
        inference.confidence = self._calculate_confidence(substrate, ratio)
        
        return inference
    
    def _synthesize_insight(
        self, 
        threads: List[Thread], 
        ratio: DimensionalRatio
    ) -> str:
        """Synthesize insight from thread contents"""
        # In production, this would use NLP to generate insights
        thread_count = len(threads)
        dominant = ratio.dominant_dimension()
        
        return f"Assembled {thread_count} threads with {dominant}-dominant pattern"
    
    def _calculate_confidence(
        self, 
        threads: List[Thread], 
        ratio: DimensionalRatio
    ) -> float:
        """Calculate confidence in inference"""
        if not threads:
            return 0.0
        
        # Average thread confidence
        avg_confidence = sum(t.confidence for t in threads) / len(threads)
        
        # Adjust by coherence indicators
        coherence_boost = (ratio.psi + ratio.rho) / 2
        
        # Reduce by ambiguity
        ambiguity_penalty = ratio.lambda_ * 0.3
        
        return min(1.0, avg_confidence * coherence_boost * (1 - ambiguity_penalty))


# Cultural lens definitions (epigenetic modifiers for consulting contexts)
CONSULTING_LENSES = {
    'strategic_advisory': {
        'psi': 1.2,   # High consistency expected
        'rho': 1.3,   # Deep wisdom valued
        'q': 0.8,     # Measured activation
        'f': 1.0,     # Balanced social
        'tau': 1.2,   # Long-term view
        'lambda_': 0.7  # Clarity preferred
    },
    'crisis_navigation': {
        'psi': 1.1,
        'rho': 1.0,
        'q': 1.4,     # High activation expected
        'f': 1.1,
        'tau': 0.6,   # Immediate focus
        'lambda_': 0.8
    },
    'growth_catalyst': {
        'psi': 0.9,   # Some chaos acceptable
        'rho': 0.8,
        'q': 1.3,     # High energy
        'f': 1.1,
        'tau': 0.7,
        'lambda_': 1.2  # Ambiguity tolerated
    },
    'relationship_cultivation': {
        'psi': 1.0,
        'rho': 1.1,
        'q': 0.9,
        'f': 1.4,     # Strong social focus
        'tau': 1.3,   # Relationship history valued
        'lambda_': 1.0
    }
}


def demonstrate_enzyme_lifecycle():
    """Demonstrate enzyme creation, activity, and decay"""
    
    print("=" * 60)
    print("DATA ENZYMATICS - Enzyme Lifecycle Demo")
    print("=" * 60)
    
    # Create a digester enzyme
    digester = Digester(activation_threshold=0.4)
    print(f"\n1. Created DIGESTER enzyme")
    print(f"   Half-life: {digester.half_life}s")
    print(f"   Remaining life: {digester.remaining_life:.2%}")
    
    # Create dimensional ratio
    ratio = DimensionalRatio(psi=0.8, rho=0.4, q=0.3, f=0.5)
    print(f"\n2. Input ratio: Ψ={ratio.psi}, ρ={ratio.rho}, q={ratio.q}, f={ratio.f}")
    
    # Process some data
    data = "The market is shifting rapidly. We need to adapt our strategy. This is urgent."
    threads = digester.process(data, ratio)
    
    print(f"\n3. Digested into {len(threads)} threads:")
    for i, thread in enumerate(threads):
        print(f"   Thread {i}: '{thread.content}'")
    
    # Apply consulting lens
    crisis_lens = CONSULTING_LENSES['crisis_navigation']
    modified_ratio = ratio.apply_lens(crisis_lens)
    print(f"\n4. Applied CRISIS_NAVIGATION lens")
    print(f"   Modified ratio: Ψ={modified_ratio.psi:.2f}, q={modified_ratio.q:.2f}")
    
    # Create connector
    connector = Connector()
    connections = connector.process(threads, modified_ratio)
    print(f"\n5. Found {len(connections)} thread connections")
    
    # Create architect
    architect = Architect()
    inference = architect.process(threads, modified_ratio)
    print(f"\n6. Assembled INFERENCE")
    print(f"   Structure: {inference.structure_type}")
    print(f"   Functional: {inference.functional}")
    print(f"   Insight: {inference.insight}")
    print(f"   Confidence: {inference.confidence:.2%}")
    
    # Simulate reinforcement
    print(f"\n7. Simulating reinforcement (insight proved useful)")
    digester.reinforce(strength=1.0)
    print(f"   New half-life: {digester.half_life:.1f}s")
    print(f"   Reinforcement count: {digester.reinforcement_count}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_enzyme_lifecycle()
