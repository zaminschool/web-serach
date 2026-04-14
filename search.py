from tavily import TavilyClient
from typing import Any, Dict, List, Optional


def parse_tavily_response(response: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize and clean Tavily API response.

    Returns structured and safe-to-use data for downstream systems.
    """

    if not isinstance(response, dict):
        raise ValueError("Response must be a dictionary")

    results = response.get("results") or []

    cleaned_results: List[Dict[str, Any]] = [
        _extract_result(item) for item in results if isinstance(item, dict)
    ]

    return {
        "query": response.get("query"),
        "response_time": _safe_float(response.get("response_time")),
        "results_count": len(cleaned_results),
        "results": cleaned_results,
    }


def _extract_result(item: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract and normalize a single result item
    """
    return {
        "title": item.get("title"),
        "url": item.get("url"),
        "snippet": _clean_text(item.get("content")),
        "score": _safe_float(item.get("score"), default=0.0),
    }


def _clean_text(text: Optional[str], max_length: int = 300) -> Optional[str]:
    """
    Clean and truncate text content
    """
    if not text:
        return None

    text = text.strip().replace("\n", " ")

    if len(text) > max_length:
        return text[:max_length] + "..."

    return text


def _safe_float(value: Any, default: float = None) -> Optional[float]:
    """
    Safely convert value to float
    """
    try:
        return round(float(value), 3)
    except (TypeError, ValueError):
        return default


def get_top_results(data: Dict[str, Any], limit: int = 3) -> List[Dict[str, Any]]:
    return sorted(
        data.get("results", []),
        key=lambda x: x.get("score") or 0,
        reverse=True
    )[:limit]
