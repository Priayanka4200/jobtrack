from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
import requests
import os

transport_security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=[
        "jobtrack-mcp.onrender.com",
        "localhost",
        "127.0.0.1",
    ],
)

mcp = FastMCP(
    "JobTrack",
    transport_security=transport_security,
)

BACKEND_URL = "https://jobtrack-bpui.onrender.com/api/applications"


@mcp.tool()
def add_job_application(
    company: str,
    role: str,
    deadline: str,
    status: str = "Applied"
) -> str:
    """Add a job application to JobTrack."""

    response = requests.post(
        BACKEND_URL,
        json={
            "company": company,
            "role": role,
            "deadline": deadline,
            "status": status
        }
    )

    if response.status_code != 200:
        return "Failed to add application."

    data = response.json()

    return (
        f"Added application: {data['company']} - "
        f"{data['role']} - {data['deadline']} - {data['status']}"
    )


@mcp.tool()
def list_job_applications() -> str:
    """List all job applications from JobTrack."""

    response = requests.get(BACKEND_URL)

    if response.status_code != 200:
        return "Failed to get applications."

    applications = response.json()

    if not applications:
        return "No job applications found."

    result = []

    for app in applications:
        result.append(
            f"{app['company']} | "
            f"{app['role']} | "
            f"{app['deadline']} | "
            f"{app['status']}"
        )

    return "\n".join(result)


if __name__ == "__main__":
    mcp.settings.host = "0.0.0.0"
    mcp.settings.log_level = "DEBUG"
    mcp.settings.port = int(os.environ.get("PORT", 8000))
    mcp.run(transport="streamable-http")
