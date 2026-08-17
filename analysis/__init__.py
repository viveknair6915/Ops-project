"""Analysis package initialization."""
from analysis.statistics import calculate_dataset_statistics
from analysis.opportunity import calculate_opportunity_score
from analysis.patterns import generate_headline_findings
from analysis.clustering import cluster_applications

__all__ = [
    "calculate_dataset_statistics",
    "calculate_opportunity_score",
    "generate_headline_findings",
    "cluster_applications"
]
