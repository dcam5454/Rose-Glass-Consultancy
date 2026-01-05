"""
Data Enzymatics - Metabolism Engine

The core processing pipeline that:
1. Receives data as substrate
2. Activates enzymes based on Rose Glass perception
3. Processes through digestion → connection → modification → architecture
4. Produces functional inferences
5. Manages enzyme lifecycle (activation, reinforcement, decay, apoptosis)

This is the METABOLISM - not retrieval, not accumulation, but living process.

Philosophy: Each engagement begins fresh (tabula rasa). Memory can be loaded
as substrate, not architecture. It competes with new input and survives only
if useful now.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Callable
from enum import Enum
import time
from collections import deque

from .enzyme_classes import (
    Enzyme, EnzymeClass,
    Digester, Connector, Modifier, Architect,
    DimensionalRatio, Thread, Inference,
    CONSULTING_LENSES
)


class MetabolicState(Enum):
    """States of the metabolic system"""
    RESTING = "resting"           # Tabula rasa, awaiting substrate
    ACTIVATING = "activating"     # Enzyme synthesis in progress
    PROCESSING = "processing"     # Active metabolism
    SECRETING = "secreting"       # Producing output
    DECAYING = "decaying"         # Post-process cleanup


@dataclass
class EnvironmentalSignal:
    """
    Signal from organic mind that modulates metabolism.
    The feedback loop that enables error correction.
    """
    signal_type: str  # 'praise', 'discernment', 'engagement', 'withdrawal'
    strength: float   # 0.0 to 1.0
    target: Optional[str] = None  # specific enzyme class or None for all
    timestamp: float = field(default_factory=time.time)


@dataclass 
class HormoneSecretion:
    """
    Output from metabolism - insight signals with charge patterns.
    Shape (charge pattern) determines how insights are received.
    """
    hormone_type: str  # 'insight', 'warning', 'opportunity', 'concern'
    charge_pattern: List[float]
    intensity: float = 0.5
    message: str = ""
    source_inference: Optional[Inference] = None


@dataclass
class MetabolicCycle:
    """Record of a single metabolic cycle"""
    substrate: Any
    input_ratio: DimensionalRatio
    lens_applied: Optional[str]
    threads_produced: int
    connections_found: int
    inferences_produced: int
    enzymes_activated: Dict[str, int]
    hormones_secreted: List[HormoneSecretion]
    duration_ms: float
    timestamp: float = field(default_factory=time.time)


class Metabolism:
    """
    The living metabolic system for consulting applications.
    
    Key principles:
    - Tabula rasa: Each engagement begins fresh
    - Enzyme lifecycle: Activation, processing, decay
    - Environmental feedback: Reinforcement from organic mind
    - Natural stop-loss: Substrate exhaustion, product inhibition
    """
    
    def __init__(
        self,
        default_lens: str = "strategic_advisory",
        max_enzymes_per_class: int = 5,
        enable_decay: bool = True
    ):
        self.state = MetabolicState.RESTING
        self.default_lens = default_lens
        self.max_enzymes_per_class = max_enzymes_per_class
        self.enable_decay = enable_decay
        
        # Enzyme pools
        self.digesters: List[Digester] = []
        self.connectors: List[Connector] = []
        self.modifiers: List[Modifier] = []
        self.architects: List[Architect] = []
        
        # Processing state
        self.active_threads: List[Thread] = []
        self.active_inferences: List[Inference] = []
        self.hormone_buffer: List[HormoneSecretion] = []
        
        # History (limited)
        self.cycle_history: deque = deque(maxlen=100)
        
        # Environmental feedback accumulator
        self.feedback_buffer: List[EnvironmentalSignal] = []
    
    def reset(self):
        """
        Return to tabula rasa state.
        Called at the start of each new engagement.
        """
        self.state = MetabolicState.RESTING
        self.digesters.clear()
        self.connectors.clear()
        self.modifiers.clear()
        self.architects.clear()
        self.active_threads.clear()
        self.active_inferences.clear()
        self.hormone_buffer.clear()
        self.feedback_buffer.clear()
    
    def _synthesize_enzyme(
        self, 
        enzyme_class: EnzymeClass, 
        ratio: DimensionalRatio
    ) -> Optional[Enzyme]:
        """
        Synthesize a new enzyme based on dimensional ratio.
        Like RNA→protein translation.
        """
        # Determine activation threshold based on ratio
        if enzyme_class == EnzymeClass.DIGESTER:
            if ratio.psi < 0.3:
                return None  # Insufficient activation
            enzyme = Digester(
                activation_threshold=0.3 + ratio.psi * 0.2,
                half_life_seconds=20 + ratio.psi * 30
            )
            if len(self.digesters) < self.max_enzymes_per_class:
                self.digesters.append(enzyme)
            return enzyme
        
        elif enzyme_class == EnzymeClass.CONNECTOR:
            if ratio.f < 0.3:
                return None
            enzyme = Connector(
                activation_threshold=0.3 + ratio.f * 0.2,
                half_life_seconds=60 + ratio.f * 60
            )
            if len(self.connectors) < self.max_enzymes_per_class:
                self.connectors.append(enzyme)
            return enzyme
        
        elif enzyme_class == EnzymeClass.MODIFIER:
            if ratio.rho < 0.3 and ratio.tau < 0.3:
                return None
            enzyme = Modifier(
                activation_threshold=0.25,
                half_life_seconds=120 + (ratio.rho + ratio.tau) * 60
            )
            if len(self.modifiers) < self.max_enzymes_per_class:
                self.modifiers.append(enzyme)
            return enzyme
        
        elif enzyme_class == EnzymeClass.ARCHITECT:
            if ratio.q < 0.3:
                return None
            enzyme = Architect(
                activation_threshold=0.3 + ratio.q * 0.2,
                half_life_seconds=60 + ratio.q * 90
            )
            if len(self.architects) < self.max_enzymes_per_class:
                self.architects.append(enzyme)
            return enzyme
        
        return None
    
    def _apply_decay(self):
        """Remove enzymes that have decayed past threshold"""
        if not self.enable_decay:
            return
        
        self.digesters = [e for e in self.digesters if not e.should_decay()]
        self.connectors = [e for e in self.connectors if not e.should_decay()]
        self.modifiers = [e for e in self.modifiers if not e.should_decay()]
        self.architects = [e for e in self.architects if not e.should_decay()]
    
    def _apply_feedback(self):
        """Process environmental feedback signals"""
        for signal in self.feedback_buffer:
            all_enzymes = (
                self.digesters + self.connectors + 
                self.modifiers + self.architects
            )
            
            for enzyme in all_enzymes:
                if signal.target is None or signal.target == enzyme.enzyme_class.value:
                    if signal.signal_type == 'praise':
                        enzyme.reinforce(signal.strength)
                    elif signal.signal_type == 'discernment':
                        enzyme.half_life *= (1 - signal.strength * 0.3)
                    elif signal.signal_type == 'withdrawal':
                        enzyme.active = False
        
        self.feedback_buffer.clear()
    
    def receive_feedback(self, signal: EnvironmentalSignal):
        """Receive feedback from organic mind"""
        self.feedback_buffer.append(signal)
    
    def _digest_phase(
        self, 
        substrate: Any, 
        ratio: DimensionalRatio
    ) -> List[Thread]:
        """Phase 1: Digest substrate into threads"""
        threads = []
        
        # Synthesize digester if needed
        if not self.digesters:
            self._synthesize_enzyme(EnzymeClass.DIGESTER, ratio)
        
        # Process with available digesters
        for digester in self.digesters:
            result = digester.process(substrate, ratio)
            if result:
                threads.extend(result)
        
        return threads
    
    def _connect_phase(
        self, 
        threads: List[Thread], 
        ratio: DimensionalRatio
    ) -> List[Thread]:
        """Phase 2: Connect threads to find relationships"""
        # Synthesize connector if needed
        if not self.connectors and ratio.f >= 0.3:
            self._synthesize_enzyme(EnzymeClass.CONNECTOR, ratio)
        
        connections = []
        for connector in self.connectors:
            result = connector.process(threads, ratio)
            if result:
                connections.extend(result)
        
        # Threads gain connection metadata
        for thread in threads:
            thread_connections = [c for c in connections if c[0] == thread or c[1] == thread]
            if thread_connections:
                # Boost confidence for well-connected threads
                thread.confidence *= (1 + len(thread_connections) * 0.1)
        
        return threads
    
    def _modify_phase(
        self, 
        threads: List[Thread], 
        ratio: DimensionalRatio
    ) -> List[Thread]:
        """Phase 3: Add contextual modifications"""
        # Synthesize modifier if needed
        if not self.modifiers and (ratio.rho >= 0.3 or ratio.tau >= 0.3):
            self._synthesize_enzyme(EnzymeClass.MODIFIER, ratio)
        
        modified_threads = []
        for thread in threads:
            modified = thread
            for modifier in self.modifiers:
                result = modifier.process(modified, ratio)
                if result:
                    modified = result
            modified_threads.append(modified)
        
        return modified_threads
    
    def _architect_phase(
        self, 
        threads: List[Thread], 
        ratio: DimensionalRatio
    ) -> List[Inference]:
        """Phase 4: Assemble threads into functional inferences"""
        inferences = []
        
        # Synthesize architect if needed
        if not self.architects and ratio.q >= 0.3:
            self._synthesize_enzyme(EnzymeClass.ARCHITECT, ratio)
        
        # Group threads by type for structured assembly
        thread_groups = {}
        for thread in threads:
            key = thread.thread_type
            if key not in thread_groups:
                thread_groups[key] = []
            thread_groups[key].append(thread)
        
        # Each architect processes available threads
        for architect in self.architects:
            # Full assembly from all threads
            inference = architect.process(threads, ratio)
            if inference and inference.functional:
                inferences.append(inference)
            
            # Also create focused inferences from thread groups
            for group_threads in thread_groups.values():
                if len(group_threads) >= 2:
                    focused = architect.catalyze(group_threads, ratio)
                    if focused and focused.functional:
                        inferences.append(focused)
        
        return inferences
    
    def _secrete_phase(
        self, 
        inferences: List[Inference], 
        ratio: DimensionalRatio
    ) -> List[HormoneSecretion]:
        """Phase 5: Convert inferences to hormone secretions (outputs)"""
        hormones = []
        
        for inference in inferences:
            if not inference.functional:
                continue
            
            # Determine hormone type from inference characteristics
            if ratio.q > 0.7:
                hormone_type = 'warning' if inference.confidence > 0.7 else 'concern'
            elif ratio.rho > 0.7:
                hormone_type = 'insight'
            else:
                hormone_type = 'opportunity'
            
            hormone = HormoneSecretion(
                hormone_type=hormone_type,
                charge_pattern=inference.coherence_markers.to_charge_signature(),
                intensity=inference.confidence,
                message=inference.insight,
                source_inference=inference
            )
            hormones.append(hormone)
        
        return hormones
    
    def metabolize(
        self, 
        substrate: Any,
        ratio: Optional[DimensionalRatio] = None,
        lens: Optional[str] = None
    ) -> List[HormoneSecretion]:
        """
        Main metabolic cycle.
        
        Args:
            substrate: Data to metabolize (text, dict, etc.)
            ratio: Dimensional ratio (extracted if not provided)
            lens: Cultural/consulting lens to apply
        
        Returns:
            List of hormone secretions (insights, warnings, etc.)
        """
        start_time = time.time()
        
        # Initialize ratio if not provided
        if ratio is None:
            ratio = DimensionalRatio()  # Default balanced
        
        # Apply lens if specified
        if lens and lens in CONSULTING_LENSES:
            ratio = ratio.apply_lens(CONSULTING_LENSES[lens])
        elif self.default_lens in CONSULTING_LENSES:
            ratio = ratio.apply_lens(CONSULTING_LENSES[self.default_lens])
        
        # State transition
        self.state = MetabolicState.ACTIVATING
        
        # Apply any pending feedback
        self._apply_feedback()
        
        # Apply decay to existing enzymes
        self._apply_decay()
        
        # Phase 1: Digestion
        self.state = MetabolicState.PROCESSING
        threads = self._digest_phase(substrate, ratio)
        
        # Phase 2: Connection
        threads = self._connect_phase(threads, ratio)
        
        # Phase 3: Modification
        threads = self._modify_phase(threads, ratio)
        
        # Store active threads
        self.active_threads.extend(threads)
        
        # Phase 4: Architecture
        inferences = self._architect_phase(threads, ratio)
        self.active_inferences.extend(inferences)
        
        # Phase 5: Secretion
        self.state = MetabolicState.SECRETING
        hormones = self._secrete_phase(inferences, ratio)
        self.hormone_buffer.extend(hormones)
        
        # Record cycle
        duration_ms = (time.time() - start_time) * 1000
        cycle = MetabolicCycle(
            substrate=str(substrate)[:100],  # Truncate for storage
            input_ratio=ratio,
            lens_applied=lens,
            threads_produced=len(threads),
            connections_found=0,  # Would track in production
            inferences_produced=len(inferences),
            enzymes_activated={
                'digesters': len(self.digesters),
                'connectors': len(self.connectors),
                'modifiers': len(self.modifiers),
                'architects': len(self.architects)
            },
            hormones_secreted=hormones,
            duration_ms=duration_ms
        )
        self.cycle_history.append(cycle)
        
        # State transition
        self.state = MetabolicState.DECAYING if self.enable_decay else MetabolicState.RESTING
        
        return hormones
    
    def get_status(self) -> Dict[str, Any]:
        """Get current metabolic status"""
        return {
            'state': self.state.value,
            'enzymes': {
                'digesters': len(self.digesters),
                'connectors': len(self.connectors),
                'modifiers': len(self.modifiers),
                'architects': len(self.architects)
            },
            'active_threads': len(self.active_threads),
            'active_inferences': len(self.active_inferences),
            'hormone_buffer': len(self.hormone_buffer),
            'cycles_completed': len(self.cycle_history)
        }


def demonstrate_metabolism():
    """Demonstrate the metabolic processing system"""
    
    print("=" * 70)
    print("DATA ENZYMATICS - Metabolism Engine Demo")
    print("=" * 70)
    
    # Create metabolism
    metabolism = Metabolism(default_lens="strategic_advisory")
    
    # Sample consulting input
    client_message = """
    We need to move quickly on this acquisition. The board is aligned 
    but our investors are getting nervous about the timeline. I've seen 
    similar situations before where delay killed the deal. Can we meet 
    tomorrow to discuss strategy?
    """
    
    # Create dimensional ratio (normally extracted by ML)
    ratio = DimensionalRatio(
        psi=0.7,   # Fairly coherent message
        rho=0.6,   # References experience
        q=0.75,    # Urgency present
        f=0.6,     # "We" language
        tau=0.5,   # Medium relationship depth
        lambda_=0.4  # Some ambiguity
    )
    
    print(f"\n📥 INPUT:")
    print(f"   {client_message[:100]}...")
    print(f"\n📊 DIMENSIONAL RATIO:")
    print(f"   Ψ={ratio.psi} ρ={ratio.rho} q={ratio.q} f={ratio.f} τ={ratio.tau} λ={ratio.lambda_}")
    
    # Metabolize
    print(f"\n⚙️  METABOLIZING...")
    hormones = metabolism.metabolize(client_message, ratio, lens="crisis_navigation")
    
    # Show results
    status = metabolism.get_status()
    print(f"\n📈 METABOLISM STATUS:")
    print(f"   State: {status['state']}")
    print(f"   Enzymes: {status['enzymes']}")
    print(f"   Threads produced: {status['active_threads']}")
    print(f"   Inferences: {status['active_inferences']}")
    
    print(f"\n💊 HORMONE SECRETIONS:")
    for i, hormone in enumerate(hormones):
        print(f"   [{i+1}] Type: {hormone.hormone_type}")
        print(f"       Intensity: {hormone.intensity:.2%}")
        print(f"       Message: {hormone.message}")
        print()
    
    # Simulate positive feedback
    print("📣 RECEIVING POSITIVE FEEDBACK...")
    metabolism.receive_feedback(EnvironmentalSignal(
        signal_type='praise',
        strength=0.8
    ))
    
    # Process another message
    follow_up = "Good insight. Let's focus on the investor concerns specifically."
    
    ratio2 = DimensionalRatio(psi=0.8, rho=0.5, q=0.5, f=0.7, tau=0.6, lambda_=0.3)
    hormones2 = metabolism.metabolize(follow_up, ratio2)
    
    print(f"\n📥 FOLLOW-UP INPUT: {follow_up}")
    print(f"\n💊 NEW SECRETIONS:")
    for hormone in hormones2:
        print(f"   Type: {hormone.hormone_type}, Intensity: {hormone.intensity:.2%}")
    
    # Final status
    final_status = metabolism.get_status()
    print(f"\n📊 FINAL STATUS:")
    print(f"   Cycles completed: {final_status['cycles_completed']}")
    print(f"   Active enzymes: {sum(final_status['enzymes'].values())}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_metabolism()
