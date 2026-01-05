"""
Rose Glass Consultancy - Core Translation Engine

The central engine that integrates Rose Glass perception, multi-lens viewing,
and Data Enzymatics metabolism for business consulting applications.

Philosophy: Coherence is constructed, not discovered.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
from datetime import datetime
import numpy as np


class ConsultingContext(Enum):
    """Business context calibrations for consulting engagements"""
    STRATEGIC_ADVISORY = "strategic_advisory"
    OPERATIONAL_DIAGNOSTIC = "operational_diagnostic"
    GROWTH_CATALYST = "growth_catalyst"
    CRISIS_NAVIGATION = "crisis_navigation"
    RELATIONSHIP_CULTIVATION = "relationship_cultivation"
    STAKEHOLDER_TRANSLATION = "stakeholder_translation"
    BOARD_PRESENTATION = "board_presentation"
    INVESTOR_RELATIONS = "investor_relations"
    M_AND_A = "mergers_and_acquisitions"
    TALENT_ADVISORY = "talent_advisory"


class PersonalityType(Enum):
    """Client personality calibrations"""
    ANALYTICAL_DRIVER = "analytical_driver"
    EXPRESSIVE_VISIONARY = "expressive_visionary"
    AMIABLE_CONNECTOR = "amiable_connector"
    PRAGMATIC_EXECUTOR = "pragmatic_executor"
    PHILOSOPHICAL_SAGE = "philosophical_sage"
    ENTREPRENEURIAL_MAVERICK = "entrepreneurial_maverick"
    INSTITUTIONAL_STEWARD = "institutional_steward"
    CREATIVE_DISRUPTOR = "creative_disruptor"


@dataclass
class DimensionalRatio:
    """
    The six dimensions of coherence perception.
    These are patterns, not measurements.
    """
    psi: float = 0.5      # Ψ - Internal consistency harmonic
    rho: float = 0.5      # ρ - Accumulated wisdom depth
    q: float = 0.5        # q - Moral/emotional activation energy
    f: float = 0.5        # f - Social belonging architecture
    tau: float = 0.5      # τ - Temporal depth (relationship compression)
    lambda_: float = 0.5  # λ - Lens interference (ambiguity)
    
    def to_vector(self) -> np.ndarray:
        """Convert to numpy vector for calculations"""
        return np.array([self.psi, self.rho, self.q, self.f, self.tau, self.lambda_])
    
    def to_charge_signature(self) -> List[float]:
        """Convert to ion charge pattern for enzyme binding"""
        return [
            self.psi - 0.5,
            self.rho - 0.5,
            self.q - 0.5,
            self.f - 0.5,
            self.tau - 0.5,
            self.lambda_ - 0.5
        ]
    
    def apply_lens(self, lens_modifiers: Dict[str, float]) -> 'DimensionalRatio':
        """Apply cultural/contextual lens modification"""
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


@dataclass
class PatternVisibility:
    """What the lens reveals about communication patterns"""
    dimensions: DimensionalRatio
    breathing_pattern: str  # Communication rhythm
    coherence_score: float
    q_optimized: float  # Biologically optimized moral activation
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'psi': round(self.dimensions.psi, 3),
            'rho': round(self.dimensions.rho, 3),
            'q': round(self.dimensions.q, 3),
            'q_optimized': round(self.q_optimized, 3),
            'f': round(self.dimensions.f, 3),
            'tau': round(self.dimensions.tau, 3),
            'lambda': round(self.dimensions.lambda_, 3),
            'breathing_pattern': self.breathing_pattern,
            'coherence': round(self.coherence_score, 3)
        }


@dataclass
class AlternativeReading:
    """One valid interpretation among multiple possibilities"""
    interpretation: str
    confidence: float  # How strongly this reading fits
    lens_used: str
    supporting_patterns: List[str]


@dataclass
class InterventionSignal:
    """Signal that may require consultant attention"""
    signal_type: str  # 'escalation', 'fragmentation', 'trust_shift', 'urgency'
    dimension: str  # Which dimension triggered
    severity: float  # 0.0 to 1.0
    recommendation: str


@dataclass
class ConsultingTranslation:
    """
    Complete translation result through a consulting lens.
    Acknowledges multiplicity and uncertainty.
    """
    visibility: PatternVisibility
    alternative_readings: List[AlternativeReading]
    intervention_signals: List[InterventionSignal]
    relationship_notes: str
    context_used: ConsultingContext
    personality_detected: Optional[PersonalityType]
    confidence: float
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'visibility': self.visibility.to_dict(),
            'alternative_readings': [
                {
                    'interpretation': r.interpretation,
                    'confidence': r.confidence,
                    'lens': r.lens_used
                } for r in self.alternative_readings
            ],
            'intervention_signals': [
                {
                    'type': s.signal_type,
                    'dimension': s.dimension,
                    'severity': s.severity,
                    'recommendation': s.recommendation
                } for s in self.intervention_signals
            ],
            'relationship_notes': self.relationship_notes,
            'context': self.context_used.value,
            'personality': self.personality_detected.value if self.personality_detected else None,
            'confidence': self.confidence,
            'timestamp': self.timestamp.isoformat()
        }


# Consulting Context Calibrations
CONTEXT_CALIBRATIONS = {
    ConsultingContext.STRATEGIC_ADVISORY: {
        'name': 'Strategic Advisory',
        'km': 0.22,
        'ki': 0.85,
        'coupling_strength': 0.18,
        'formality_weight': 0.7,
        'urgency_baseline': 0.3,
        'relationship_depth': 0.7
    },
    ConsultingContext.OPERATIONAL_DIAGNOSTIC: {
        'name': 'Operational Diagnostic',
        'km': 0.20,
        'ki': 0.80,
        'coupling_strength': 0.15,
        'formality_weight': 0.5,
        'urgency_baseline': 0.4,
        'relationship_depth': 0.4
    },
    ConsultingContext.GROWTH_CATALYST: {
        'name': 'Growth Catalyst',
        'km': 0.18,
        'ki': 0.75,
        'coupling_strength': 0.22,
        'formality_weight': 0.4,
        'urgency_baseline': 0.5,
        'relationship_depth': 0.5
    },
    ConsultingContext.CRISIS_NAVIGATION: {
        'name': 'Crisis Navigation',
        'km': 0.15,
        'ki': 0.60,  # Lower inhibition - crises break normal patterns
        'coupling_strength': 0.25,
        'formality_weight': 0.3,
        'urgency_baseline': 0.8,
        'relationship_depth': 0.3
    },
    ConsultingContext.RELATIONSHIP_CULTIVATION: {
        'name': 'Relationship Cultivation',
        'km': 0.25,
        'ki': 0.90,
        'coupling_strength': 0.20,
        'formality_weight': 0.5,
        'urgency_baseline': 0.2,
        'relationship_depth': 0.8
    },
    ConsultingContext.STAKEHOLDER_TRANSLATION: {
        'name': 'Stakeholder Translation',
        'km': 0.20,
        'ki': 0.82,
        'coupling_strength': 0.18,
        'formality_weight': 0.6,
        'urgency_baseline': 0.4,
        'relationship_depth': 0.6
    },
    ConsultingContext.BOARD_PRESENTATION: {
        'name': 'Board Presentation',
        'km': 0.25,
        'ki': 0.90,
        'coupling_strength': 0.15,
        'formality_weight': 0.9,
        'urgency_baseline': 0.3,
        'relationship_depth': 0.5
    },
    ConsultingContext.INVESTOR_RELATIONS: {
        'name': 'Investor Relations',
        'km': 0.20,
        'ki': 0.85,
        'coupling_strength': 0.20,
        'formality_weight': 0.7,
        'urgency_baseline': 0.4,
        'relationship_depth': 0.5
    },
    ConsultingContext.M_AND_A: {
        'name': 'Mergers & Acquisitions',
        'km': 0.18,
        'ki': 0.78,
        'coupling_strength': 0.22,
        'formality_weight': 0.8,
        'urgency_baseline': 0.5,
        'relationship_depth': 0.4
    },
    ConsultingContext.TALENT_ADVISORY: {
        'name': 'Talent Advisory',
        'km': 0.22,
        'ki': 0.82,
        'coupling_strength': 0.20,
        'formality_weight': 0.5,
        'urgency_baseline': 0.4,
        'relationship_depth': 0.7
    }
}


# Personality Type Lens Modifiers
PERSONALITY_LENSES = {
    PersonalityType.ANALYTICAL_DRIVER: {
        'psi': 1.3,   # High consistency expectation
        'rho': 1.1,   # Values expertise
        'q': 0.7,     # Measured emotional expression
        'f': 0.8,     # Individual focus
        'tau': 1.0,
        'lambda_': 0.7  # Prefers clarity
    },
    PersonalityType.EXPRESSIVE_VISIONARY: {
        'psi': 0.8,   # Accepts fragmentation
        'rho': 0.9,   # Less concerned with precedent
        'q': 1.4,     # High emotional expression
        'f': 1.2,     # Collective vision
        'tau': 0.8,   # Future-focused
        'lambda_': 1.2  # Comfortable with ambiguity
    },
    PersonalityType.AMIABLE_CONNECTOR: {
        'psi': 0.9,
        'rho': 1.0,
        'q': 1.0,
        'f': 1.5,     # Strong relationship focus
        'tau': 1.3,   # Values history
        'lambda_': 1.1
    },
    PersonalityType.PRAGMATIC_EXECUTOR: {
        'psi': 1.1,
        'rho': 0.9,
        'q': 1.1,     # Action-oriented energy
        'f': 0.9,
        'tau': 0.7,   # Present-focused
        'lambda_': 0.6  # Wants clear answers
    },
    PersonalityType.PHILOSOPHICAL_SAGE: {
        'psi': 1.2,
        'rho': 1.5,   # Deep wisdom orientation
        'q': 0.8,     # Measured activation
        'f': 1.0,
        'tau': 1.5,   # Long temporal view
        'lambda_': 1.3  # Embraces complexity
    },
    PersonalityType.ENTREPRENEURIAL_MAVERICK: {
        'psi': 0.9,   # Accepts some chaos
        'rho': 0.8,   # Questions precedent
        'q': 1.3,     # High drive
        'f': 0.6,     # Independent
        'tau': 0.6,   # Creates new paths
        'lambda_': 1.4  # Thrives in ambiguity
    },
    PersonalityType.INSTITUTIONAL_STEWARD: {
        'psi': 1.4,   # Strong consistency
        'rho': 1.3,   # Institutional memory
        'q': 0.7,     # Measured
        'f': 1.2,     # Organizational focus
        'tau': 1.4,   # Long institutional view
        'lambda_': 0.6  # Prefers clarity
    },
    PersonalityType.CREATIVE_DISRUPTOR: {
        'psi': 0.7,   # Breaks patterns
        'rho': 0.7,   # Questions tradition
        'q': 1.4,     # High energy
        'f': 0.8,     # Individual vision
        'tau': 0.5,   # Future-creating
        'lambda_': 1.5  # Maximum ambiguity tolerance
    }
}


class RoseGlassConsultancy:
    """
    Main translation engine for consulting applications.
    
    Integrates:
    - Rose Glass perception (dimensional analysis)
    - Rose Looking Glass (multi-lens viewing)
    - Data Enzymatics (metabolic processing)
    """
    
    def __init__(self, default_context: ConsultingContext = ConsultingContext.STRATEGIC_ADVISORY):
        self.default_context = default_context
        self.active_calibration = CONTEXT_CALIBRATIONS[default_context]
        
        # Biological optimization parameters
        self.km = self.active_calibration['km']
        self.ki = self.active_calibration['ki']
        self.coupling_strength = self.active_calibration['coupling_strength']
    
    def set_context(self, context: ConsultingContext):
        """Update the consulting context"""
        self.default_context = context
        self.active_calibration = CONTEXT_CALIBRATIONS[context]
        self.km = self.active_calibration['km']
        self.ki = self.active_calibration['ki']
        self.coupling_strength = self.active_calibration['coupling_strength']
    
    def _calculate_biological_optimization(self, q: float) -> float:
        """
        Apply Michaelis-Menten enzyme kinetics with substrate inhibition.
        Prevents extreme moral activation (extremism).
        """
        return q / (self.km + q + (q ** 2) / self.ki)
    
    def _calculate_coherence(self, dims: DimensionalRatio, q_opt: float) -> float:
        """
        Calculate coherence using the GCT equation.
        
        C = Ψ + (ρ × Ψ) + q_opt + (f × Ψ) + coupling
        """
        base = dims.psi
        wisdom_amplification = dims.rho * dims.psi
        social_amplification = dims.f * dims.psi
        coupling = self.coupling_strength * dims.rho * q_opt
        
        return base + wisdom_amplification + q_opt + social_amplification + coupling
    
    def _detect_breathing_pattern(self, text: str) -> str:
        """Detect the communication rhythm"""
        sentences = text.split('.')
        avg_length = np.mean([len(s.split()) for s in sentences if s.strip()])
        
        # Count punctuation patterns
        exclamations = text.count('!')
        questions = text.count('?')
        ellipses = text.count('...')
        
        total_sentences = len([s for s in sentences if s.strip()])
        
        if avg_length > 25:
            return "sustained_breath"  # Philosophical discourse
        elif avg_length < 8 and exclamations > 0:
            return "rapid_staccato"  # Urgent, action-oriented
        elif questions / max(total_sentences, 1) > 0.3:
            return "exploratory_inquiry"  # Questioning mode
        elif ellipses > 2:
            return "contemplative_pause"  # Thoughtful, incomplete
        elif total_sentences < 3:
            return "compressed_burst"  # High-trust shorthand
        else:
            return "rhythmic_flow"  # Normal business discourse
    
    def _detect_personality(self, dims: DimensionalRatio) -> Optional[PersonalityType]:
        """Attempt to detect personality type from dimensional patterns"""
        # High Ψ + measured q = Analytical
        if dims.psi > 0.7 and dims.q < 0.5:
            return PersonalityType.ANALYTICAL_DRIVER
        
        # High q + high f = Expressive
        if dims.q > 0.7 and dims.f > 0.6:
            return PersonalityType.EXPRESSIVE_VISIONARY
        
        # Very high f = Amiable
        if dims.f > 0.8:
            return PersonalityType.AMIABLE_CONNECTOR
        
        # Balanced with moderate q = Pragmatic
        if 0.4 < dims.psi < 0.7 and 0.4 < dims.q < 0.7:
            return PersonalityType.PRAGMATIC_EXECUTOR
        
        # High ρ + high τ = Philosophical
        if dims.rho > 0.7 and dims.tau > 0.7:
            return PersonalityType.PHILOSOPHICAL_SAGE
        
        # High q + low f = Maverick
        if dims.q > 0.7 and dims.f < 0.4:
            return PersonalityType.ENTREPRENEURIAL_MAVERICK
        
        return None  # Pattern not clear enough
    
    def _generate_alternative_readings(
        self, 
        dims: DimensionalRatio, 
        context: ConsultingContext
    ) -> List[AlternativeReading]:
        """
        Generate multiple valid interpretations.
        This is MANDATORY - single readings violate core philosophy.
        """
        readings = []
        
        # Reading through primary lens
        primary = AlternativeReading(
            interpretation=self._interpret_through_lens(dims, context),
            confidence=0.7,
            lens_used=context.value,
            supporting_patterns=[dims.dominant_dimension()]
        )
        readings.append(primary)
        
        # Reading through contrasting lens
        if context == ConsultingContext.CRISIS_NAVIGATION:
            alt_context = ConsultingContext.STRATEGIC_ADVISORY
        elif context == ConsultingContext.STRATEGIC_ADVISORY:
            alt_context = ConsultingContext.GROWTH_CATALYST
        else:
            alt_context = ConsultingContext.RELATIONSHIP_CULTIVATION
        
        alternative = AlternativeReading(
            interpretation=self._interpret_through_lens(dims, alt_context),
            confidence=0.5,
            lens_used=alt_context.value,
            supporting_patterns=[]
        )
        readings.append(alternative)
        
        # High λ requires additional readings
        if dims.lambda_ > 0.6:
            ambiguity_reading = AlternativeReading(
                interpretation="High ambiguity detected - communication may be intentionally multi-layered or client is navigating complex stakeholder dynamics",
                confidence=dims.lambda_,
                lens_used="ambiguity_aware",
                supporting_patterns=['lambda']
            )
            readings.append(ambiguity_reading)
        
        return readings
    
    def _interpret_through_lens(
        self, 
        dims: DimensionalRatio, 
        context: ConsultingContext
    ) -> str:
        """Generate interpretation for a specific lens"""
        calibration = CONTEXT_CALIBRATIONS[context]
        
        interpretations = []
        
        # Ψ interpretation
        if dims.psi > 0.7:
            interpretations.append("clear strategic alignment")
        elif dims.psi < 0.4:
            interpretations.append("internal tension or evolving position")
        
        # q interpretation relative to baseline
        baseline = calibration['urgency_baseline']
        if dims.q > baseline + 0.3:
            interpretations.append("heightened urgency beyond typical")
        elif dims.q < baseline - 0.2:
            interpretations.append("lower activation than expected—possible disengagement or contentment")
        
        # f interpretation
        if dims.f > 0.7:
            interpretations.append("strong partnership/collective framing")
        elif dims.f < 0.3:
            interpretations.append("individual voice—may not represent organizational position")
        
        # τ interpretation
        if dims.tau > 0.7:
            interpretations.append("deep relationship history enabling compressed communication")
        elif dims.tau < 0.3:
            interpretations.append("early-stage relationship—explicit context needed")
        
        return "; ".join(interpretations) if interpretations else "Pattern within normal range for context"
    
    def _detect_intervention_signals(
        self, 
        dims: DimensionalRatio, 
        q_opt: float
    ) -> List[InterventionSignal]:
        """Detect patterns that may require consultant attention"""
        signals = []
        
        # Emotional escalation
        if dims.q > 0.8:
            signals.append(InterventionSignal(
                signal_type='escalation',
                dimension='q',
                severity=dims.q,
                recommendation="Consider emotional support before strategic analysis. Client activation is high."
            ))
        
        # Coherence fragmentation
        if dims.psi < 0.3:
            signals.append(InterventionSignal(
                signal_type='fragmentation',
                dimension='psi',
                severity=1.0 - dims.psi,
                recommendation="Client communication lacks coherence. May need clarity or be signaling distress."
            ))
        
        # Trust/relationship shift
        if dims.f < 0.3 and dims.tau > 0.5:
            signals.append(InterventionSignal(
                signal_type='trust_shift',
                dimension='f',
                severity=0.7,
                recommendation="Established relationship showing individual (not partnership) framing. Possible champion loss."
            ))
        
        # Biological optimization kicking in strongly
        if dims.q > 0.7 and q_opt < dims.q * 0.5:
            signals.append(InterventionSignal(
                signal_type='saturation',
                dimension='q',
                severity=0.6,
                recommendation="Extreme activation being dampened by biological optimization. Consider de-escalation support."
            ))
        
        return signals
    
    def _generate_relationship_notes(
        self, 
        dims: DimensionalRatio, 
        context: ConsultingContext
    ) -> str:
        """Generate contextual relationship notes"""
        notes = []
        
        calibration = CONTEXT_CALIBRATIONS[context]
        
        # τ interpretation
        if dims.tau > 0.7:
            notes.append("Mature relationship with established patterns")
        elif dims.tau > 0.4:
            notes.append("Developing relationship, patterns emerging")
        else:
            notes.append("Early-stage relationship, explicit context needed")
        
        # Pattern observations
        if dims.q > dims.rho + 0.3:
            notes.append("Current activation exceeds typical relationship depth—may be situational")
        
        if dims.f > 0.7:
            notes.append("Strong collective framing suggests organizational alignment")
        elif dims.f < 0.3:
            notes.append("Individual framing—communication may not represent broader organization")
        
        return ". ".join(notes) + "."
    
    def translate(
        self,
        text: str,
        context: Optional[ConsultingContext] = None,
        personality_hint: Optional[PersonalityType] = None,
        relationship_history: Optional[float] = None
    ) -> ConsultingTranslation:
        """
        Main translation method.
        
        Args:
            text: The client communication to translate
            context: Consulting context (defaults to instance default)
            personality_hint: Optional known personality type
            relationship_history: Optional τ override (0.0-1.0)
        
        Returns:
            ConsultingTranslation with full analysis
        """
        if context:
            self.set_context(context)
        else:
            context = self.default_context
        
        # Extract dimensional patterns (simplified - full ML in production)
        dims = self._extract_dimensions(text)
        
        # Override τ if relationship history provided
        if relationship_history is not None:
            dims.tau = relationship_history
        
        # Apply personality lens if provided
        if personality_hint:
            lens_mods = PERSONALITY_LENSES.get(personality_hint, {})
            dims = dims.apply_lens(lens_mods)
        
        # Calculate biological optimization
        q_opt = self._calculate_biological_optimization(dims.q)
        
        # Calculate coherence
        coherence = self._calculate_coherence(dims, q_opt)
        
        # Detect breathing pattern
        breathing = self._detect_breathing_pattern(text)
        
        # Create pattern visibility
        visibility = PatternVisibility(
            dimensions=dims,
            breathing_pattern=breathing,
            coherence_score=coherence,
            q_optimized=q_opt
        )
        
        # Detect personality if not provided
        detected_personality = personality_hint or self._detect_personality(dims)
        
        # Generate alternative readings (MANDATORY)
        alternative_readings = self._generate_alternative_readings(dims, context)
        
        # Detect intervention signals
        intervention_signals = self._detect_intervention_signals(dims, q_opt)
        
        # Generate relationship notes
        relationship_notes = self._generate_relationship_notes(dims, context)
        
        # Calculate overall confidence
        confidence = 1.0 - dims.lambda_  # Higher ambiguity = lower confidence
        
        return ConsultingTranslation(
            visibility=visibility,
            alternative_readings=alternative_readings,
            intervention_signals=intervention_signals,
            relationship_notes=relationship_notes,
            context_used=context,
            personality_detected=detected_personality,
            confidence=confidence
        )
    
    def _extract_dimensions(self, text: str) -> DimensionalRatio:
        """
        Extract dimensional patterns from text.
        
        In production, this calls the full ML pipeline.
        This is a simplified heuristic version.
        """
        words = text.lower().split()
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        
        # Ψ - Internal consistency (simplified)
        # Check for structural markers
        transition_words = ['however', 'therefore', 'thus', 'consequently', 'furthermore']
        transitions = sum(1 for w in words if w in transition_words)
        psi = min(1.0, 0.4 + (transitions / max(len(sentences), 1)) * 0.3 + 0.3 * (1 - np.std([len(s.split()) for s in sentences]) / 10))
        
        # ρ - Accumulated wisdom
        wisdom_markers = ['research', 'experience', 'historically', 'data', 'evidence', 'analysis']
        wisdom_count = sum(1 for w in words if w in wisdom_markers)
        rho = min(1.0, 0.3 + wisdom_count / max(len(words), 1) * 5)
        
        # q - Moral/emotional activation
        urgency_markers = ['must', 'need', 'critical', 'urgent', 'immediately', 'now', '!']
        urgency_count = sum(1 for w in words if w in urgency_markers) + text.count('!')
        q = min(1.0, 0.2 + urgency_count / max(len(sentences), 1) * 0.4)
        
        # f - Social belonging
        collective = ['we', 'our', 'us', 'together', 'team', 'organization']
        individual = ['i', 'my', 'me']
        collective_count = sum(1 for w in words if w in collective)
        individual_count = sum(1 for w in words if w in individual)
        f = collective_count / max(collective_count + individual_count, 1)
        
        # τ - Temporal depth (hard to extract from single message)
        # Use message brevity as proxy for relationship depth
        avg_sentence_length = np.mean([len(s.split()) for s in sentences]) if sentences else 10
        tau = max(0.1, min(1.0, 1.0 - (avg_sentence_length / 30)))
        
        # λ - Lens interference (ambiguity)
        hedging = ['maybe', 'perhaps', 'might', 'could', 'possibly', 'somewhat']
        hedge_count = sum(1 for w in words if w in hedging)
        lambda_ = min(1.0, 0.2 + hedge_count / max(len(sentences), 1) * 0.5)
        
        return DimensionalRatio(
            psi=psi,
            rho=rho,
            q=q,
            f=f,
            tau=tau,
            lambda_=lambda_
        )
    
    def compare_lenses(self, text: str) -> Dict[str, ConsultingTranslation]:
        """Compare how the same communication appears through different lenses"""
        results = {}
        for context in ConsultingContext:
            results[context.value] = self.translate(text, context=context)
        return results


# Convenience function
def translate_client_communication(
    text: str,
    context: str = "strategic_advisory",
    personality: Optional[str] = None
) -> Dict[str, Any]:
    """
    Simple interface for translating client communications.
    
    Args:
        text: The communication to translate
        context: Business context string
        personality: Optional personality type string
    
    Returns:
        Dictionary with translation results
    """
    glass = RoseGlassConsultancy()
    
    # Parse context
    try:
        consulting_context = ConsultingContext(context)
    except ValueError:
        consulting_context = ConsultingContext.STRATEGIC_ADVISORY
    
    # Parse personality
    personality_type = None
    if personality:
        try:
            personality_type = PersonalityType(personality)
        except ValueError:
            pass
    
    translation = glass.translate(
        text,
        context=consulting_context,
        personality_hint=personality_type
    )
    
    return translation.to_dict()


if __name__ == "__main__":
    # Example usage
    glass = RoseGlassConsultancy()
    
    test_text = """
    We need to move fast on this acquisition. The board is aligned but our 
    investors are getting nervous about the timeline. I've seen similar 
    situations before and we need to act decisively. Can we meet tomorrow?
    """
    
    result = glass.translate(
        test_text,
        context=ConsultingContext.M_AND_A
    )
    
    print("=" * 60)
    print("ROSE GLASS CONSULTANCY - Translation Result")
    print("=" * 60)
    print(f"\nPattern Visibility:")
    for key, value in result.visibility.to_dict().items():
        print(f"  {key}: {value}")
    
    print(f"\nBreathing Pattern: {result.visibility.breathing_pattern}")
    print(f"Detected Personality: {result.personality_detected}")
    
    print(f"\nAlternative Readings:")
    for reading in result.alternative_readings:
        print(f"  [{reading.lens_used}] {reading.interpretation}")
    
    if result.intervention_signals:
        print(f"\nIntervention Signals:")
        for signal in result.intervention_signals:
            print(f"  ⚠️ {signal.signal_type}: {signal.recommendation}")
    
    print(f"\nRelationship Notes: {result.relationship_notes}")
    print(f"\nConfidence: {result.confidence:.2%}")
