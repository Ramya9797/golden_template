from dotenv import load_dotenv
import os

# Load .env file (kept for future OpenAI integration)
load_dotenv()


def review_yaml(findings):

    """
    Temporary AI reviewer mock.
    Replace this with OpenAI API call once quota is available.
    """

    return {
        "reviewed_issues": findings,

        "kubernetes_best_practices": [
            "Add resource requests and limits for CPU and memory",
            "Add readiness and liveness probes",
            "Use proper labels and selectors",
            "Use namespaces for environment separation"
        ],

        "security_improvements": [
            "Add securityContext",
            "Avoid running containers as root",
            "Use image scanning in CI/CD pipeline",
            "Store secrets using Kubernetes Secrets"
        ],

        "cost_optimization": [
            "Configure Horizontal Pod Autoscaler (HPA)",
            "Optimize CPU and memory requests",
            "Remove unused resources",
            "Use appropriate node sizes"
        ],

        "production_readiness": [
            "Add monitoring using Prometheus/Grafana",
            "Add centralized logging",
            "Configure backup strategy",
            "Add CI/CD deployment checks"
        ]
    }