"""Source Trust Engine for scoring and classifying data sources."""

from dataclasses import dataclass
from enum import Enum


class TrustTier(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


# Authoritative source categories and their default trust tiers
SOURCE_TRUST_MAP: dict[str, TrustTier] = {
    "cag_report": TrustTier.HIGH,
    "ministry_notification": TrustTier.HIGH,
    "official_gazette": TrustTier.HIGH,
    "official_dashboard": TrustTier.HIGH,
    "parliament_record": TrustTier.HIGH,
    "signed_departmental_record": TrustTier.HIGH,
    "pib_release": TrustTier.HIGH,
    "rti_response": TrustTier.MEDIUM,
    "district_notice": TrustTier.MEDIUM,
    "local_authority_record": TrustTier.MEDIUM,
    "tender_addendum": TrustTier.MEDIUM,
    "gem_portal": TrustTier.HIGH,
    "cppp_portal": TrustTier.HIGH,
    "user_upload": TrustTier.LOW,
    "unofficial_compilation": TrustTier.LOW,
    "third_party_mirror": TrustTier.LOW,
    "ocr_extraction": TrustTier.LOW,
}

TRUST_TIER_SCORES: dict[TrustTier, float] = {
    TrustTier.HIGH: 0.9,
    TrustTier.MEDIUM: 0.6,
    TrustTier.LOW: 0.3,
}


@dataclass
class TrustAssessment:
    tier: TrustTier
    score: float
    reason: str
    can_override_lower: bool


def assess_source_trust(category: str, has_corroboration: bool = False) -> TrustAssessment:
    tier = SOURCE_TRUST_MAP.get(category, TrustTier.LOW)
    base_score = TRUST_TIER_SCORES[tier]

    if has_corroboration and tier == TrustTier.LOW:
        base_score = min(base_score + 0.15, TRUST_TIER_SCORES[TrustTier.MEDIUM])

    return TrustAssessment(
        tier=tier,
        score=base_score,
        reason=f"Category '{category}' maps to {tier.value} trust tier",
        can_override_lower=tier in (TrustTier.HIGH, TrustTier.MEDIUM),
    )


def can_override(higher_trust: TrustTier, lower_trust: TrustTier) -> bool:
    tier_order = {TrustTier.HIGH: 3, TrustTier.MEDIUM: 2, TrustTier.LOW: 1}
    return tier_order[higher_trust] > tier_order[lower_trust]
