"""Risk scoring engine combining transaction, graph, and device features."""
from dataclasses import dataclass
from typing import List


@dataclass
class RiskFactor:
    name: str
    score: float
    description: str


# Feature weights (configurable)
WEIGHTS = {
    "transaction_anomaly": 20,
    "fraud_network_connection": 30,
    "suspicious_device": 15,
    "location_mismatch": 10,
    "velocity_anomaly": 15,
    "amount_anomaly": 10,
}


def compute_risk_score(
    transaction_anomaly: bool = False,
    fraud_network_count: int = 0,
    suspicious_device: bool = False,
    location_mismatch: bool = False,
    velocity_anomaly: bool = False,
    amount_anomaly: bool = False,
) -> tuple[float, List[RiskFactor]]:
    """Compute aggregate risk score (0-100) from contributing factors."""
    factors: List[RiskFactor] = []
    total = 0.0

    if transaction_anomaly:
        total += WEIGHTS["transaction_anomaly"]
        factors.append(RiskFactor("transaction_anomaly", WEIGHTS["transaction_anomaly"], "Unusual transaction pattern"))

    if fraud_network_count > 0:
        score = min(WEIGHTS["fraud_network_connection"] * fraud_network_count, 30)
        total += score
        factors.append(RiskFactor("fraud_network", score, f"Connected to {fraud_network_count} suspicious accounts"))

    if suspicious_device:
        total += WEIGHTS["suspicious_device"]
        factors.append(RiskFactor("suspicious_device", WEIGHTS["suspicious_device"], "Device linked to fraud case"))

    if location_mismatch:
        total += WEIGHTS["location_mismatch"]
        factors.append(RiskFactor("location_mismatch", WEIGHTS["location_mismatch"], "Geographic anomaly"))

    if velocity_anomaly:
        total += WEIGHTS["velocity_anomaly"]
        factors.append(RiskFactor("velocity_anomaly", WEIGHTS["velocity_anomaly"], "Sudden activity spike"))

    if amount_anomaly:
        total += WEIGHTS["amount_anomaly"]
        factors.append(RiskFactor("amount_anomaly", WEIGHTS["amount_anomaly"], "Unusual transaction amount"))

    return min(100.0, total), factors
