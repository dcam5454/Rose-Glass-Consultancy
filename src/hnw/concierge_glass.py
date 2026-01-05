"""
Rose Glass Consultancy - High-Net-Worth Concierge Module

Specialized translation framework for clients whose life is its own source 
of revenue for service and luxury providers.

This module provides:
- HNW client profile calibrations
- Concierge service context lenses
- Discretion-aware pattern translation
- Multi-jurisdictional communication handling
- Family office and estate management patterns

Philosophy: These clients communicate with extreme compression due to 
high-trust relationships. Translation must respect both the brevity 
and the weight behind minimal words.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
from datetime import datetime
import numpy as np


class HNWClientProfile(Enum):
    """High-Net-Worth client persona calibrations"""
    LEGACY_STEWARD = "legacy_steward"           # Multi-generational wealth
    FOUNDER_CREATOR = "founder_creator"         # Self-made entrepreneurs
    CULTURAL_PATRON = "cultural_patron"         # Arts/philanthropy focused
    PRIVACY_GUARDIAN = "privacy_guardian"       # Extreme discretion needs
    GLOBAL_NOMAD = "global_nomad"               # Multi-jurisdictional life
    PERFORMANCE_ELITE = "performance_elite"     # Athletes, entertainers
    INVESTMENT_PRINCIPAL = "investment_principal"  # Active asset managers
    POLITICAL_ADJACENT = "political_adjacent"   # Connected to power structures
    TECH_OLIGARCH = "tech_oligarch"             # New tech wealth
    DYNASTIC_HEIR = "dynastic_heir"             # Inherited substantial wealth


class ConciergeContext(Enum):
    """Service contexts for HNW concierge operations"""
    ESTATE_MANAGEMENT = "estate_management"
    LIFESTYLE_CURATION = "lifestyle_curation"
    CRISIS_RESPONSE = "crisis_response"
    FAMILY_DYNAMICS = "family_dynamics"
    REPUTATION_STEWARDSHIP = "reputation_stewardship"
    INVESTMENT_ADVISORY = "investment_advisory"
    TRAVEL_LOGISTICS = "travel_logistics"
    SECURITY_COORDINATION = "security_coordination"
    PHILANTHROPIC_STRATEGY = "philanthropic_strategy"
    SUCCESSION_PLANNING = "succession_planning"
    VENDOR_MANAGEMENT = "vendor_management"
    EVENT_ORCHESTRATION = "event_orchestration"


class UrgencyLevel(Enum):
    """HNW-calibrated urgency levels"""
    ROUTINE = "routine"           # Standard timeline
    PREFERRED = "preferred"       # Client preference, flexible
    PRIORITY = "priority"         # Important, near-term
    URGENT = "urgent"             # Requires immediate attention
    CRITICAL = "critical"         # Drop everything
    DISCREET_CRITICAL = "discreet_critical"  # Critical but requires discretion


@dataclass
class DimensionalRatio:
    """Dimensional perception for HNW communications"""
    psi: float = 0.5      # Internal consistency
    rho: float = 0.5      # Accumulated wisdom/context
    q: float = 0.5        # Moral/emotional activation
    f: float = 0.5        # Social belonging/trust circle
    tau: float = 0.5      # Temporal depth (relationship history)
    lambda_: float = 0.5  # Ambiguity/discretion layer
    
    def to_dict(self) -> Dict[str, float]:
        return {
            'psi': round(self.psi, 3),
            'rho': round(self.rho, 3),
            'q': round(self.q, 3),
            'f': round(self.f, 3),
            'tau': round(self.tau, 3),
            'lambda': round(self.lambda_, 3)
        }


@dataclass
class DiscretionAssessment:
    """Assessment of discretion requirements"""
    level: str  # 'standard', 'elevated', 'maximum', 'compartmentalized'
    requires_verbal_only: bool
    involves_third_parties: bool
    reputation_sensitivity: float  # 0-1
    legal_sensitivity: float  # 0-1
    family_sensitivity: float  # 0-1
    notes: str = ""


@dataclass
class ServiceImplication:
    """What the translation implies for service delivery"""
    action_required: str
    urgency: UrgencyLevel
    resources_needed: List[str]
    stakeholders_involved: List[str]
    discretion_requirements: DiscretionAssessment
    anticipated_follow_up: str
    success_indicators: List[str]


@dataclass
class ConciergeTranslation:
    """Complete translation for HNW concierge context"""
    visibility: Dict[str, float]
    urgency_translation: UrgencyLevel
    service_implications: ServiceImplication
    relationship_notes: str
    alternative_readings: List[Dict[str, Any]]
    trust_indicators: Dict[str, float]
    client_profile: HNWClientProfile
    context: ConciergeContext
    confidence: float
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'visibility': self.visibility,
            'urgency': self.urgency_translation.value,
            'service_implications': {
                'action': self.service_implications.action_required,
                'urgency': self.service_implications.urgency.value,
                'resources': self.service_implications.resources_needed,
                'discretion': self.service_implications.discretion_requirements.level
            },
            'relationship_notes': self.relationship_notes,
            'alternative_readings': self.alternative_readings,
            'trust_indicators': self.trust_indicators,
            'client_profile': self.client_profile.value,
            'context': self.context.value,
            'confidence': self.confidence
        }


# HNW Client Profile Calibrations
HNW_PROFILE_CALIBRATIONS = {
    HNWClientProfile.LEGACY_STEWARD: {
        'name': 'Legacy Steward',
        'description': 'Multi-generational wealth, institutional mindset',
        'lens': {
            'psi': 1.3,    # High consistency expected
            'rho': 1.5,    # Deep institutional memory
            'q': 0.6,      # Measured emotional expression
            'f': 1.2,      # Family/institutional loyalty
            'tau': 1.5,    # Very long temporal view
            'lambda_': 0.7  # Moderate discretion baseline
        },
        'urgency_baseline': 0.3,
        'formality_expectation': 0.8,
        'trust_threshold': 0.7,
        'typical_concerns': ['succession', 'legacy', 'family harmony', 'institutional continuity']
    },
    HNWClientProfile.FOUNDER_CREATOR: {
        'name': 'Founder Creator',
        'description': 'Self-made entrepreneurs, high agency',
        'lens': {
            'psi': 1.0,
            'rho': 0.9,    # May question precedent
            'q': 1.3,      # High drive residue
            'f': 0.8,      # More independent
            'tau': 0.8,    # Creates new paths
            'lambda_': 1.0
        },
        'urgency_baseline': 0.5,
        'formality_expectation': 0.4,
        'trust_threshold': 0.6,
        'typical_concerns': ['efficiency', 'opportunity', 'control', 'growth']
    },
    HNWClientProfile.CULTURAL_PATRON: {
        'name': 'Cultural Patron',
        'description': 'Arts, philanthropy, legacy through giving',
        'lens': {
            'psi': 1.1,
            'rho': 1.3,    # Values cultural wisdom
            'q': 1.2,      # Values-driven
            'f': 1.3,      # Broad social connection
            'tau': 1.2,
            'lambda_': 0.9
        },
        'urgency_baseline': 0.3,
        'formality_expectation': 0.6,
        'trust_threshold': 0.5,
        'typical_concerns': ['impact', 'recognition', 'cultural preservation', 'community']
    },
    HNWClientProfile.PRIVACY_GUARDIAN: {
        'name': 'Privacy Guardian',
        'description': 'Extreme discretion, minimal exposure',
        'lens': {
            'psi': 1.2,
            'rho': 1.1,
            'q': 0.7,      # Controlled expression
            'f': 0.5,      # Tight trust circle
            'tau': 1.3,    # Long verification period
            'lambda_': 1.5  # Maximum discretion
        },
        'urgency_baseline': 0.4,
        'formality_expectation': 0.7,
        'trust_threshold': 0.9,
        'typical_concerns': ['security', 'exposure', 'documentation', 'access control']
    },
    HNWClientProfile.GLOBAL_NOMAD: {
        'name': 'Global Nomad',
        'description': 'Multi-jurisdictional, culturally fluid',
        'lens': {
            'psi': 0.9,    # Accepts some inconsistency
            'rho': 1.0,
            'q': 1.0,
            'f': 1.1,      # Broad but shallow networks
            'tau': 0.8,
            'lambda_': 1.3  # Cultural code-switching
        },
        'urgency_baseline': 0.5,
        'formality_expectation': 0.5,
        'trust_threshold': 0.6,
        'typical_concerns': ['logistics', 'timezone', 'local expertise', 'flexibility']
    },
    HNWClientProfile.PERFORMANCE_ELITE: {
        'name': 'Performance Elite',
        'description': 'Athletes, entertainers, public figures',
        'lens': {
            'psi': 0.9,
            'rho': 0.8,
            'q': 1.4,      # Intensity-calibrated
            'f': 1.2,      # Team/entourage dynamic
            'tau': 0.7,    # Career-arc temporal
            'lambda_': 1.2  # Public/private split
        },
        'urgency_baseline': 0.6,
        'formality_expectation': 0.3,
        'trust_threshold': 0.7,
        'typical_concerns': ['schedule', 'performance', 'image', 'recovery']
    },
    HNWClientProfile.INVESTMENT_PRINCIPAL: {
        'name': 'Investment Principal',
        'description': 'Active asset managers, deal-focused',
        'lens': {
            'psi': 1.3,    # High analytical consistency
            'rho': 1.2,
            'q': 1.1,
            'f': 0.9,
            'tau': 1.0,
            'lambda_': 0.8
        },
        'urgency_baseline': 0.5,
        'formality_expectation': 0.6,
        'trust_threshold': 0.6,
        'typical_concerns': ['returns', 'risk', 'timing', 'information']
    },
    HNWClientProfile.POLITICAL_ADJACENT: {
        'name': 'Political Adjacent',
        'description': 'Connected to power structures',
        'lens': {
            'psi': 1.1,
            'rho': 1.2,
            'q': 1.0,
            'f': 1.3,      # Network importance
            'tau': 1.1,
            'lambda_': 1.4  # High discretion
        },
        'urgency_baseline': 0.5,
        'formality_expectation': 0.7,
        'trust_threshold': 0.8,
        'typical_concerns': ['optics', 'relationships', 'timing', 'exposure']
    },
    HNWClientProfile.TECH_OLIGARCH: {
        'name': 'Tech Oligarch',
        'description': 'New tech wealth, disruptive mindset',
        'lens': {
            'psi': 1.0,
            'rho': 0.7,    # May dismiss precedent
            'q': 1.2,
            'f': 0.8,
            'tau': 0.6,    # Future-focused
            'lambda_': 1.1
        },
        'urgency_baseline': 0.6,
        'formality_expectation': 0.2,
        'trust_threshold': 0.5,
        'typical_concerns': ['efficiency', 'innovation', 'scale', 'disruption']
    },
    HNWClientProfile.DYNASTIC_HEIR: {
        'name': 'Dynastic Heir',
        'description': 'Inherited substantial wealth',
        'lens': {
            'psi': 1.1,
            'rho': 1.4,    # Weight of family history
            'q': 0.9,
            'f': 1.3,      # Family system importance
            'tau': 1.4,
            'lambda_': 1.0
        },
        'urgency_baseline': 0.3,
        'formality_expectation': 0.7,
        'trust_threshold': 0.7,
        'typical_concerns': ['expectations', 'identity', 'family', 'purpose']
    }
}


# Concierge Service Context Calibrations
CONTEXT_CALIBRATIONS = {
    ConciergeContext.ESTATE_MANAGEMENT: {
        'name': 'Estate Management',
        'description': 'Property, staff, household operations',
        'urgency_multiplier': 0.8,
        'discretion_baseline': 'standard',
        'typical_stakeholders': ['house manager', 'staff', 'vendors', 'family members'],
        'key_dimensions': ['tau', 'rho']
    },
    ConciergeContext.LIFESTYLE_CURATION: {
        'name': 'Lifestyle Curation',
        'description': 'Preferences, experiences, personal taste',
        'urgency_multiplier': 0.7,
        'discretion_baseline': 'elevated',
        'typical_stakeholders': ['vendors', 'specialists', 'advisors'],
        'key_dimensions': ['q', 'f']
    },
    ConciergeContext.CRISIS_RESPONSE: {
        'name': 'Crisis Response',
        'description': 'Urgent problems requiring immediate action',
        'urgency_multiplier': 2.0,
        'discretion_baseline': 'maximum',
        'typical_stakeholders': ['security', 'legal', 'medical', 'PR'],
        'key_dimensions': ['q', 'psi']
    },
    ConciergeContext.FAMILY_DYNAMICS: {
        'name': 'Family Dynamics',
        'description': 'Interpersonal family matters',
        'urgency_multiplier': 1.0,
        'discretion_baseline': 'compartmentalized',
        'typical_stakeholders': ['family members', 'advisors', 'therapists'],
        'key_dimensions': ['f', 'tau', 'lambda_']
    },
    ConciergeContext.REPUTATION_STEWARDSHIP: {
        'name': 'Reputation Stewardship',
        'description': 'Public image, media, social standing',
        'urgency_multiplier': 1.5,
        'discretion_baseline': 'maximum',
        'typical_stakeholders': ['PR', 'legal', 'media contacts'],
        'key_dimensions': ['f', 'lambda_']
    },
    ConciergeContext.INVESTMENT_ADVISORY: {
        'name': 'Investment Advisory',
        'description': 'Financial decisions, opportunities',
        'urgency_multiplier': 1.2,
        'discretion_baseline': 'elevated',
        'typical_stakeholders': ['wealth managers', 'advisors', 'legal'],
        'key_dimensions': ['psi', 'rho']
    },
    ConciergeContext.TRAVEL_LOGISTICS: {
        'name': 'Travel Logistics',
        'description': 'Movement, transportation, accommodations',
        'urgency_multiplier': 1.3,
        'discretion_baseline': 'elevated',
        'typical_stakeholders': ['aviation', 'security', 'hotels', 'drivers'],
        'key_dimensions': ['psi', 'q']
    },
    ConciergeContext.SECURITY_COORDINATION: {
        'name': 'Security Coordination',
        'description': 'Personal and asset security',
        'urgency_multiplier': 1.8,
        'discretion_baseline': 'maximum',
        'typical_stakeholders': ['security team', 'legal', 'insurance'],
        'key_dimensions': ['q', 'lambda_']
    },
    ConciergeContext.PHILANTHROPIC_STRATEGY: {
        'name': 'Philanthropic Strategy',
        'description': 'Charitable giving, foundation work',
        'urgency_multiplier': 0.6,
        'discretion_baseline': 'standard',
        'typical_stakeholders': ['foundation staff', 'nonprofits', 'advisors'],
        'key_dimensions': ['rho', 'f']
    },
    ConciergeContext.SUCCESSION_PLANNING: {
        'name': 'Succession Planning',
        'description': 'Wealth transfer, next generation',
        'urgency_multiplier': 0.5,
        'discretion_baseline': 'compartmentalized',
        'typical_stakeholders': ['family', 'legal', 'wealth managers', 'trustees'],
        'key_dimensions': ['tau', 'rho', 'f']
    },
    ConciergeContext.VENDOR_MANAGEMENT: {
        'name': 'Vendor Management',
        'description': 'Service provider relationships',
        'urgency_multiplier': 0.9,
        'discretion_baseline': 'standard',
        'typical_stakeholders': ['vendors', 'contractors', 'staff'],
        'key_dimensions': ['psi', 'tau']
    },
    ConciergeContext.EVENT_ORCHESTRATION: {
        'name': 'Event Orchestration',
        'description': 'Social events, gatherings, occasions',
        'urgency_multiplier': 1.1,
        'discretion_baseline': 'elevated',
        'typical_stakeholders': ['planners', 'vendors', 'guests', 'staff'],
        'key_dimensions': ['f', 'q']
    }
}


class ConciergeGlass:
    """
    Specialized Rose Glass for High-Net-Worth concierge applications.
    
    Key differences from standard consulting:
    - Extreme compression tolerance (high-trust brevity)
    - Discretion-aware translation
    - Anticipatory service implications
    - Multi-stakeholder awareness
    """
    
    def __init__(
        self,
        default_profile: HNWClientProfile = HNWClientProfile.LEGACY_STEWARD,
        default_context: ConciergeContext = ConciergeContext.ESTATE_MANAGEMENT
    ):
        self.default_profile = default_profile
        self.default_context = default_context
        self.profile_calibration = HNW_PROFILE_CALIBRATIONS[default_profile]
        self.context_calibration = CONTEXT_CALIBRATIONS[default_context]
        
        # Biological optimization parameters
        self.km = 0.20
        self.ki = 0.85
    
    def set_client_profile(self, profile: HNWClientProfile):
        """Update client profile"""
        self.default_profile = profile
        self.profile_calibration = HNW_PROFILE_CALIBRATIONS[profile]
    
    def set_context(self, context: ConciergeContext):
        """Update service context"""
        self.default_context = context
        self.context_calibration = CONTEXT_CALIBRATIONS[context]
    
    def _apply_lens(self, dims: DimensionalRatio) -> DimensionalRatio:
        """Apply client profile lens to dimensions"""
        lens = self.profile_calibration['lens']
        return DimensionalRatio(
            psi=min(1.0, dims.psi * lens.get('psi', 1.0)),
            rho=min(1.0, dims.rho * lens.get('rho', 1.0)),
            q=min(1.0, dims.q * lens.get('q', 1.0)),
            f=min(1.0, dims.f * lens.get('f', 1.0)),
            tau=min(1.0, dims.tau * lens.get('tau', 1.0)),
            lambda_=min(1.0, dims.lambda_ * lens.get('lambda_', 1.0))
        )
    
    def _calculate_biological_optimization(self, q: float) -> float:
        """Apply biological optimization to q"""
        return q / (self.km + q + (q ** 2) / self.ki)
    
    def _assess_urgency(self, dims: DimensionalRatio, text: str) -> UrgencyLevel:
        """Translate dimensional patterns to urgency level"""
        # Get baselines
        profile_baseline = self.profile_calibration['urgency_baseline']
        context_multiplier = self.context_calibration['urgency_multiplier']
        
        # Calculate effective urgency
        raw_urgency = dims.q * context_multiplier
        
        # Adjust for high-discretion signals
        if dims.lambda_ > 0.8 and raw_urgency > 0.7:
            return UrgencyLevel.DISCREET_CRITICAL
        
        # Map to levels
        if raw_urgency >= 0.9:
            return UrgencyLevel.CRITICAL
        elif raw_urgency >= 0.7:
            return UrgencyLevel.URGENT
        elif raw_urgency >= 0.5:
            return UrgencyLevel.PRIORITY
        elif raw_urgency >= 0.3:
            return UrgencyLevel.PREFERRED
        else:
            return UrgencyLevel.ROUTINE
    
    def _assess_discretion(self, dims: DimensionalRatio, text: str) -> DiscretionAssessment:
        """Assess discretion requirements"""
        baseline = self.context_calibration['discretion_baseline']
        
        # Elevate based on lambda and profile
        if dims.lambda_ > 0.7:
            if baseline == 'standard':
                baseline = 'elevated'
            elif baseline == 'elevated':
                baseline = 'maximum'
        
        # Check for sensitive keywords (simplified)
        sensitive_terms = ['private', 'confidential', 'between us', 'discreet', 
                         'family', 'personal', 'sensitive']
        text_lower = text.lower()
        sensitivity_hits = sum(1 for term in sensitive_terms if term in text_lower)
        
        return DiscretionAssessment(
            level=baseline,
            requires_verbal_only=dims.lambda_ > 0.85,
            involves_third_parties=dims.f > 0.6,
            reputation_sensitivity=dims.lambda_ * 0.8,
            legal_sensitivity=0.3 if 'legal' in text_lower or 'attorney' in text_lower else 0.1,
            family_sensitivity=dims.f * dims.lambda_ if 'family' in text_lower else 0.2,
            notes="Elevated discretion recommended" if sensitivity_hits > 2 else ""
        )
    
    def _generate_service_implications(
        self, 
        dims: DimensionalRatio, 
        urgency: UrgencyLevel,
        discretion: DiscretionAssessment,
        text: str
    ) -> ServiceImplication:
        """Generate actionable service implications"""
        context_config = self.context_calibration
        
        # Determine primary action
        if urgency in [UrgencyLevel.CRITICAL, UrgencyLevel.DISCREET_CRITICAL]:
            action = "Immediate response required - escalate to principal directly"
        elif urgency == UrgencyLevel.URGENT:
            action = "Priority handling - respond within 2 hours"
        elif urgency == UrgencyLevel.PRIORITY:
            action = "Same-day response expected"
        else:
            action = "Standard workflow - respond per normal schedule"
        
        # Identify resources
        resources = list(context_config['typical_stakeholders'][:3])
        if discretion.level == 'maximum':
            resources.append('discretion-cleared staff only')
        
        # Identify stakeholders
        stakeholders = []
        if dims.f > 0.6:
            stakeholders.extend(['family office', 'trusted advisors'])
        if 'staff' in text.lower():
            stakeholders.append('house staff')
        
        return ServiceImplication(
            action_required=action,
            urgency=urgency,
            resources_needed=resources,
            stakeholders_involved=stakeholders or ['principal only'],
            discretion_requirements=discretion,
            anticipated_follow_up="Confirmation and status update within 24 hours",
            success_indicators=["Principal acknowledgment", "Issue resolution", "No escalation needed"]
        )
    
    def _calculate_trust_indicators(self, dims: DimensionalRatio, text: str) -> Dict[str, float]:
        """Calculate trust-related indicators"""
        # High tau + compressed message = high trust
        compression = 1.0 - (len(text.split()) / 100)  # Shorter = more compressed
        compression = max(0.0, min(1.0, compression))
        
        return {
            'relationship_depth': dims.tau,
            'communication_compression': compression,
            'trust_circle_position': dims.f * dims.tau,
            'discretion_expectation': dims.lambda_,
            'formality_match': 1.0 - abs(dims.psi - self.profile_calibration['formality_expectation'])
        }
    
    def _generate_alternative_readings(
        self, 
        dims: DimensionalRatio
    ) -> List[Dict[str, Any]]:
        """Generate alternative interpretations"""
        readings = []
        
        # Primary reading
        readings.append({
            'interpretation': self._interpret_primary(dims),
            'confidence': 0.7,
            'lens': self.default_profile.value
        })
        
        # High-trust brevity reading
        if dims.tau > 0.6:
            readings.append({
                'interpretation': "Compressed communication indicates high trust - minimal words carry maximum weight",
                'confidence': dims.tau,
                'lens': 'trust_interpretation'
            })
        
        # Discretion-motivated reading
        if dims.lambda_ > 0.5:
            readings.append({
                'interpretation': "Communication may be intentionally vague for discretion - read between lines",
                'confidence': dims.lambda_,
                'lens': 'discretion_interpretation'
            })
        
        return readings
    
    def _interpret_primary(self, dims: DimensionalRatio) -> str:
        """Generate primary interpretation"""
        notes = []
        
        if dims.q > 0.7:
            notes.append("elevated urgency")
        if dims.tau > 0.7:
            notes.append("leveraging established relationship")
        if dims.f > 0.7:
            notes.append("collective/family framing")
        if dims.lambda_ > 0.7:
            notes.append("discretion signaling")
        if dims.psi > 0.8:
            notes.append("clear direction")
        elif dims.psi < 0.4:
            notes.append("exploratory/uncertain")
        
        return "Communication shows: " + ", ".join(notes) if notes else "Standard communication pattern"
    
    def _generate_relationship_notes(self, dims: DimensionalRatio) -> str:
        """Generate relationship-specific notes"""
        profile_name = self.profile_calibration['name']
        trust_threshold = self.profile_calibration['trust_threshold']
        
        notes = [f"Client profile: {profile_name}"]
        
        if dims.tau >= trust_threshold:
            notes.append("Communication within established trust parameters")
        else:
            notes.append("Communication suggests need for trust-building acknowledgment")
        
        if dims.f > 0.7:
            notes.append("May involve family/team dynamics")
        
        typical_concerns = self.profile_calibration['typical_concerns']
        notes.append(f"Profile typical concerns: {', '.join(typical_concerns[:2])}")
        
        return ". ".join(notes) + "."
    
    def _extract_dimensions(self, text: str) -> DimensionalRatio:
        """
        Extract dimensional patterns from HNW communication.
        Calibrated for high-compression, high-trust messages.
        """
        words = text.lower().split()
        word_count = len(words)
        
        # HNW clients often communicate with extreme brevity
        # Short messages from known clients indicate high trust
        
        # Ψ - Consistency (brevity often = clarity in HNW context)
        psi = 0.6 + (0.3 if word_count < 20 else 0.0)
        
        # ρ - Wisdom (references to history, precedent)
        wisdom_markers = ['usual', 'always', 'typically', 'prefer', 'standard']
        wisdom_hits = sum(1 for w in words if w in wisdom_markers)
        rho = 0.4 + min(0.5, wisdom_hits * 0.15)
        
        # q - Urgency
        urgency_markers = ['asap', 'immediately', 'urgent', 'now', 'today', 'need', 'must']
        urgency_hits = sum(1 for w in words if w in urgency_markers)
        q = 0.3 + min(0.6, urgency_hits * 0.2)
        
        # f - Social/trust circle
        trust_markers = ['we', 'our', 'family', 'team', 'usual']
        trust_hits = sum(1 for w in words if w in trust_markers)
        f = 0.4 + min(0.5, trust_hits * 0.15)
        
        # τ - Relationship depth (compression as proxy)
        # Very short messages indicate deep trust
        tau = 0.5 + (0.4 if word_count < 15 else 0.2 if word_count < 30 else 0.0)
        
        # λ - Discretion signals
        discretion_markers = ['private', 'between', 'confidential', 'discreet', 'quiet']
        discretion_hits = sum(1 for w in words if w in discretion_markers)
        lambda_ = 0.3 + min(0.6, discretion_hits * 0.2)
        
        return DimensionalRatio(
            psi=min(1.0, psi),
            rho=min(1.0, rho),
            q=min(1.0, q),
            f=min(1.0, f),
            tau=min(1.0, tau),
            lambda_=min(1.0, lambda_)
        )
    
    def translate(
        self,
        text: str,
        client_profile: Optional[HNWClientProfile] = None,
        context: Optional[ConciergeContext] = None,
        relationship_history: Optional[float] = None
    ) -> ConciergeTranslation:
        """
        Main translation method for HNW communications.
        
        Args:
            text: Client communication
            client_profile: Override client profile
            context: Override service context
            relationship_history: Override τ (relationship depth)
        
        Returns:
            ConciergeTranslation with full analysis
        """
        # Set profile and context
        if client_profile:
            self.set_client_profile(client_profile)
        if context:
            self.set_context(context)
        
        # Extract dimensions
        dims = self._extract_dimensions(text)
        
        # Override relationship history if provided
        if relationship_history is not None:
            dims.tau = relationship_history
        
        # Apply client profile lens
        dims = self._apply_lens(dims)
        
        # Assess urgency and discretion
        urgency = self._assess_urgency(dims, text)
        discretion = self._assess_discretion(dims, text)
        
        # Generate service implications
        service = self._generate_service_implications(dims, urgency, discretion, text)
        
        # Calculate trust indicators
        trust = self._calculate_trust_indicators(dims, text)
        
        # Generate alternative readings
        alternatives = self._generate_alternative_readings(dims)
        
        # Generate relationship notes
        notes = self._generate_relationship_notes(dims)
        
        # Calculate confidence (inverse of ambiguity)
        confidence = 1.0 - dims.lambda_ * 0.5
        
        return ConciergeTranslation(
            visibility=dims.to_dict(),
            urgency_translation=urgency,
            service_implications=service,
            relationship_notes=notes,
            alternative_readings=alternatives,
            trust_indicators=trust,
            client_profile=self.default_profile,
            context=self.default_context,
            confidence=confidence
        )


def demonstrate_concierge():
    """Demonstrate the HNW Concierge module"""
    
    print("=" * 70)
    print("ROSE GLASS CONSULTANCY - HNW Concierge Demo")
    print("=" * 70)
    
    concierge = ConciergeGlass()
    
    # Example 1: Legacy Steward - Estate Management
    print("\n--- Example 1: Legacy Steward / Estate Management ---")
    concierge.set_client_profile(HNWClientProfile.LEGACY_STEWARD)
    concierge.set_context(ConciergeContext.ESTATE_MANAGEMENT)
    
    message1 = "The Aspen house needs attention before the holidays. Also, remind me about the foundation board meeting."
    result1 = concierge.translate(message1, relationship_history=0.85)
    
    print(f"Message: {message1}")
    print(f"Urgency: {result1.urgency_translation.value}")
    print(f"Discretion: {result1.service_implications.discretion_requirements.level}")
    print(f"Trust indicators: {result1.trust_indicators}")
    
    # Example 2: Performance Elite - Crisis Response
    print("\n--- Example 2: Performance Elite / Crisis Response ---")
    concierge.set_client_profile(HNWClientProfile.PERFORMANCE_ELITE)
    concierge.set_context(ConciergeContext.CRISIS_RESPONSE)
    
    message2 = "Need the jet. Now. Keep it quiet."
    result2 = concierge.translate(message2, relationship_history=0.9)
    
    print(f"Message: {message2}")
    print(f"Urgency: {result2.urgency_translation.value}")
    print(f"Discretion: {result2.service_implications.discretion_requirements.level}")
    print(f"Action: {result2.service_implications.action_required}")
    
    # Example 3: Privacy Guardian - Family Dynamics
    print("\n--- Example 3: Privacy Guardian / Family Dynamics ---")
    concierge.set_client_profile(HNWClientProfile.PRIVACY_GUARDIAN)
    concierge.set_context(ConciergeContext.FAMILY_DYNAMICS)
    
    message3 = "Need to discuss the situation with my son. Privately. Not on email."
    result3 = concierge.translate(message3)
    
    print(f"Message: {message3}")
    print(f"Urgency: {result3.urgency_translation.value}")
    print(f"Discretion: {result3.service_implications.discretion_requirements.level}")
    print(f"Verbal only required: {result3.service_implications.discretion_requirements.requires_verbal_only}")
    
    print("\n--- Alternative Readings (Example 3) ---")
    for reading in result3.alternative_readings:
        print(f"  [{reading['lens']}] {reading['interpretation']}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_concierge()
