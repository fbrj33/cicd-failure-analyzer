def analyze_log(log: str):

    if "ModuleNotFoundError" in log:
        return {
            "failure_type": "dependency_error",
            "root_cause": "Missing Python dependency",
            "suggested_fix": "Install the missing package using pip"
        }

    elif "Permission denied" in log:
        return {
            "failure_type": "permission_error",
            "root_cause": "Insufficient file permissions",
            "suggested_fix": "Check file or execution permissions"
        }

    elif "failed to build" in log:
        return {
            "failure_type": "docker_build_error",
            "root_cause": "Docker image build failure",
            "suggested_fix": "Inspect Dockerfile syntax and dependencies"
        }

    elif "AssertionError" in log:
        return {
            "failure_type": "test_failure",
            "root_cause": "A test assertion failed",
            "suggested_fix": "Review failing test case and expected output"
        }

    elif "Authentication failed" in log:
        return {
            "failure_type": "authentication_error",
            "root_cause": "Invalid credentials or token",
            "suggested_fix": "Check authentication secrets and environment variables"
        }

    elif "Connection refused" in log:
        return {
            "failure_type": "network_error",
            "root_cause": "Unable to connect to service",
            "suggested_fix": "Check service availability and port configuration"
        }

    elif "Out of memory" in log:
        return {
            "failure_type": "resource_error",
            "root_cause": "System memory exhausted",
            "suggested_fix": "Increase available memory or optimize workload"
        }

    else:
        return {
            "failure_type": "unknown",
            "root_cause": "Could not classify error",
            "suggested_fix": "Inspect logs manually"
        }