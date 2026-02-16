"""
Business metrics and ROI calculations
Calculates cost savings, efficiency gains, and business value
"""

from typing import List, Dict, Any


# SanDisk-specific constants (from briefing)
WAFERS_PER_MONTH = 40000
MANUAL_INSPECTION_TIME_MIN = 15
ENGINEER_HOURLY_RATE = 75
WAFER_COST = 7500  # Average of $5,000-$10,000
DEFECT_MISS_RATE = 0.075  # 7.5% miss rate for human inspectors


def calculate_business_metrics(prediction_history: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate comprehensive business metrics
    
    Args:
        prediction_history: List of all predictions made
    
    Returns:
        Dictionary with business metrics
    """
    
    total_predictions = len(prediction_history)
    
    if total_predictions == 0:
        return get_default_metrics()
    
    # Time savings
    time_per_wafer_ai = sum(p.get("inference_time_ms", 0) for p in prediction_history) / total_predictions
    time_per_wafer_ai_sec = time_per_wafer_ai / 1000
    time_per_wafer_manual_sec = MANUAL_INSPECTION_TIME_MIN * 60
    
    time_saved_per_wafer = time_per_wafer_manual_sec - time_per_wafer_ai_sec
    time_saved_percentage = (time_saved_per_wafer / time_per_wafer_manual_sec) * 100
    
    # Cost savings
    monthly_manual_cost = (WAFERS_PER_MONTH * MANUAL_INSPECTION_TIME_MIN / 60) * ENGINEER_HOURLY_RATE
    monthly_ai_cost = (WAFERS_PER_MONTH * time_per_wafer_ai_sec / 3600) * ENGINEER_HOURLY_RATE
    monthly_savings = monthly_manual_cost - monthly_ai_cost
    annual_savings = monthly_savings * 12
    
    # Defect detection improvements
    defect_count = sum(1 for p in prediction_history if p.get("is_defective", False))
    defect_rate = (defect_count / total_predictions) * 100 if total_predictions > 0 else 0
    
    # Calculate average confidence
    avg_confidence = sum(p.get("confidence", 0) for p in prediction_history) / total_predictions
    
    # Severity distribution
    severity_counts = {"None": 0, "Low": 0, "Medium": 0, "High": 0, "Critical": 0}
    for pred in prediction_history:
        severity = pred.get("severity", "Low")
        severity_counts[severity] = severity_counts.get(severity, 0) + 1
    
    # Defect class distribution
    class_distribution = {}
    for pred in prediction_history:
        pred_class = pred.get("predicted_class", "Unknown")
        class_distribution[pred_class] = class_distribution.get(pred_class, 0) + 1
    
    # Yield improvement estimate
    # Assuming AI reduces defect miss rate from 7.5% to 1%
    wafers_saved_per_month = WAFERS_PER_MONTH * (DEFECT_MISS_RATE - 0.01)
    cost_savings_from_yield = wafers_saved_per_month * WAFER_COST
    
    return {
        "time_savings": {
            "ai_inspection_time_sec": round(time_per_wafer_ai_sec, 2),
            "manual_inspection_time_sec": time_per_wafer_manual_sec,
            "time_saved_per_wafer_sec": round(time_saved_per_wafer, 2),
            "time_saved_percentage": round(time_saved_percentage, 2),
            "speedup_factor": round(time_per_wafer_manual_sec / time_per_wafer_ai_sec, 2)
        },
        "cost_savings": {
            "monthly_manual_cost": round(monthly_manual_cost, 2),
            "monthly_ai_cost": round(monthly_ai_cost, 2),
            "monthly_savings": round(monthly_savings, 2),
            "annual_savings": round(annual_savings, 2),
            "cost_reduction_percentage": round((monthly_savings / monthly_manual_cost) * 100, 2)
        },
        "yield_improvement": {
            "wafers_saved_per_month": round(wafers_saved_per_month, 2),
            "cost_savings_from_yield_monthly": round(cost_savings_from_yield, 2),
            "cost_savings_from_yield_annual": round(cost_savings_from_yield * 12, 2)
        },
        "detection_metrics": {
            "total_inspections": total_predictions,
            "defects_detected": defect_count,
            "defect_rate_percentage": round(defect_rate, 2),
            "average_confidence": round(avg_confidence, 4),
            "severity_distribution": severity_counts,
            "class_distribution": class_distribution
        },
        "total_annual_savings": round(annual_savings + (cost_savings_from_yield * 12), 2),
        "roi_summary": {
            "inspection_cost_savings": round(annual_savings, 2),
            "yield_improvement_savings": round(cost_savings_from_yield * 12, 2),
            "total_savings": round(annual_savings + (cost_savings_from_yield * 12), 2),
            "payback_period_months": "< 1 month",  # Assuming minimal setup cost
            "roi_percentage": "Infinite (operational improvement)"
        }
    }


def get_default_metrics() -> Dict[str, Any]:
    """
    Return default metrics when no predictions have been made
    
    Returns:
        Default business metrics based on projections
    """
    
    # Calculate projected savings
    ai_inspection_time = 5  # seconds (target)
    manual_inspection_time = MANUAL_INSPECTION_TIME_MIN * 60  # seconds
    
    monthly_manual_cost = (WAFERS_PER_MONTH * MANUAL_INSPECTION_TIME_MIN / 60) * ENGINEER_HOURLY_RATE
    monthly_ai_cost = (WAFERS_PER_MONTH * ai_inspection_time / 3600) * ENGINEER_HOURLY_RATE
    monthly_savings = monthly_manual_cost - monthly_ai_cost
    annual_savings = monthly_savings * 12
    
    # Yield improvement
    wafers_saved_per_month = WAFERS_PER_MONTH * (DEFECT_MISS_RATE - 0.01)
    cost_savings_from_yield = wafers_saved_per_month * WAFER_COST
    
    return {
        "message": "No predictions yet - showing projected metrics",
        "time_savings": {
            "ai_inspection_time_sec": ai_inspection_time,
            "manual_inspection_time_sec": manual_inspection_time,
            "time_saved_per_wafer_sec": manual_inspection_time - ai_inspection_time,
            "time_saved_percentage": round(((manual_inspection_time - ai_inspection_time) / manual_inspection_time) * 100, 2),
            "speedup_factor": round(manual_inspection_time / ai_inspection_time, 2)
        },
        "cost_savings": {
            "monthly_manual_cost": round(monthly_manual_cost, 2),
            "monthly_ai_cost": round(monthly_ai_cost, 2),
            "monthly_savings": round(monthly_savings, 2),
            "annual_savings": round(annual_savings, 2),
            "cost_reduction_percentage": round((monthly_savings / monthly_manual_cost) * 100, 2)
        },
        "yield_improvement": {
            "wafers_saved_per_month": round(wafers_saved_per_month, 0),
            "cost_savings_from_yield_monthly": round(cost_savings_from_yield, 2),
            "cost_savings_from_yield_annual": round(cost_savings_from_yield * 12, 2)
        },
        "detection_metrics": {
            "total_inspections": 0,
            "defects_detected": 0,
            "defect_rate_percentage": 0,
            "average_confidence": 0
        },
        "total_annual_savings": round(annual_savings + (cost_savings_from_yield * 12), 2),
        "roi_summary": {
            "inspection_cost_savings": round(annual_savings, 2),
            "yield_improvement_savings": round(cost_savings_from_yield * 12, 2),
            "total_savings": round(annual_savings + (cost_savings_from_yield * 12), 2),
            "payback_period_months": "< 1 month",
            "roi_percentage": "Infinite (operational improvement)"
        }
    }


def format_currency(amount: float) -> str:
    """Format number as currency"""
    return f"${amount:,.2f}"


def format_percentage(value: float) -> str:
    """Format number as percentage"""
    return f"{value:.2f}%"
