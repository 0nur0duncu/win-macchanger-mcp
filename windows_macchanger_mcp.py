"""
windows_macchanger_mcp.py

A FastMCP server for Windows that replicates the functionality of the Linux
`macchanger` utility by wrapping native PowerShell commands.

Provides tools to list interfaces, show, set, and reset MAC addresses.

IMPORTANT:
To use tools that modify the MAC address (`set_random_mac`, `set_specific_mac`, `reset_mac`),
the script or the client application (like Claude Desktop) must be run with
Administrator privileges.
"""
import json
import random
import re
import subprocess
from typing import Any

from fastmcp import Context, FastMCP

# --- MCP Server Definition ---
mcp = FastMCP(
    name="Windows MAC Changer",
    instructions="A tool for managing MAC addresses on Windows. "
    "Requires Administrator privileges to change MAC addresses.",
)


# --- Helper Functions ---
def _run_powershell(command: str) -> dict[str, Any]:
    """Executes a PowerShell command and returns the JSON output."""
    try:
        # Using PowerShell Core (pwsh) if available, otherwise fallback to Windows PowerShell
        ps_executable = "pwsh"
        try:
            subprocess.run(
                [ps_executable, "-Version"],
                check=True,
                capture_output=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
        except (FileNotFoundError, subprocess.CalledProcessError):
            ps_executable = "powershell"

        result = subprocess.run(
            [ps_executable, "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            check=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        # Handle cases where PowerShell might not return any output for a valid query
        if not result.stdout.strip():
            return {"status": "success", "data": []}
        return {"status": "success", "data": json.loads(result.stdout)}
    except subprocess.CalledProcessError as e:
        error_message = (
            f"PowerShell command failed with exit code {e.returncode}.\n"
            f"Error: {e.stderr.strip()}\n"
            "This may be due to insufficient permissions. "
            "Try running the client application as an Administrator."
        )
        return {"status": "error", "message": error_message}
    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "Failed to parse PowerShell output as JSON.",
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


def _generate_random_mac() -> str:
    """
    Generates a random, locally administered, unicast MAC address.
    The second character must be 2, 6, A, or E.
    """
    mac = [
        0x02,  # Set the locally administered bit
        random.randint(0x00, 0xFF),
        random.randint(0x00, 0xFF),
        random.randint(0x00, 0xFF),
        random.randint(0x00, 0xFF),
        random.randint(0x00, 0xFF),
    ]
    return "-".join(f"{b:02X}" for b in mac)


def _validate_mac(mac_address: str) -> bool:
    """Validates the format of a MAC address (e.g., XX-XX-XX-XX-XX-XX)."""
    pattern = re.compile(r"^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$")
    return bool(pattern.match(mac_address))


# --- MCP Resources (Read-only data) ---


@mcp.resource("interfaces://list")
def list_interfaces() -> dict[str, Any]:
    """Lists available network interfaces on the Windows machine."""
    command = (
        "Get-NetAdapter | "
        "Select-Object -Property Name, MacAddress, InterfaceDescription, Status | "
        "ConvertTo-Json"
    )
    return _run_powershell(command)


# --- MCP Tools (Actions) ---


@mcp.tool
def show_mac(interface_name: str) -> dict[str, Any]:
    """Shows the current MAC address and details for a specific network interface."""
    command = (
        f"Get-NetAdapter -Name '{interface_name}' | "
        "Select-Object -Property Name, MacAddress, InterfaceDescription, Status | "
        "ConvertTo-Json"
    )
    return _run_powershell(command)


@mcp.tool
def set_random_mac(interface_name: str, ctx: Context) -> dict[str, Any]:
    """
    Sets a random MAC address for a specific network interface.
    Requires Administrator privileges.
    """
    new_mac = _generate_random_mac()
    ctx.info(f"Generated random MAC: {new_mac}")
    command = (
        f"Set-NetAdapter -Name '{interface_name}' -MacAddress '{new_mac}' -Confirm:$false"
    )
    result = _run_powershell(command)
    if result["status"] == "success":
        result["new_mac"] = new_mac
    return result


@mcp.tool
def set_specific_mac(interface_name: str, mac_address: str) -> dict[str, Any]:
    """
    Sets a specific MAC address for a network interface.
    MAC address should be in XX-XX-XX-XX-XX-XX or XX:XX:XX:XX:XX:XX format.
    Requires Administrator privileges.
    """
    if not _validate_mac(mac_address):
        return {
            "status": "error",
            "message": "Invalid MAC address format. Use XX-XX-XX-XX-XX-XX or XX:XX:XX:XX:XX:XX.",
        }
    # PowerShell needs hyphens as separators
    normalized_mac = mac_address.replace(":", "-")
    command = f"Set-NetAdapter -Name '{interface_name}' -MacAddress '{normalized_mac}' -Confirm:$false"
    result = _run_powershell(command)
    if result["status"] == "success":
        result["new_mac"] = normalized_mac
    return result


@mcp.tool
def reset_mac(interface_name: str, ctx: Context) -> dict[str, Any]:
    """
    Resets the MAC address of a specific interface to its original hardware value.
    Requires Administrator privileges.
    """
    ctx.info(f"Attempting to reset MAC for interface: {interface_name}")
    command = f"Clear-NetAdapterAdvancedProperty -Name '{interface_name}' -DisplayName 'Network Address' -Confirm:$false"
    result = _run_powershell(command)
    if result["status"] == "success":
        # After resetting, show the new (permanent) MAC address
        ctx.info("MAC reset successfully. Fetching current MAC address...")
        return show_mac(interface_name)
    return result


if __name__ == "__main__":
    mcp.run()